"""
证书透明度日志查询模块
通过 crt.sh 查询域名的历史SSL证书记录
可用于发现子域名、证书变更历史等
"""
import requests
import socket
from typing import Dict, Any, List
from .base import BaseModule


class CertTransparencyModule(BaseModule):
    """证书透明度查询模块"""

    @property
    def name(self) -> str:
        return "certtransparency"

    @property
    def description(self) -> str:
        return "查询证书透明度日志（历史证书、子域名发现）"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        查询证书透明度日志

        Args:
            target: 域名
            **kwargs: 可选参数
                - limit: 返回的最大证书数量，默认50

        Returns:
            包含证书历史记录的结果字典
        """
        limit = kwargs.get('limit', 50)

        try:
            # 移除协议前缀
            domain = target.replace('https://', '').replace('http://', '').split('/')[0].split(':')[0]

            # 查询 crt.sh API
            url = f"https://crt.sh/"
            params = {
                'q': f'%.{domain}',  # 查询主域名及所有子域名
                'output': 'json'
            }

            response = requests.get(url, params=params, timeout=30)
            response.raise_for_status()

            certs = response.json()

            if not certs:
                return self._create_result(
                    target,
                    success=True,
                    data={
                        'domain': domain,
                        'total_certificates': 0,
                        'certificates': [],
                        'discovered_subdomains': [],
                        'message': '未找到证书记录'
                    }
                )

            # 处理证书数据
            processed_certs = []
            subdomains_set = set()

            for cert in certs[:limit]:
                # 提取域名（可能包含多个域名）
                names = cert.get('name_value', '').split('\n')
                for name in names:
                    name = name.strip()
                    if name and domain in name:
                        subdomains_set.add(name)

                processed_certs.append({
                    'id': cert.get('id'),
                    'logged_at': cert.get('entry_timestamp'),
                    'not_before': cert.get('not_before'),
                    'not_after': cert.get('not_after'),
                    'issuer_ca': cert.get('issuer_name'),
                    'common_name': cert.get('common_name'),
                    'matching_identities': cert.get('name_value', '').replace('\n', ', ')
                })

            # 排序子域名
            subdomains = sorted(list(subdomains_set))

            # 统计发证机构
            issuers = {}
            for cert in certs[:limit]:
                issuer = cert.get('issuer_name', 'Unknown')
                issuers[issuer] = issuers.get(issuer, 0) + 1

            data = {
                'domain': domain,
                'total_certificates': len(certs),
                'displayed_certificates': len(processed_certs),
                'discovered_subdomains_count': len(subdomains),
                'discovered_subdomains': subdomains,
                'top_issuers': sorted(issuers.items(), key=lambda x: x[1], reverse=True)[:5],
                'certificates': processed_certs
            }

            return self._create_result(target, success=True, data=data)

        except requests.Timeout:
            return self._create_result(
                target,
                success=False,
                error="请求超时（crt.sh响应较慢，请稍后重试）"
            )
        except requests.RequestException as e:
            return self._create_result(
                target,
                success=False,
                error=f"网络请求失败: {str(e)}"
            )
        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"证书透明度查询失败: {str(e)}"
            )
