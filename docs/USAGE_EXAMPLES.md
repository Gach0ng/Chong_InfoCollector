# 🎯 使用示例和输出格式

> 完整的使用示例和各种查询场景的输出展示

---

## 📋 快速参考

```bash
# 列出所有模块
python collector.py -l

# 单模块查询
python collector.py -t 8.8.8.8 -m ipinfo

# 多模块查询
python collector.py -t example.com -m ipinfo portscan asn

# 执行所有模块
python collector.py -t example.com -m all

# 详细输出
python collector.py -t 8.8.8.8 -m ipinfo -v

# 保存为JSON
python collector.py -t example.com -m all -o report.json

# 完整分析
python collector.py -t example.com -m all -v -o full_report.json
```

---

## 🔍 场景1：快速IP信息查询

### 命令
```bash
python collector.py -t 8.8.8.8 -m ipinfo
```

### 输出摘要
```
  目标: 8.8.8.8
  模块: ipinfo
  
  ip: 8.8.8.8
  country: United States
  country_code: US
  region: California
  city: Mountain View
  isp: Google LLC
  org: Google Public DNS
  as: AS15169 Google LLC
```

### 关键信息
- IP地址：8.8.8.8
- 位置：美国加州山景城
- 运营商：Google LLC
- ASN：AS15169

---

## 🌐 场景2：域名全面分析

### 命令
```bash
python collector.py -t example.com -m ipinfo portscan asn sslcert
```

### 返回结果包括
- IP地址和地理位置信息
- 开放端口列表（端口号、服务）
- ASN信息（自治系统号、组织）
- SSL证书详情（有效期、颁发者）

---

## 📊 场景3：JSON导出用于分析

### 命令
```bash
python collector.py -t 8.8.8.8 -m ipinfo asn -v -o analysis.json
```

### 生成的JSON结构
```json
[
  {
    "success": true,
    "module": "ipinfo",
    "target": "8.8.8.8",
    "data": {
      "ip": "8.8.8.8",
      "country": "United States",
      "isp": "Google LLC"
    },
    "error": null
  }
]
```

---

## 🎯 场景4：端口和HTTP头分析

### 命令
```bash
python collector.py -t baidu.com -m portscan httpheader
```

### 包含信息
- 开放端口：80, 443
- HTTP响应头
- 服务器类型
- 安全配置评估

---

## 🔐 场景5：SSL证书检查

### 命令
```bash
python collector.py -t github.com -m sslcert -v
```

### 包含信息
- 证书主体和颁发者
- 有效期和剩余天数
- TLS版本
- 密码套件强度
- 主题备用名称(SAN)

---

## 📈 场景6：批量查询

### 脚本示例
```bash
for ip in 8.8.8.8 1.1.1.1 114.114.114.114; do
  python collector.py -t $ip -m ipinfo -o result_$ip.json
done
```

### 输出
- 为每个IP生成单独的JSON文件
- 便于后续批量处理和对比分析

---

## 💡 最佳实践

1. **快速查询**：使用简洁模式（默认）
2. **数据分析**：使用详细模式(-v)或JSON导出(-o)
3. **批量处理**：使用JSON导出，然后用脚本处理
4. **自动化**：编程调用，不依赖CLI输出格式
5. **报告生成**：使用JSON导出，然后转换为HTML/PDF

---

## 📋 命令参数说明

| 参数 | 说明 |
|------|------|
| `-t, --target TARGET` | 目标（IP/域名/URL） |
| `-m, --modules MODULE` | 模块名称（支持多个） |
| `-l, --list` | 列出所有模块 |
| `-v, --verbose` | 显示完整JSON数据 |
| `-o, --output FILE` | 保存到JSON文件 |

---

**更多示例请查看其他文档！**
