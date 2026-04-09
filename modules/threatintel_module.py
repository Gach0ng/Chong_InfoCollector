"""
威胁情报查询模块
使用AlienVault OTX（开放威胁交换）API查询威胁情报
注意：需要在环境变量中设置 OTX_API_KEY
免费API Key申请：https://otx.alienvault.com/
"""
import requests
import os
import socket
from typing import Dict, Any
from .base import BaseModule


class ThreatIntelModule(BaseModule):
    """威胁情报查询模块"""

    @property
    def name(self) -> str:
        return "threatintel"

    @property
    def description(self) -> str:
        return "查询威胁情报（恶意IP/域名、关联威胁、攻击活动）"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        查询威胁情报

        Args:
            target: IP地址或域名
            **kwargs: 可选参数
                - api_key: OTX API密钥
                - indicator_type: 指示器类型（auto/ip/domain）

        Returns:
            包含威胁情报的结果字典
        """
        try:
            # 获取API密钥
            api_key = kwargs.get('api_key') or os.getenv('OTX_API_KEY')

            if not api_key:
                return self._create_result(
                    target,
                    success=True,
                    data={
                        'note': 'OTX API密钥未配置',
                        'suggestion': '设置环境变量 OTX_API_KEY 或访问 https://otx.alienvault.com/ 申请免费密钥',
                        'basic_info': 'AlienVault OTX是免费的开源威胁情报平台'
                    }
                )

            # 判断目标类型
            indicator_type = kwargs.get('indicator_type', 'auto')
            if indicator_type == 'auto':
                indicator_type = 'IPv4' if self._is_ip(target) else 'domain'

            # 设置请求头
            headers = {
                'X-OTX-API-KEY': api_key,
                'Accept': 'application/json'
            }

            # OTX API基础URL
            base_url = f"https://otx.alienvault.com/api/v1/indicators/{indicator_type}/{target}"

            # 查询general信息
            general_url = f"{base_url}/general"
            response = requests.get(general_url, headers=headers, timeout=10)
            response.raise_for_status()
            general_data = response.json()

            # 查询reputation信息
            reputation_url = f"{base_url}/reputation"
            try:
                rep_response = requests.get(reputation_url, headers=headers, timeout=10)
                reputation_data = rep_response.json() if rep_response.status_code == 200 else {}
            except:
                reputation_data = {}

            # 查询malware信息
            malware_url = f"{base_url}/malware"
            try:
                malware_response = requests.get(malware_url, headers=headers, timeout=10)
                malware_data = malware_response.json() if malware_response.status_code == 200 else {}
            except:
                malware_data = {}

            # 提取关键信息
            pulse_info = general_data.get('pulse_info', {})

            data = {
                'indicator': target,
                'indicator_type': indicator_type,
                'validation': general_data.get('validation', []),
                'pulse_count': pulse_info.get('count', 0),
                'pulses': [
                    {
                        'name': p.get('name'),
                        'description': p.get('description', '')[:200],
                        'created': p.get('created'),
                        'modified': p.get('modified'),
                        'tags': p.get('tags', []),
                        'references': p.get('references', [])[:3],
                        'adversary': p.get('adversary')
                    }
                    for p in pulse_info.get('pulses', [])[:10]
                ],
                'reputation': {
                    'reputation': reputation_data.get('reputation'),
                    'threat_score': reputation_data.get('threat_score'),
                    'counts': reputation_data.get('counts', {})
                },
                'malware_samples': len(malware_data.get('data', [])),
                'malware_families': list(set([
                    m.get('detections', {}).get('avast', 'Unknown')
                    for m in malware_data.get('data', [])[:5]
                ])),
            }

            pulse_count = data['pulse_count']
            if pulse_count == 0:
                data['threat_assessment'] = 'Clean'
            elif pulse_count < 5:
                data['threat_assessment'] = 'Low'
            elif pulse_count < 20:
                data['threat_assessment'] = 'Medium'
            else:
                data['threat_assessment'] = 'High'

            return self._create_result(target, success=True, data=data)

        except requests.HTTPError as e:
            if e.response.status_code == 403:
                return self._create_result(
                    target,
                    success=False,
                    error="API密钥无效或已过期"
                )
            else:
                return self._create_result(
                    target,
                    success=False,
                    error=f"HTTP错误: {e.response.status_code}"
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
                error=f"威胁情报查询失败: {str(e)}"
            )

    def _is_ip(self, target: str) -> bool:
        """判断是否为IP地址"""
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
