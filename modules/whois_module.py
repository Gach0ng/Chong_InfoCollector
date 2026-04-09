"""
WHOIS 信息查询模块
用于查询域名或IP的注册信息
"""
import whois
from typing import Dict, Any
from .base import BaseModule


class WhoisModule(BaseModule):
    """WHOIS 查询模块"""

    @property
    def name(self) -> str:
        return "whois"

    @property
    def description(self) -> str:
        return "查询域名或IP的WHOIS注册信息"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        执行 WHOIS 查询

        Args:
            target: 域名或IP地址

        Returns:
            包含WHOIS信息的结果字典
        """
        try:
            # 执行 WHOIS 查询
            w = whois.whois(target)

            # 提取关键信息
            data = {
                'domain_name': w.domain_name if hasattr(w, 'domain_name') else None,
                'registrar': w.registrar if hasattr(w, 'registrar') else None,
                'creation_date': str(w.creation_date) if hasattr(w, 'creation_date') else None,
                'expiration_date': str(w.expiration_date) if hasattr(w, 'expiration_date') else None,
                'updated_date': str(w.updated_date) if hasattr(w, 'updated_date') else None,
                'name_servers': w.name_servers if hasattr(w, 'name_servers') else None,
                'status': w.status if hasattr(w, 'status') else None,
                'emails': w.emails if hasattr(w, 'emails') else None,
                'org': w.org if hasattr(w, 'org') else None,
                'country': w.country if hasattr(w, 'country') else None,
            }

            return self._create_result(target, success=True, data=data)

        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"WHOIS查询失败: {str(e)}"
            )
