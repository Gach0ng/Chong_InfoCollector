"""
IP综合画像模块
聚合多个模块的信息，生成IP的完整信息画像
包括：地理位置、ASN、WHOIS、SSL证书、威胁情报等
"""
import socket
from typing import Dict, Any
from .base import BaseModule
from .ipinfo_module import IPInfoModule
from .asn_module import ASNModule
from .reversedns_module import ReverseDNSModule
from .portscan_module import PortScanModule


class IPProfileModule(BaseModule):
    """IP综合画像模块"""

    @property
    def name(self) -> str:
        return "ipprofile"

    @property
    def description(self) -> str:
        return "生成IP综合信息画像（聚合多个模块数据）"

    def __init__(self):
        super().__init__()
        self.ipinfo = IPInfoModule()
        self.asn = ASNModule()
        self.reversedns = ReverseDNSModule()
        self.portscan = PortScanModule()

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        生成IP综合画像

        Args:
            target: IP地址或域名
            **kwargs: 可选参数
                - include_portscan: 是否包含端口扫描，默认False
                - ports: 端口列表，默认常用端口

        Returns:
            包含完整IP信息的结果字典
        """
        try:
            # 解析IP
            ip = target
            try:
                if not self._is_ip(target):
                    ip = socket.gethostbyname(target)
            except socket.gaierror:
                return self._create_result(
                    target,
                    success=False,
                    error="无法解析域名"
                )

            # 初始化综合数据
            profile = {
                'input': target,
                'resolved_ip': ip,
                'timestamp': None,
                'sections': {}
            }

            # 1. 基础IP信息
            try:
                ipinfo_result = self.ipinfo.collect(ip)
                if ipinfo_result['success']:
                    profile['sections']['basic_info'] = ipinfo_result['data']
                    profile['timestamp'] = ipinfo_result.get('timestamp')
            except Exception as e:
                profile['sections']['basic_info'] = {'error': str(e)}

            # 2. ASN信息
            try:
                asn_result = self.asn.collect(ip)
                if asn_result['success']:
                    profile['sections']['asn_info'] = asn_result['data']
            except Exception as e:
                profile['sections']['asn_info'] = {'error': str(e)}

            # 3. 反向DNS
            try:
                rdns_result = self.reversedns.collect(ip)
                if rdns_result['success']:
                    profile['sections']['reverse_dns'] = rdns_result['data']
            except Exception as e:
                profile['sections']['reverse_dns'] = {'error': str(e)}

            # 4. 端口扫描（可选）
            if kwargs.get('include_portscan', False):
                try:
                    ports = kwargs.get('ports', [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 5432, 8080, 8443])
                    portscan_result = self.portscan.collect(ip, ports=ports)
                    if portscan_result['success']:
                        profile['sections']['port_scan'] = portscan_result['data']
                except Exception as e:
                    profile['sections']['port_scan'] = {'error': str(e)}

            # 5. 生成综合评估
            assessment = self._generate_assessment(profile)
            profile['assessment'] = assessment

            # 6. 生成风险指标
            risk_score = self._calculate_risk_score(profile)
            profile['risk_score'] = risk_score
            profile['risk_level'] = self._get_risk_level(risk_score)

            return self._create_result(target, success=True, data=profile)

        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"IP画像生成失败: {str(e)}"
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

    def _generate_assessment(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        """
        生成综合评估

        Args:
            profile: IP画像数据

        Returns:
            评估结果
        """
        assessment = {
            'geolocation': None,
            'asn': None,
            'reverse_dns': None,
            'open_ports': None,
            'summary': None
        }

        try:
            # 地理位置评估
            basic = profile.get('sections', {}).get('basic_info', {})
            if basic and 'error' not in basic:
                assessment['geolocation'] = {
                    'country': basic.get('country'),
                    'region': basic.get('region'),
                    'city': basic.get('city'),
                    'isp': basic.get('isp')
                }

            # ASN评估
            asn_info = profile.get('sections', {}).get('asn_info', {})
            if asn_info and 'error' not in asn_info:
                assessment['asn'] = {
                    'asn': asn_info.get('asn'),
                    'org': asn_info.get('asn_org'),
                    'network': asn_info.get('network')
                }

            # 反向DNS评估
            rdns_info = profile.get('sections', {}).get('reverse_dns', {})
            if rdns_info and 'error' not in rdns_info:
                assessment['reverse_dns'] = {
                    'ptr_records': rdns_info.get('ptr_records', []),
                    'verified': rdns_info.get('verified_records', [])
                }

            # 开放端口评估
            port_info = profile.get('sections', {}).get('port_scan', {})
            if port_info and 'error' not in port_info:
                assessment['open_ports'] = {
                    'count': port_info.get('open_ports_count'),
                    'ports': [p['port'] for p in port_info.get('open_ports', [])]
                }

            # 生成总结
            parts = []
            if assessment['geolocation']:
                geo = assessment['geolocation']
                parts.append(f"位置: {geo.get('country')} {geo.get('city')}")
            if assessment['asn']:
                asn = assessment['asn']
                parts.append(f"ASN: {asn.get('asn')} ({asn.get('org')})")
            if assessment['reverse_dns'] and assessment['reverse_dns']['ptr_records']:
                parts.append(f"反向DNS: {', '.join(assessment['reverse_dns']['ptr_records'][:2])}")
            if assessment['open_ports']:
                parts.append(f"开放端口: {assessment['open_ports']['count']}个")

            assessment['summary'] = ' | '.join(parts) if parts else "信息不完整"

        except Exception as e:
            assessment['error'] = str(e)

        return assessment

    def _calculate_risk_score(self, profile: Dict[str, Any]) -> int:
        """
        计算风险评分（0-100）

        Args:
            profile: IP画像数据

        Returns:
            风险评分
        """
        score = 50  # 基础分数

        try:
            # 根据开放端口数调整
            port_info = profile.get('sections', {}).get('port_scan', {})
            if port_info and 'error' not in port_info:
                open_count = port_info.get('open_ports_count', 0)
                if open_count > 5:
                    score += 20
                elif open_count > 2:
                    score += 10

            # 根据国家地区调整
            basic = profile.get('sections', {}).get('basic_info', {})
            if basic and 'error' not in basic:
                country = basic.get('country', '')
                if '未知' in country or country == '':
                    score += 10

        except:
            pass

        return min(100, max(0, score))

    def _get_risk_level(self, score: int) -> str:
        """
        根据风险评分获取风险等级

        Args:
            score: 风险评分

        Returns:
            风险等级
        """
        if score < 30:
            return "Low (低风险)"
        elif score < 60:
            return "Medium (中等风险)"
        elif score < 80:
            return "High (高风险)"
        else:
            return "Critical (严重)"
