# 📊 输出格式详解

> 信息收集工具的完整输出格式示例和说明

---

## 1️⃣ CLI 简洁模式输出

### 命令
```bash
python collector.py -t 8.8.8.8 -m ipinfo
```

### 输出格式

```
==============================================================
  信息收集集成工具 | Info Collector v1.0
==============================================================

  目标: 8.8.8.8
  模块: ipinfo

[*] 正在执行模块: ipinfo ...
    [+] 成功


==============================================================
  结果汇总

--------------------------------------------------------------
  模块: ipinfo   目标: 8.8.8.8
  状态: [成功]
--------------------------------------------------------------
  ip: 8.8.8.8
  country: United States
  country_code: US
  region: Virginia
  city: Ashburn
  zip: 20149
  latitude: 39.03
  longitude: -77.5
  timezone: America/New_York
  isp: Google LLC
  org: Google Public DNS
  as: AS15169 Google LLC

==============================================================
  执行完毕 | 共 1 个模块，成功 1，失败 0
==============================================================
```

### 说明
- 简洁模式（默认）显示关键字段
- 复杂数据类型显示摘要（[2 条记录]）
- 适合快速查看结果

---

## 2️⃣ 多模块查询输出

### 命令
```bash
python collector.py -t baidu.com -m portscan httpheader asn
```

### 输出格式

```
==============================================================
  信息收集集成工具 | Info Collector v1.0
==============================================================

  目标: baidu.com
  模块: portscan, httpheader, asn

[*] 正在执行模块: portscan ...
    [+] 成功

[*] 正在执行模块: httpheader ...
    [+] 成功

[*] 正在执行模块: asn ...
    [+] 成功


==============================================================
  结果汇总

--------------------------------------------------------------
  模块: portscan   目标: baidu.com
  状态: [成功]
--------------------------------------------------------------
  host: baidu.com
  ip: 110.242.74.102
  scanned_ports: 16
  open_ports_count: 2
  open_ports: [2 条记录]
      - {'port': 80, 'state': 'open', 'service': 'http'}
      - {'port': 443, 'state': 'open', 'service': 'https'}

--------------------------------------------------------------
  模块: httpheader   目标: baidu.com
  状态: [成功]
--------------------------------------------------------------
  url: https://www.baidu.com/
  status_code: 200
  server: bfe
  content_type: text/html
  powered_by: None
  security_headers:
      X-Frame-Options: None
      X-Content-Type-Options: None
      Strict-Transport-Security: None
      ... (使用 -v 查看全部)
  all_headers:
      Cache-Control: private, no-cache, no-store, proxy-revalidate, no-transform
      Content-Encoding: gzip
      Content-Length: 23
      Content-Type: text/html
      ... (使用 -v 查看全部)

--------------------------------------------------------------
  模块: asn   目标: baidu.com
  状态: [成功]
--------------------------------------------------------------
  ip: 110.242.74.102
  asn: AS9808
  asn_org: China Mobile Communications Corporation
  network: 110.242.0.0/15
  country: China
  country_code: CN
  region: Beijing
  city: Beijing
  ... (更多字段)

==============================================================
  执行完毕 | 共 3 个模块，成功 3，失败 0
==============================================================
```

---

## 3️⃣ 详细模式输出 (-v 参数)

### 命令
```bash
python collector.py -t 8.8.8.8 -m ipinfo -v
```

### 输出格式

```
==============================================================
  信息收集集成工具 | Info Collector v1.0
==============================================================

  目标: 8.8.8.8
  模块: ipinfo

[*] 正在执行模块: ipinfo ...
    [+] 成功


==============================================================
  结果汇总

--------------------------------------------------------------
  模块: ipinfo   目标: 8.8.8.8
  状态: [成功]
--------------------------------------------------------------

详细数据:
{
  "ip": "8.8.8.8",
  "country": "United States",
  "country_code": "US",
  "region": "California",
  "city": "Mountain View",
  "zip": "94043",
  "latitude": 37.42301,
  "longitude": -122.083352,
  "timezone": "America/Los_Angeles",
  "isp": "Google LLC",
  "org": "Google Public DNS",
  "as": "AS15169 Google LLC",
  "currency": "USD",
  "languages": "en-US,es-US,haw,fr"
}

==============================================================
  执行完毕 | 共 1 个模块，成功 1，失败 0
==============================================================
```

