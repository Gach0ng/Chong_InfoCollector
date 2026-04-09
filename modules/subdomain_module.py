"""
子域名枚举模块
使用字典暴力枚举和DNS查询来发现子域名
"""
import dns.resolver
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, Any
from .base import BaseModule


class SubdomainModule(BaseModule):
    """子域名枚举模块"""

    @property
    def name(self) -> str:
        return "subdomain"

    @property
    def description(self) -> str:
        return "枚举目标域名的子域名"

    # 常用子域名字典
    COMMON_SUBDOMAINS = [
        'www', 'mail', 'ftp', 'smtp', 'pop', 'ns', 'webmail', 'ssl',
        'admin', 'dns', 'api', 'dev', 'test', 'staging', 'blog',
        'portal', 'shop', 'store', 'mobile', 'm', 'static', 'cdn',
        'img', 'images', 'media', 'wiki', 'forum', 'vpn', 'remote',
        'server', 'ns1', 'ns2', 'mx', 'email', 'direct', 'cloud'
    ]

    def _check_subdomain(self, subdomain: str, domain: str) -> Dict[str, Any]:
        """
        检查单个子域名是否存在

        Args:
            subdomain: 子域名前缀
            domain: 主域名

        Returns:
            子域名信息，如果不存在返回None
        """
        full_domain = f"{subdomain}.{domain}"
        try:
            answers = dns.resolver.resolve(full_domain, 'A')
            ips = [str(rdata) for rdata in answers]
            return {
                'subdomain': full_domain,
                'ips': ips
            }
        except (dns.resolver.NXDOMAIN, dns.resolver.NoAnswer, dns.resolver.Timeout):
            return None
        except Exception:
            return None

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        执行子域名枚举

        Args:
            target: 主域名
            **kwargs: 可选参数
                - wordlist: 自定义子域名字典列表
                - max_workers: 最大线程数，默认20

        Returns:
            包含发现的子域名列表的结果字典
        """
        wordlist = kwargs.get('wordlist', self.COMMON_SUBDOMAINS)
        max_workers = kwargs.get('max_workers', 20)

        try:
            found_subdomains = []

            # 使用线程池并发检查
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                future_to_subdomain = {
                    executor.submit(self._check_subdomain, sub, target): sub
                    for sub in wordlist
                }

                for future in as_completed(future_to_subdomain):
                    result = future.result()
                    if result:
                        found_subdomains.append(result)

            # 按子域名排序
            found_subdomains.sort(key=lambda x: x['subdomain'])

            data = {
                'domain': target,
                'checked_count': len(wordlist),
                'found_count': len(found_subdomains),
                'subdomains': found_subdomains
            }

            return self._create_result(target, success=True, data=data)

        except Exception as e:
            return self._create_result(
                target,
                success=False,
                error=f"子域名枚举失败: {str(e)}"
            )
