"""
反向DNS查询模块
通过PTR记录查询IP对应的域名
"""
import socket
import dns.resolver
import dns.reversename
from typing import Dict, Any
from .base import BaseModule


class ReverseDNSModule(BaseModule):
    """反向DNS查询模块"""

    @property
    def name(self) -> str:
        return "reversedns"

    @property
    def description(self) -> str:
        return "反向DNS查询（PTR记录，IP反查域名）"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        执行反向DNS查询

        Args:
            target: IP地址或域名

        Returns:
            包含PTR记录的结果字典
        """
        try:
            # 如果是域名，先解析为IP
            ip = target
            try:
                if not self._is_ip(target):
                    ip = socket.gethostbyname(target)
                    original_domain = target
                else:
                    original_domain = None
            except socket.gaierror:
                return self._create_result(
                    target,
                    success=False,
                    error="无法解析域名"
                )

            # 方法1：使用socket库进行反向查询
            hostnames_socket = []
            try:
                hostname, aliaslist, ipaddrlist = socket.gethostbyaddr(ip)
                hostnames_socket.append(hostname)
                hostnames_socket.extend(aliaslist)
            except socket.herror:
                pass  # PTR记录不存在
            except Exception as e:
                pass  # 忽略其他错误

            # 方法2：使用dnspython进行PTR查询
            hostnames_dns = []
            try:
                rev_name = dns.reversename.from_address(ip)
                answers = dns.resolver.resolve(rev_name, 'PTR')
                for rdata in answers:
                    hostnames_dns.append(str(rdata).rstrip('.'))
            except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer):
                pass  # PTR记录不存在
            except Exception as e:
                pass  # 忽略其他错误

            # 合并结果并去重
            all_hostnames = list(set(hostnames_socket + hostnames_dns))

            # 验证反向解析的域名
            verified_hostnames = []
            for hostname in all_hostnames:
                try:
                    # 验证：将域名正向解析，看是否指向原IP
                    forward_ip = socket.gethostbyname(hostname)
                    is_verified = (forward_ip == ip)
                    verified_hostnames.append({
                        'hostname': hostname,
                        'forward_resolves_to': forward_ip,
                        'verified': is_verified
                    })
                except:
                    verified_hostnames.append({
                        'hostname': hostname,
                        'forward_resolves_to': None,
                        'verified': False
                    })

            data = {
                'ip': ip,
                'original_input': target,
                'original_domain': original_domain,
                'ptr_records_found': len(all_hostnames),
                'ptr_records': all_hostnames,
                'verified_records': verified_hostnames
            }

            if len(all_hostnames) == 0:
                data['message'] = 'PTR记录不存在或查询失败'

            return self._create_result(target, success=True, data=data)

        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"反向DNS查询失败: {str(e)}"
            )

    def _is_ip(self, target: str) -> bool:
        """
        判断字符串是否为IP地址

        Args:
            target: 目标字符串

        Returns:
            是否为IP地址
        """
        try:
            parts = target.split('.')
            if len(parts) != 4:
                return False
            for part in parts:
                if not part.isdigit() or not 0 <= int(part) <= 255:
                    return False
            return True
        except:
            return False
