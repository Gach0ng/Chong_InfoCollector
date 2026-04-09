"""
SSL/TLS 证书信息查询模块
用于获取网站的SSL证书详细信息
"""
import ssl
import socket
from datetime import datetime
from typing import Dict, Any
from .base import BaseModule


class SSLCertModule(BaseModule):
    """SSL/TLS 证书信息模块"""

    @property
    def name(self) -> str:
        return "sslcert"

    @property
    def description(self) -> str:
        return "获取网站的SSL/TLS证书详细信息"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        获取 SSL 证书信息

        Args:
            target: 域名或 host:port
            **kwargs: 可选参数
                - port: 端口号，默认443
                - timeout: 超时时间，默认5秒

        Returns:
            包含SSL证书信息的结果字典
        """
        timeout = kwargs.get('timeout', 5)

        # 解析主机和端口
        if ':' in target:
            host, port_str = target.rsplit(':', 1)
            port = int(port_str)
        else:
            host = target
            port = kwargs.get('port', 443)

        try:
            context = ssl.create_default_context()
            context.check_hostname = False
            context.verify_mode = ssl.CERT_OPTIONAL

            with socket.create_connection((host, port), timeout=timeout) as sock:
                with context.wrap_socket(sock, server_hostname=host) as ssock:
                    cert = ssock.getpeercert()
                    cipher = ssock.cipher()
                    tls_version = ssock.version()

            # 解析证书信息
            subject = dict(x[0] for x in cert.get('subject', []))
            issuer = dict(x[0] for x in cert.get('issuer', []))

            # 解析有效期
            not_before = cert.get('notBefore', '')
            not_after = cert.get('notAfter', '')

            # 计算剩余天数
            days_remaining = None
            if not_after:
                expire_date = datetime.strptime(not_after, '%b %d %H:%M:%S %Y %Z')
                days_remaining = (expire_date - datetime.utcnow()).days

            # 提取 SAN（主题备用名称）
            san_list = []
            for san_type, san_value in cert.get('subjectAltName', []):
                san_list.append(f"{san_type}: {san_value}")

            data = {
                'host': host,
                'port': port,
                'subject': {
                    'common_name': subject.get('commonName'),
                    'organization': subject.get('organizationName'),
                    'country': subject.get('countryName')
                },
                'issuer': {
                    'common_name': issuer.get('commonName'),
                    'organization': issuer.get('organizationName'),
                    'country': issuer.get('countryName')
                },
                'version': cert.get('version'),
                'serial_number': cert.get('serialNumber'),
                'not_before': not_before,
                'not_after': not_after,
                'days_remaining': days_remaining,
                'expired': days_remaining is not None and days_remaining < 0,
                'san': san_list,
                'tls_version': tls_version,
                'cipher': {
                    'name': cipher[0] if cipher else None,
                    'protocol': cipher[1] if cipher else None,
                    'bits': cipher[2] if cipher else None
                }
            }

            return self._create_result(target, success=True, data=data)

        except ssl.SSLError as e:
            return self._create_result(
                target,
                success=False,
                error=f"SSL错误: {str(e)}"
            )
        except socket.timeout:
            return self._create_result(
                target,
                success=False,
                error="连接超时"
            )
        except ConnectionRefusedError:
            return self._create_result(
                target,
                success=False,
                error="连接被拒绝，端口可能未开放"
            )
        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"SSL证书获取失败: {str(e)}"
            )
