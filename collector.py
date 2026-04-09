#!/usr/bin/env python3
"""
信息收集集成工具 - 主程序
支持模块化的信息收集功能，易于扩展

使用方法:
    python collector.py -t example.com -m whois
    python collector.py -t example.com -m dns ipinfo
    python collector.py -t example.com -m all
    python collector.py -l
"""
import argparse
import json
import sys
from typing import List, Dict, Any
from importlib import import_module

from modules.base import BaseModule

# ============================================================
# 模块注册表 - 添加新模块时只需在此处追加一行
# 格式: '命令行名称': '模块路径.类名'
# ============================================================
MODULE_REGISTRY = {
    # 原有模块
    'whois':             'modules.whois_module.WhoisModule',
    'dns':               'modules.dns_module.DNSModule',
    'portscan':          'modules.portscan_module.PortScanModule',
    'ipinfo':            'modules.ipinfo_module.IPInfoModule',
    'httpheader':        'modules.httpheader_module.HTTPHeaderModule',
    'subdomain':         'modules.subdomain_module.SubdomainModule',
    'sslcert':           'modules.sslcert_module.SSLCertModule',
    # 新增模块
    'asn':               'modules.asn_module.ASNModule',
    'ipreputation':      'modules.ipreputation_module.IPReputationModule',
    'certtransparency':  'modules.certtransparency_module.CertTransparencyModule',
    'reversedns':        'modules.reversedns_module.ReverseDNSModule',
    'threatintel':       'modules.threatintel_module.ThreatIntelModule',
    'ipprofile':         'modules.ipprofile_module.IPProfileModule',
}


class InfoCollector:
    """信息收集工具主类，负责动态加载和调度模块"""

    def __init__(self):
        self.modules: Dict[str, BaseModule] = {}
        self._load_modules()

    def _load_modules(self):
        """从注册表动态加载所有模块，加载失败的模块打印警告并跳过"""
        for module_name, module_path in MODULE_REGISTRY.items():
            try:
                import_path, class_name = module_path.rsplit('.', 1)
                mod = import_module(import_path)
                cls = getattr(mod, class_name)
                self.modules[module_name] = cls()
            except Exception as e:
                print(f"[警告] 加载模块 '{module_name}' 失败: {e}", file=sys.stderr)

    def list_modules(self) -> List[Dict[str, str]]:
        """返回所有已加载模块的名称和描述"""
        return [
            {'name': name, 'description': m.description}
            for name, m in self.modules.items()
        ]

    def run(self, module_names: List[str], target: str) -> List[Dict[str, Any]]:
        """
        依次执行指定的模块并收集结果

        Args:
            module_names: 要执行的模块名称列表
            target: 目标（域名 / IP / URL）

        Returns:
            所有模块的结果列表（统一格式）
        """
        results = []
        for name in module_names:
            print(f"\n[*] 正在执行模块: {name} ...", flush=True)
            if name not in self.modules:
                result = {
                    'success': False,
                    'module': name,
                    'target': target,
                    'data': None,
                    'error': f"模块 '{name}' 未注册或加载失败"
                }
            else:
                result = self.modules[name].collect(target)

            status = "[+] 成功" if result['success'] else f"[-] 失败: {result.get('error', '')}"
            print(f"    {status}", flush=True)
            results.append(result)

        return results


# ──────────────────────────────────────────────
# 输出格式化辅助函数
# ──────────────────────────────────────────────

def _print_banner():
    print("=" * 62)
    print("  信息收集集成工具 | Info Collector v1.0")
    print("=" * 62)


def _print_result(result: Dict[str, Any], verbose: bool):
    """格式化打印单个模块的结果"""
    print(f"\n{'-' * 62}")
    print(f"  模块: {result['module']}   目标: {result['target']}")
    status_text = "[成功]" if result['success'] else "[失败]"
    print(f"  状态: {status_text}")
    print(f"{'-' * 62}")

    if not result['success']:
        print(f"  错误: {result.get('error', '未知错误')}")
        return

    data = result.get('data') or {}

    if verbose:
        # 完整 JSON 输出
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        # 简洁摘要：只展示顶层字段，list/dict 显示长度
        for key, value in data.items():
            if isinstance(value, list):
                print(f"  {key}: [{len(value)} 条记录]")
                for item in value[:3]:          # 最多预览3条
                    print(f"      - {item}")
                if len(value) > 3:
                    print(f"      ... (共 {len(value)} 条，使用 -v 查看全部)")
            elif isinstance(value, dict):
                print(f"  {key}:")
                for k, v in list(value.items())[:4]:
                    print(f"      {k}: {v}")
                if len(value) > 4:
                    print(f"      ... (使用 -v 查看全部)")
            else:
                print(f"  {key}: {value}")


def _print_summary(results: List[Dict[str, Any]]):
    """打印执行统计摘要"""
    total = len(results)
    ok = sum(1 for r in results if r['success'])
    print(f"\n{'=' * 62}")
    print(f"  执行完毕 | 共 {total} 个模块，成功 {ok}，失败 {total - ok}")
    print(f"{'=' * 62}\n")


# ──────────────────────────────────────────────
# CLI 入口
# ──────────────────────────────────────────────

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog='collector.py',
        description='模块化信息收集集成工具',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python collector.py -l
  python collector.py -t example.com -m whois
  python collector.py -t example.com -m whois dns sslcert
  python collector.py -t example.com -m all
  python collector.py -t example.com -m all -v
  python collector.py -t example.com -m dns -o result.json
        """
    )
    parser.add_argument('-t', '--target',
                        help='目标（域名、IP 地址或 URL）')
    parser.add_argument('-m', '--modules', nargs='+', metavar='MODULE',
                        help='要执行的模块名称，可多选；使用 "all" 执行全部')
    parser.add_argument('-l', '--list', action='store_true',
                        help='列出所有可用模块')
    parser.add_argument('-v', '--verbose', action='store_true',
                        help='输出完整详细数据')
    parser.add_argument('-o', '--output', metavar='FILE',
                        help='将结果保存为 JSON 文件')
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    collector = InfoCollector()

    # ── 列出模块 ──────────────────────────────
    if args.list:
        _print_banner()
        print("\n可用的信息收集模块:\n")
        for info in collector.list_modules():
            print(f"  {info['name']:<14} {info['description']}")
        print()
        return 0

    # ── 检查必要参数 ──────────────────────────
    if not args.target or not args.modules:
        parser.print_help()
        return 1

    # ── 确定要执行的模块列表 ──────────────────
    if 'all' in args.modules:
        module_names = list(collector.modules.keys())
    else:
        module_names = args.modules

    _print_banner()
    print(f"\n  目标: {args.target}")
    print(f"  模块: {', '.join(module_names)}")

    # ── 执行模块 ──────────────────────────────
    results = collector.run(module_names, args.target)

    # ── 打印结果 ──────────────────────────────
    print(f"\n\n{'=' * 62}")
    print("  结果汇总")
    for result in results:
        _print_result(result, verbose=args.verbose)

    _print_summary(results)

    # ── 保存结果 ──────────────────────────────
    if args.output:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump(results, f, indent=2, ensure_ascii=False)
            print(f"[+] 结果已保存至: {args.output}\n")
        except Exception as e:
            print(f"[-] 保存失败: {e}", file=sys.stderr)
            return 1

    return 0


if __name__ == '__main__':
    sys.exit(main())
