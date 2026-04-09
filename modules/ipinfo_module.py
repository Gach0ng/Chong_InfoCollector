"""
IP 归属地查询模块
使用免费的 IP 地理位置 API
"""
import requests
from typing import Dict, Any
from .base import BaseModule


class IPInfoModule(BaseModule):
    """IP 归属地查询模块"""

    @property
    def name(self) -> str:
        return "ipinfo"

    @property
    def description(self) -> str:
        return "查询IP地址的归属地信息（地理位置、ISP等）"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        执行 IP 归属地查询

        Args:
            target: IP地址或域名

        Returns:
            包含IP归属地信息的结果字典
        """
        try:
            # 使用 ip-api.com 免费API（无需密钥）
            # 限制：每分钟45次请求
            url = f"http://ip-api.com/json/{target}"
            params = {
                'fields': 'status,message,country,countryCode,region,regionName,city,zip,lat,lon,timezone,isp,org,as,query'
            }

            response = requests.get(url, params=params, timeout=5)
            response.raise_for_status()

            result = response.json()

            if result.get('status') == 'fail':
                return self._create_result(
                    target,
                    success=False,
                    error=f"查询失败: {result.get('message', '未知错误')}"
                )

            data = {
                'ip': result.get('query'),
                'country': result.get('country'),
                'country_code': result.get('countryCode'),
                'region': result.get('regionName'),
                'city': result.get('city'),
                'zip': result.get('zip'),
                'latitude': result.get('lat'),
                'longitude': result.get('lon'),
                'timezone': result.get('timezone'),
                'isp': result.get('isp'),
                'org': result.get('org'),
                'as': result.get('as')
            }

            return self._create_result(target, success=True, data=data)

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
                error=f"IP信息查询失败: {str(e)}"
            )
