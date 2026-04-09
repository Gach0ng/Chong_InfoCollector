"""
ASN（自治系统号）信息查询模块
查询IP所属的ASN详细信息，包括网络范围、组织信息等
"""
import requests
import socket
from typing import Dict, Any
from .base import BaseModule


class ASNModule(BaseModule):
    """ASN信息查询模块"""

    @property
    def name(self) -> str:
        return "asn"

    @property
    def description(self) -> str:
        return "查询IP的ASN信息（自治系统号、网络范围、组织等）"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        查询ASN信息

        Args:
            target: IP地址或域名

        Returns:
            包含ASN详细信息的结果字典
        """
        try:
            # 如果是域名，先解析为IP
            try:
                if not target.replace('.', '').isdigit():  # 简单判断是否为IP
                    target = socket.gethostbyname(target)
            except socket.gaierror:
                return self._create_result(
                    target,
                    success=False,
                    error="无法解析域名"
                )

            # 使用 ipapi.co 免费API查询ASN信息
            url = f"https://ipapi.co/{target}/json/"
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            result = response.json()

            # 检查是否有错误
            if 'error' in result:
                return self._create_result(
                    target,
                    success=False,
                    error=f"API错误: {result.get('reason', '未知错误')}"
                )

            # 提取ASN相关信息
            data = {
                'ip': result.get('ip'),
                'asn': result.get('asn'),
                'asn_org': result.get('org'),
                'network': result.get('network'),
                'country': result.get('country_name'),
                'country_code': result.get('country_code'),
                'region': result.get('region'),
                'city': result.get('city'),
                'postal': result.get('postal'),
                'latitude': result.get('latitude'),
                'longitude': result.get('longitude'),
                'timezone': result.get('timezone'),
                'currency': result.get('currency'),
                'languages': result.get('languages'),
            }

            # 尝试从另一个API获取更多ASN详情
            try:
                asn_number = result.get('asn', '').replace('AS', '')
                if asn_number:
                    asn_detail = self._get_asn_detail(asn_number)
                    if asn_detail:
                        data['asn_detail'] = asn_detail
            except:
                pass  # 如果获取失败，忽略

            return self._create_result(target, success=True, data=data)

        except requests.Timeout:
            return self._create_result(
                target,
                success=False,
                error="请求超时"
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
                error=f"ASN查询失败: {str(e)}"
            )

    def _get_asn_detail(self, asn: str) -> Dict[str, Any]:
        """
        获取ASN详细信息

        Args:
            asn: ASN号码

        Returns:
            ASN详细信息字典
        """
        try:
            # 使用 bgpview.io API
            url = f"https://api.bgpview.io/asn/{asn}"
            response = requests.get(url, timeout=5)
            response.raise_for_status()

            result = response.json()

            if result.get('status') == 'ok':
                asn_data = result.get('data', {})
                return {
                    'asn': asn_data.get('asn'),
                    'name': asn_data.get('name'),
                    'description': asn_data.get('description_short'),
                    'country': asn_data.get('country_code'),
                    'email_contacts': asn_data.get('email_contacts', []),
                    'abuse_contacts': asn_data.get('abuse_contacts', []),
                    'rir_allocation': asn_data.get('rir_allocation', {}),
                }
            return None
        except:
            return None
