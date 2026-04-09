"""
HTTP 头信息获取模块
用于获取网站的HTTP响应头信息
"""
import requests
from typing import Dict, Any
from .base import BaseModule


class HTTPHeaderModule(BaseModule):
    """HTTP 头信息获取模块"""

    @property
    def name(self) -> str:
        return "httpheader"

    @property
    def description(self) -> str:
        return "获取网站的HTTP响应头信息（服务器类型、安全头等）"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        执行 HTTP 头信息获取

        Args:
            target: URL或域名
            **kwargs: 可选参数
                - timeout: 超时时间，默认5秒
                - follow_redirects: 是否跟随重定向，默认True

        Returns:
            包含HTTP头信息的结果字典
        """
        timeout = kwargs.get('timeout', 5)
        follow_redirects = kwargs.get('follow_redirects', True)

        try:
            # 如果目标不包含协议，添加 https://
            if not target.startswith(('http://', 'https://')):
                url = f'https://{target}'
            else:
                url = target

            # 发送 HEAD 请求获取响应头
            response = requests.head(
                url,
                timeout=timeout,
                allow_redirects=follow_redirects,
                verify=False  # 忽略SSL证书验证
            )

            # 如果 HEAD 请求失败，尝试 GET 请求
            if response.status_code >= 400:
                response = requests.get(
                    url,
                    timeout=timeout,
                    allow_redirects=follow_redirects,
                    verify=False
                )

            # 提取关键头信息
            headers = dict(response.headers)

            # 分析安全相关的头
            security_headers = {
                'X-Frame-Options': headers.get('X-Frame-Options'),
                'X-Content-Type-Options': headers.get('X-Content-Type-Options'),
                'Strict-Transport-Security': headers.get('Strict-Transport-Security'),
                'Content-Security-Policy': headers.get('Content-Security-Policy'),
                'X-XSS-Protection': headers.get('X-XSS-Protection')
            }

            data = {
                'url': response.url,
                'status_code': response.status_code,
                'server': headers.get('Server'),
                'content_type': headers.get('Content-Type'),
                'powered_by': headers.get('X-Powered-By'),
                'security_headers': security_headers,
                'all_headers': headers
            }

            return self._create_result(target, success=True, data=data)

        except requests.RequestException as e:
            return self._create_result(
                target,
                success=False,
                error=f"HTTP请求失败: {str(e)}"
            )
        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"HTTP头获取失败: {str(e)}"
            )