### 说明
- `-v` 参数显示完整的JSON数据
- 所有字段都显示，无摘要处理
- 用于后续数据处理或深入分析

---

## 4️⃣ JSON 文件导出 (-o 参数)

### 命令
```bash
python collector.py -t 8.8.8.8 -m ipinfo portscan httpheader -o report.json
```

### 生成的 JSON 文件结构

```json
[
  {
    "success": true,
    "module": "ipinfo",
    "target": "8.8.8.8",
    "data": {
      "ip": "8.8.8.8",
      "country": "United States",
      "country_code": "US",
      "region": "California",
      "city": "Mountain View",
      "zip": "94043",
      "latitude": 37.42301,
      "longitude": -122.083352,
      "timezone": "America/Los_Angeles",
      "isp": "Google LLC",
      "org": "Google Public DNS",
      "as": "AS15169 Google LLC"
    },
    "error": null
  },
  {
    "success": true,
    "module": "portscan",
    "target": "8.8.8.8",
    "data": {
      "host": "8.8.8.8",
      "ip": "8.8.8.8",
      "scanned_ports": 16,
      "open_ports_count": 2,
      "open_ports": [
        {
          "port": 80,
          "state": "open",
          "service": "http"
        },
        {
          "port": 443,
          "state": "open",
          "service": "https"
        }
      ]
    },
    "error": null
  },
  {
    "success": true,
    "module": "httpheader",
    "target": "8.8.8.8",
    "data": {
      "url": "https://8.8.8.8/",
      "status_code": 200,
      "server": "nginx/1.18.0",
      "content_type": "text/html; charset=utf-8",
      "powered_by": null,
      "security_headers": {
        "X-Frame-Options": "DENY",
        "X-Content-Type-Options": "nosniff",
        "Strict-Transport-Security": "max-age=31536000; includeSubDomains",
        "Content-Security-Policy": "default-src 'self'",
        "X-XSS-Protection": "1; mode=block"
      },
      "all_headers": {
        "Cache-Control": "max-age=3600, public",
        "Content-Encoding": "gzip",
        "Content-Type": "text/html; charset=utf-8",
        "Server": "nginx/1.18.0",
        "X-Content-Type-Options": "nosniff",
        "X-Frame-Options": "DENY",
        "X-XSS-Protection": "1; mode=block"
      }
    },
    "error": null
  }
]
```

### 说明
- 标准JSON格式，UTF-8编码
- 数组结构，包含所有模块结果
- 便于后续处理和集成

---

## 5️⃣ 错误处理输出

### 场景1：模块加载失败

```
[警告] 加载模块 'dns' 失败: No module named 'dns'

==============================================================
  信息收集集成工具 | Info Collector v1.0
==============================================================

可用的信息收集模块:

  portscan           扫描目标主机的开放端口
  ipinfo             查询IP地址的归属地信息
  httpheader         获取网站的HTTP响应头信息
  asn                查询IP的ASN信息
```

### 场景2：模块执行失败

```
[*] 正在执行模块: reversedn ...
    [-] 失败: 模块 'reversedns' 未注册或加载失败

--------------------------------------------------------------
  模块: reversedns   目标: 1.2.3.4
  状态: [失败]
--------------------------------------------------------------
  错误: 模块 'reversedns' 未注册或加载失败

==============================================================
  执行完毕 | 共 1 个模块，成功 0，失败 1
==============================================================
```

### 场景3：网络超时

```
[-] 证书透明度查询失败: 请求超时（crt.sh响应较慢，请稍后重试）

--------------------------------------------------------------
  模块: certtransparency   目标: google.com
  状态: [失败]
--------------------------------------------------------------
  错误: 请求超时（crt.sh响应较慢，请稍后重试）
```

