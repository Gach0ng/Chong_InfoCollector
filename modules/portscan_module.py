"""
端口扫描模块
用于扫描目标主机的开放端口
"""
import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, Any
from .base import BaseModule


class PortScanModule(BaseModule):
    """端口扫描模块"""

    @property
    def name(self) -> str:
        return "portscan"

    @property
    def description(self) -> str:
        return "扫描目标主机的开放端口"

    def _scan_port(self, host: str, port: int, timeout: float = 1.0) -> Dict[str, Any]:
        """
        扫描单个端口

        Args:
            host: 目标主机
            port: 端口号
            timeout: 超时时间（秒）

        Returns:
            端口扫描结果
        """
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            sock.close()

            if result == 0:
                # 尝试获取服务名称
                try:
                    service = socket.getservbyport(port)
                except:
                    service = "unknown"

                return {
                    'port': port,
                    'state': 'open',
                    'service': service
                }
            return None

        except Exception:
            return None

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        执行端口扫描

        Args:
            target: 目标主机（IP或域名）
            **kwargs: 可选参数
                - ports: 要扫描的端口列表，默认为常用端口
                - timeout: 超时时间，默认1秒
                - max_workers: 最大线程数，默认50

        Returns:
            包含开放端口信息的结果字典
        """
        # 默认扫描常用端口
        default_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 5432, 5900, 8080, 8443]
        ports = kwargs.get('ports', default_ports)
        timeout = kwargs.get('timeout', 1.0)
        max_workers = kwargs.get('max_workers', 50)

        try:
            # 解析主机名到IP
            try:
                host_ip = socket.gethostbyname(target)
            except socket.gaierror:
                return self._create_result(
                    target,
                    success=False,
                    error="无法解析主机名"
                )

            open_ports = []

            # 使用线程池并发扫描
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                future_to_port = {
                    executor.submit(self._scan_port, host_ip, port, timeout): port
                    for port in ports
                }

                for future in as_completed(future_to_port):
                    result = future.result()
                    if result:
                        open_ports.append(result)

            # 按端口号排序
            open_ports.sort(key=lambda x: x['port'])

            data = {
                'host': target,
                'ip': host_ip,
                'scanned_ports': len(ports),
                'open_ports_count': len(open_ports),
                'open_ports': open_ports
            }

            return self._create_result(target, success=True, data=data)

        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"端口扫描失败: {str(e)}"
            )
