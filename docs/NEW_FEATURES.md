# 新增功能说明

## 📚 新增模块清单

### 1. ASN模块 (`asn`)
**功能**：查询IP的自治系统号（ASN）和网络信息

**命令**：
```bash
python collector.py -t 8.8.8.8 -m asn
```

**输出信息**：
- ASN号码和组织名称
- 网络地址范围
- 地理位置（国家、城市）
- ISP和时区
- 币种和语言

**实现方式**：
- 使用 ipapi.co 免费API
- 使用 bgpview.io 获取详细ASN信息
- 无需配置API密钥

---

### 2. IP信誉查询模块 (`ipreputation`)
**功能**：查询IP的恶意活动记录和信誉评分

**命令**：
```bash
# 无API密钥（显示信息）
python collector.py -t 192.168.1.1 -m ipreputation

# 使用API密钥（完整信息）
export ABUSEIPDB_API_KEY=your_api_key
python collector.py -t 192.168.1.1 -m ipreputation
```

**输出信息**：
- 滥用置信度评分（0-100）
- 威胁等级（Clean/Low/Medium/High）
- 恶意活动报告
- 攻击类型
- 最后报告时间

**获取API密钥**：
1. 访问 https://www.abuseipdb.com/account/api
2. 免费账户可申请API密钥
3. 每天300次免费请求

---

### 3. 证书透明度模块 (`certtransparency`)
**功能**：查询SSL证书历史记录和发现子域名

**命令**：
```bash
python collector.py -t example.com -m certtransparency
python collector.py -t example.com -m certtransparency -v  # 详细输出
```

**输出信息**：
- 历史SSL证书列表
- 发现的子域名
- 发证机构统计
- 证书有效期
- 匹配的域名标识

**实现方式**：
- 使用 crt.sh 免费API（无需密钥）
- 可发现所有注册过SSL证书的子域名
- 查询时间较长（30秒左右）

---

### 4. 反向DNS模块 (`reversedns`)
**功能**：反向解析IP地址为域名（PTR记录查询）

**命令**：
```bash
python collector.py -t 8.8.8.8 -m reversedns
```

**输出信息**：
- PTR记录（反向DNS）
- 验证的域名（正向查询确认）
- socket和DNS两种查询方式结果

**特点**：
- 双重验证PTR记录
- 自动过滤无效结果
- 需要 dnspython 库

---

### 5. 威胁情报模块 (`threatintel`)
**功能**：查询AlienVault OTX威胁情报库

**命令**：
```bash
# 无API密钥（显示提示）
python collector.py -t malicious-domain.com -m threatintel

# 使用API密钥（完整情报）
export OTX_API_KEY=your_otx_api_key
python collector.py -t 1.2.3.4 -m threatintel
```

**输出信息**：
- 威胁情报脉冲（Pulse）列表
- 关联的恶意活动
- 恶意样本统计
- APT / 攻击活动标签
- 信誉评分
- 参考链接

**获取API密钥**：
1. 访问 https://otx.alienvault.com/
2. 注册免费账户
3. 在设置中生成API Key

**威胁评估等级**：
- Clean：无威胁情报
- Low：少量情报（<5条Pulse）
- Medium：中等情报（5-20条Pulse）
- High：大量情报（>20条Pulse）

---

### 6. IP综合画像模块 (`ipprofile`)
**功能**：聚合所有信息模块生成完整的IP信息画像

**命令**：
```bash
# 基础画像
python collector.py -t 8.8.8.8 -m ipprofile

# 包含端口扫描
python collector.py -t example.com -m ipprofile --include-portscan

# 详细输出
python collector.py -t 8.8.8.8 -m ipprofile -v
```

**输出信息**：
- 基础IP信息（地理位置、ISP）
- ASN详情
- 反向DNS记录
- 开放端口（可选）
- 综合评估
- 风险评分和等级

**综合评估包含**：
- 地理位置分析
- ASN信息
- 反向DNS验证
- 开放端口风险
- 总体评估总结

**风险评分**（0-100）：
- 低风险（<30）
- 中等风险（30-60）
- 高风险（60-80）
- 严重（>80）

---

## 🚀 使用示例

### 示例1：IP完整信息收集
```bash
python collector.py -t 1.2.3.4 -m ipinfo asn reversedns ipreputation -v -o ip_report.json
```

### 示例2：域名全面分析
```bash
python collector.py -t example.com -m certtransparency threatintel sslcert
```

### 示例3：快速风险评估
```bash
python collector.py -t 192.168.1.1 -m ipprofile asn ipreputation
```

### 示例4：子域名发现
```bash
python collector.py -t example.com -m certtransparency -v
# 关注 discovered_subdomains 字段
```

### 示例5：完整安全扫描
```bash
python collector.py -t example.com -m all -v -o complete_report.json
```

---

## 📊 模块依赖关系

| 模块 | 依赖库 | 外部API | 是否免费 |
|------|--------|--------|--------|
| asn | requests | ipapi.co, bgpview.io | ✅ |
| ipreputation | requests | AbuseIPDB | ⚠️ (需密钥) |
| certtransparency | requests | crt.sh | ✅ |
| reversedns | dnspython | 本地DNS | ✅ |
| threatintel | requests | AlienVault OTX | ⚠️ (需密钥) |
| ipprofile | 其他模块 | 多个 | ✅ (大部分) |

---

## 🔧 API密钥配置

### AbuseIPDB API密钥
```bash
# 方式1：环境变量
export ABUSEIPDB_API_KEY=your_key_here

# 方式2：在代码中传递
python collector.py -t 1.2.3.4 -m ipreputation --api-key your_key_here
```

### OTX API密钥
```bash
# 方式1：环境变量
export OTX_API_KEY=your_key_here

# 方式2：在代码中传递
python collector.py -t 1.2.3.4 -m threatintel --api-key your_key_here
```

---

## ⚠️ 注意事项

1. **API速率限制**
   - crt.sh：无限制（但服务器响应较慢）
   - ipapi.co：每月无限制
   - AbuseIPDB免费版：300请求/天
   - OTX：2000请求/day

2. **网络连接**
   - 部分API仅支持HTTPS
   - 某些地区可能无法访问国外API
   - 建议配置代理

3. **数据准确性**
   - 免费API数据可能不如商业API准确
   - 某些信息可能过时
   - 建议结合多个数据源验证

4. **隐私和法律**
   - 仅用于授权的安全测试
   - 遵守相关法律法规
   - 尊重隐私政策

---

## 🔜 后续可扩展功能

由于无法实现的功能（需商业API）：
1. ❌ 资产测绘（Shodan/Fofa/Quake）
2. ❌ 攻击画像分析（需要威胁情报平台）
3. ❌ 关联样本分析（需要沙箱平台）
4. ❌ 公开报告订阅（需要商业平台）

建议集成方案：
- 可与 VirusTotal API 集成（文件/URL检测）
- 可与 Shodan 集成（需付费）
- 可与 OSINT 工具集成（TheHarvester等）

