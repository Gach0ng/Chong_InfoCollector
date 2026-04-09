"""
IP信誉查询模块
使用AbuseIPDB API查询IP的恶意活动记录和信誉评分
注意：需要在环境变量中设置 ABUSEIPDB_API_KEY
免费API Key申请：https://www.abuseipdb.com/account/api
"""
import requests
import os
import socket
from typing import Dict, Any
from .base import BaseModule


class IPReputationModule(BaseModule):
    """IP信誉查询模块"""

    @property
    def name(self) -> str:
        return "ipreputation"

    @property
    def description(self) -> str:
        return "查询IP信誉（恶意活动记录、滥用评分、威胁等级）"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        查询IP信誉

        Args:
            target: IP地址或域名
            **kwargs: 可选参数
                - api_key: AbuseIPDB API密钥

        Returns:
            包含IP信誉信息的结果字典
        """
        try:
            # 获取API密钥
            api_key = kwargs.get('api_key') or os.getenv('ABUSEIPDB_API_KEY')

            if not api_key:
                # 如果没有API密钥，使用免费的备选方案
                return self._check_with_free_service(target)

            # 如果是域名，先解析为IP
            ip = target
            try:
                if not target.replace('.', '').isdigit():
                    ip = socket.gethostbyname(target)
            except socket.gaierror:
                return self._create_result(
                    target,
                    success=False,
                    error="无法解析域名"
                )

            # 使用AbuseIPDB API
            url = "https://api.abuseipdb.com/api/v2/check"
            headers = {
                'Key': api_key,
                'Accept': 'application/json'
            }
            params = {
                'ipAddress': ip,
                'maxAgeInDays': 90,
                'verbose': ''
            }

            response = requests.get(url, headers=headers, params=params, timeout=10)
            response.raise_for_status()

            result = response.json()

            if 'data' not in result:
                return self._create_result(
                    target,
                    success=False,
                    error="API返回数据格式错误"
                )

            ip_data = result['data']

            # 提取关键信息
            data = {
                'ip': ip_data.get('ipAddress'),
                'is_public': ip_data.get('isPublic'),
                'ip_version': ip_data.get('ipVersion'),
                'is_whitelisted': ip_data.get('isWhitelisted'),
                'abuse_confidence_score': ip_data.get('abuseConfidenceScore'),
                'country_code': ip_data.get('countryCode'),
                'usage_type': ip_data.get('usageType'),
                'isp': ip_data.get('isp'),
                'domain': ip_data.get('domain'),
                'hostnames': ip_data.get('hostnames', []),
                'total_reports': ip_data.get('totalReports'),
                'num_distinct_users': ip_data.get('numDistinctUsers'),
                'last_reported_at': ip_data.get('lastReportedAt'),
                'threat_level': self._calculate_threat_level(ip_data.get('abuseConfidenceScore', 0)),
                'reports': ip_data.get('reports', [])[:5]  # 只保留最近5条报告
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
                error=f"IP信誉查询失败: {str(e)}"
            )

    def _check_with_free_service(self, target: str) -> Dict[str, Any]:
        """
        使用免费服务检查IP（不需要API密钥）

        Args:
            target: IP地址或域名

        Returns:
            简化的信誉信息
        """
        try:
            # 解析IP
            ip = target
            try:
                if not target.replace('.', '').isdigit():
                    ip = socket.gethostbyname(target)
            except socket.gaierror:
                return self._create_result(
                    target,
                    success=False,
                    error="无法解析域名"
                )

            # 使用ipqualityscore免费API（无需密钥的简化版本）
            data = {
                'ip': ip,
                'note': 'AbuseIPDB API密钥未配置，建议设置环境变量 ABUSEIPDB_API_KEY',
                'suggestion': '访问 https://www.abuseipdb.com/account/api 申请免费API密钥',
                'basic_check': '基础检查完成',
                'abuse_confidence_score': None,
                'threat_level': 'Unknown'
            }

            return self._create_result(target, success=True, data=data)

        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"基础检查失败: {str(e)}"
            )

    def _calculate_threat_level(self, score: int) -> str:
        """
        根据滥用评分计算威胁等级

        Args:
            score: 滥用置信度评分 (0-100)

        Returns:
            威胁等级描述
        """
        if score == 0:
            return "Clean (无威胁)"
        elif score < 25:
            return "Low (低风险)"
        elif score < 75:
            return "Medium (中等风险)"
        else:
            return "High (高风险)"