---

## 6️⃣ 模块列表输出

### 命令
```bash
python collector.py -l
```

### 输出格式

```
==============================================================
  信息收集集成工具 | Info Collector v1.0
==============================================================

可用的信息收集模块:

  whois              查询域名或IP的WHOIS注册信息
  dns                查询域名的DNS记录（A、AAAA、MX、NS、TXT等）
  portscan           扫描目标主机的开放端口
  ipinfo             查询IP地址的归属地信息（地理位置、ISP等）
  httpheader         获取网站的HTTP响应头信息（服务器类型、安全头等）
  subdomain          枚举目标域名的子域名
  sslcert            获取网站的SSL/TLS证书详细信息
  asn                查询IP的ASN信息（自治系统号、网络范围、组织等）
  ipreputation       查询IP信誉（恶意活动记录、滥用评分、威胁等级）
  certtransparency   查询证书透明度日志（历史证书、子域名发现）
  threatintel        查询威胁情报（恶意IP/域名、关联威胁、攻击活动）
```

---

## 7️⃣ 数据格式说明

### 统一返回格式

所有模块都返回以下统一格式：

```python
{
    'success': bool,        # 是否执行成功
    'module': str,          # 模块名称
    'target': str,          # 查询目标
    'data': Any,            # 收集到的数据（模块特定）
    'error': str or None    # 错误信息（如果有）
}
```

### 数据类型示例

| 模块 | 数据类型 | 示例 |
|------|---------|------|
| ipinfo | dict | `{"ip": "1.2.3.4", "country": "US", ...}` |
| portscan | dict with list | `{"open_ports": [80, 443], ...}` |
| dns | dict with lists | `{"A": ["1.2.3.4"], "MX": [...]}` |
| asn | dict | `{"asn": "AS15169", "org": "Google", ...}` |
| threatintel | dict with lists | `{"pulses": [...], "reputation": {...}}` |

---

## 8️⃣ 性能指标

### 查询时间预期

| 模块 | 平均耗时 | 范围 |
|------|---------|------|
| ipinfo | <1秒 | 0.5-2秒 |
| portscan | 2-5秒 | 取决于超时设置 |
| httpheader | 1-3秒 | 网络延迟 |
| dns | 1-2秒 | DNS响应 |
| asn | <1秒 | 0.5-2秒 |
| sslcert | 2-5秒 | SSL握手 |
| certtransparency | 10-30秒 | API响应较慢 |
| threatintel | 1-3秒 | API响应 |

### 批量查询性能

- 10个目标：30-60秒
- 50个目标：2-3分钟
- 100个目标：4-6分钟

---

## 9️⃣ 输出导出选项

### 保存为 JSON
```bash
python collector.py -t target -m all -o results.json
```

### 保存为 CSV（需要后处理）
```bash
python collector.py -t target -m all -o results.json
# 然后使用 jq 或 Python 转换为 CSV
```

### 管道处理
```bash
python collector.py -t target -m all -v | grep -i "risk"
```

---

## 🔟 自定义输出

### 通过 Python 编程使用

```python
from collector import InfoCollector

collector = InfoCollector()
results = collector.run_multiple(['ipinfo', 'asn'], '8.8.8.8')

# 处理结果
for result in results:
    if result['success']:
        print(f"{result['module']}: {result['data']}")
    else:
        print(f"{result['module']} failed: {result['error']}")
```

---

## 总结

| 模式 | 用途 | 命令 |
|------|------|------|
| **简洁模式** | 快速查看 | `-t target -m module` |
| **详细模式** | 完整数据 | `-t target -m module -v` |
| **JSON导出** | 后续处理 | `-t target -m module -o file.json` |
| **列表模式** | 查看所有 | `-l` |
| **组合模式** | 完整报告 | `-t target -m all -v -o report.json` |

---

**选择合适的输出格式能显著提升工作效率！** 📊
