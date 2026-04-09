"""
DNS 查询模块
用于查询域名的DNS记录
"""
import dns.resolver
from typing import Dict, Any
from .base import BaseModule


class DNSModule(BaseModule):
    """DNS 查询模块"""

    @property
    def name(self) -> str:
        return "dns"

    @property
    def description(self) -> str:
        return "查询域名的DNS记录（A、AAAA、MX、NS、TXT等）"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        执行 DNS 查询

        Args:
            target: 域名
            **kwargs: 可选参数
                - record_types: 要查询的记录类型列表，默认为 ['A', 'AAAA', 'MX', 'NS', 'TXT', 'CNAME']

        Returns:
            包含DNS记录的结果字典
        """
        # 默认查询的记录类型
        record_types = kwargs.get('record_types', ['A', 'AAAA', 'MX', 'NS', 'TXT', 'CNAME', 'SOA'])

        try:
            data = {}

            for record_type in record_types:
                try:
                    answers = dns.resolver.resolve(target, record_type)
                    records = []

                    for rdata in answers:
                        if record_type == 'MX':
                            records.append({
                                'priority': rdata.preference,
                                'exchange': str(rdata.exchange)
                            })
                        elif record_type == 'SOA':
                            records.append({
                                'mname': str(rdata.mname),
                                'rname': str(rdata.rname),
                                'serial': rdata.serial
                            })
                        else:
                            records.append(str(rdata))

                    data[record_type] = records

                except dns.resolver.NoAnswer:
                    data[record_type] = []
                except dns.resolver.NXDOMAIN:
                    return self._create_result(
                        target,
                        success=False,
                        error="域名不存在"
                    )
                except Exception as e:
                    data[record_type] = f"查询失败: {str(e)}"

            return self._create_result(target, success=True, data=data)

        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"DNS查询失败: {str(e)}"
            )
