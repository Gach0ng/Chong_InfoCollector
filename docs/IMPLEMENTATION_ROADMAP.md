# 🗺️ 信息收集工具 - 实现路线图

> 从当前的13个模块扩展到专业级OSINT平台的详细路线图

---

## 📊 当前状态 vs 目标状态

```
当前状态 (v1.0)          目标状态 (v2.0 - v3.0)
├─ 13个模块              ├─ 30+个模块
├─ 55%覆盖率             ├─ 85%覆盖率
├─ 基础查询              ├─ 深度分析
├─ 单点数据              ├─ 多源融合
├─ CLI界面               ├─ Web仪表盘
├─ 无历史记录            ├─ 完整时间序列
├─ 无风险评分            ├─ 智能评分模型
└─ 手工操作              └─ 自动化工作流
```

---

## 🎯 Phase 1: 核心能力补齐（第1-2周）

### 目标
实现5个关键功能，覆盖率提升至 70%

### 模块1：域名历史记录追踪 (domain_history_module.py)

```python
# 模块架构
class DomainHistoryModule(BaseModule):
    """域名历史记录追踪模块"""
    
    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        查询域名的历史记录
        
        数据源:
        1. SecurityTrails API - DNS历史
        2. Wayback Machine - 网页快照
        3. urlscan.io - URL历史
        4. DNS.BUFFERED - 被动DNS
        """
        
        # 实现步骤
        results = {
            'dns_history': self._get_dns_history(target),
            'whois_history': self._get_whois_history(target),
            'webpage_snapshots': self._get_wayback_snapshots(target),
            'url_history': self._get_urlscan_history(target),
            'timeline': self._build_timeline(),
            'changes': self._detect_changes(),
            'risk_events': self._correlate_risk_events()
        }
        
        return self._create_result(target, success=True, data=results)
    
    def _get_dns_history(self, domain: str):
        """获取DNS历史记录"""
        # SecurityTrails API集成
        # 返回: [(date, ip, ttl, type), ...]
        pass
    
    def _detect_changes(self):
        """检测重大变更事件"""
        # 识别:
        # - IP切换
        # - 域名转移
        # - 注册商变更
        # - WHOIS信息变更
        pass
    
    def _correlate_risk_events(self):
        """关联安全事件"""
        # 查询历史IP是否涉及:
        # - 已知恶意活动
        # - APT基础设施
        # - 僵尸网络
        pass
```

**预期输出**
```json
{
  "domain": "example.com",
  "dns_history": [
    {"date": "2024-03-01", "ip": "1.2.3.4", "type": "A"},
    {"date": "2024-02-15", "ip": "5.6.7.8", "type": "A"}
  ],
  "major_changes": [
    {
      "date": "2024-02-15",
      "type": "IP_CHANGE",
      "from": "5.6.7.8",
      "to": "1.2.3.4",
      "risk_level": "HIGH",
      "reason": "新IP属于AWS，可能迁移到云"
    }
  ],
  "risk_correlations": [
    {
      "ip": "5.6.7.8",
      "risk": "已知APT基础设施",
      "source": "AlienVault OTX"
    }
  ]
}
```

---

### 模块2：Web指纹识别 (web_fingerprint_module.py)

```python
class WebFingerprintModule(BaseModule):
    """Web应用指纹识别模块"""
    
    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        识别Web应用的技术栈和版本
        
        识别层次:
        1. 服务器和操作系统
        2. Web框架和CMS
        3. 第三方库和插件
        4. 前端库和框架
        5. 隐藏的服务和后门
        """
        
        results = {
            'server_info': self._identify_server(target),
            'cms_detection': self._detect_cms(target),
            'framework_detection': self._detect_frameworks(target),
            'plugin_detection': self._detect_plugins(target),
            'frontend_libraries': self._detect_frontend_libs(target),
            'hidden_services': self._detect_hidden_services(target),
            'cve_mapping': self._map_cves(target),
            'risk_assessment': self._assess_risk()
        }
        
        return self._create_result(target, success=True, data=results)
    
    def _detect_cms(self, url: str):
        """检测CMS系统"""
        # 使用Wappalyzer数据库
        # 检查:
        # - WordPress主题和插件
        # - Drupal模块
        # - Joomla组件
        # - Magento扩展
        pass
    
    def _map_cves(self, technologies: List):
        """映射已知CVE"""
        # 对于每个检测到的技术:
        # 查询NVD数据库
        # 返回相关CVE列表
        pass
```

**预期输出**
```json
{
  "url": "www.example.com",
  "server": {
    "web_server": "Apache/2.4.41",
    "os": "Ubuntu 20.04",
    "php_version": "7.4.3"
  },
  "cms": {
    "name": "WordPress",
    "version": "5.8.3",
    "confidence": 0.98,
    "cves": [
      {"id": "CVE-2023-12345", "severity": "CRITICAL"}
    ]
  },
  "plugins": [
    {
      "name": "WooCommerce",
      "version": "5.0.0",
      "cves": 2,
      "highest_severity": "HIGH"
    }
  ],
  "frontend_libs": [
    {"name": "jQuery", "version": "3.5.1", "outdated": true}
  ],
  "risk_score": 8.5,
  "risk_level": "HIGH"
}
```

---

### 模块3：IP段和网络分析 (ip_network_module.py)

```python
class IPNetworkModule(BaseModule):
    """IP段和网络拓扑分析模块"""
    
    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        分析IP所属的网络段和组织
        
        功能:
        1. CIDR块识别
        2. 同组织其他IP段
        3. 网络拓扑分析
        4. 相关域名查询
        """
        
        results = {
            'ip': target,
            'cidr_block': self._get_cidr_block(target),
            'organization': self._get_organization(target),
            'related_ip_ranges': self._find_related_ranges(target),
            'related_domains': self._find_related_domains(target),
            'network_topology': self._analyze_topology(target),
            'risk_assessment': self._assess_network_risk()
        }
        
        return self._create_result(target, success=True, data=results)
    
    def _find_related_ranges(self, ip: str):
        """查找同组织的其他IP段"""
        # 通过WHOIS查询组织名称
        # 查询该组织拥有的所有IP段
        # 返回: [cidr1, cidr2, ...]
        pass
    
    def _find_related_domains(self, cidr: str):
        """查找该IP段上的域名"""
        # 查询数据源:
        # - Censys (证书)
        # - Shodan (服务)
        # - DNS记录
        pass
```

**预期输出**
```json
{
  "ip": "1.2.3.4",
  "cidr": "1.2.0.0/16",
  "organization": "Company XYZ",
  "related_ip_ranges": [
    "1.2.0.0/16",
    "1.3.0.0/16",
    "1.4.0.0/16"
  ],
  "related_domains": [
    "example.com",
    "api.example.com",
    "cdn.example.com"
  ],
  "network_stats": {
    "total_ips": 65536,
    "active_ips": 1250,
    "open_ports": 450,
    "risk_ips": 45
  }
}
```

---

### 模块4：邮件服务器侦察 (email_recon_module.py)

```python
class EmailReconModule(BaseModule):
    """邮件服务器和配置侦察模块"""
    
    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        侦察邮件服务器配置和员工邮箱
        
        功能:
        1. MX记录查询
        2. SPF/DKIM/DMARC检查
        3. 邮箱格式推断
        4. 泄露邮箱查询
        5. 邮件服务提供商识别
        """
        
        results = {
            'mx_records': self._get_mx_records(target),
            'email_security': self._check_email_security(target),
            'email_format': self._infer_email_format(target),
            'leaked_emails': self._check_leaked_emails(target),
            'email_provider': self._identify_provider(target),
            'employee_emails': self._enumerate_employees(target),
            'risk_assessment': self._assess_email_risk()
        }
        
        return self._create_result(target, success=True, data=results)
    
    def _check_email_security(self, domain: str):
        """检查邮件安全配置"""
        # SPF检查
        # DKIM检查
        # DMARC检查
        # 返回安全评分
        pass
    
    def _infer_email_format(self, domain: str):
        """推断邮箱格式"""
        # 通过LinkedIn/GitHub等数据源
        # 推断常见邮箱格式
        # 返回: [(format, confidence), ...]
        pass
    
    def _check_leaked_emails(self, domain: str):
        """查询泄露邮箱"""
        # 集成Have I Been Pwned API
        # 查询该域名的泄露邮箱
        pass
```

**预期输出**
```json
{
  "domain": "example.com",
  "mx_records": [
    {"priority": 10, "host": "mail.example.com"},
    {"priority": 20, "host": "mail2.example.com"}
  ],
  "email_security": {
    "spf": "v=spf1 include:_spf.google.com ~all",
    "spf_valid": true,
    "dkim": true,
    "dmarc": "p=none",
    "dmarc_strict": false,
    "security_score": 6.5
  },
  "email_formats": [
    {"format": "firstname.lastname@example.com", "confidence": 0.95},
    {"format": "flastname@example.com", "confidence": 0.75}
  ],
  "leaked_emails": {
    "total": 156,
    "breaches": [
      {"email": "admin@example.com", "breach": "LinkedIn 2021"},
      {"email": "user@example.com", "breach": "Collection #1"}
    ]
  }
}
```

---

### 模块5：CVE关联查询 (cve_lookup_module.py)

```python
class CVELookupModule(BaseModule):
    """CVE漏洞关联查询模块"""
    
    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        查询应用相关的CVE漏洞
        
        功能:
        1. 应用版本识别
        2. CVE数据库查询
        3. 漏洞严重性评估
        4. 利用代码可用性
        5. 在野利用情况
        """
        
        results = {
            'application': kwargs.get('app_name'),
            'version': kwargs.get('version'),
            'cves': self._query_cves(kwargs.get('app_name'), kwargs.get('version')),
            'exploit_availability': self._check_exploits(),
            'in_the_wild': self._check_in_the_wild(),
            'patch_status': self._check_patches(),
            'risk_assessment': self._assess_cve_risk()
        }
        
        return self._create_result(target, success=True, data=results)
    
    def _query_cves(self, app: str, version: str):
        """查询NVD数据库"""
        # 集成NVD API
        # 查询特定应用版本的CVE
        # 返回: [cve_obj, ...]
        pass
    
    def _check_in_the_wild(self):
        """检查在野利用"""
        # 查询数据源:
        # - Shodan (已被利用的IP)
        # - Censys (易受攻击的服务)
        # - 安全新闻
        pass
```

**预期输出**
```json
{
  "application": "WordPress",
  "version": "5.8.3",
  "cves": [
    {
      "id": "CVE-2023-12345",
      "title": "Remote Code Execution",
      "severity": "CRITICAL",
      "cvss": 9.8,
      "description": "...",
      "affected_versions": ["5.8.0", "5.8.1", "5.8.2", "5.8.3"],
      "fixed_version": "6.0.0",
      "exploit_available": true,
      "in_the_wild": true,
      "in_the_wild_count": 1250,
      "patch_available": true
    }
  ],
  "summary": {
    "total_cves": 8,
    "critical": 2,
    "high": 3,
    "medium": 2,
    "low": 1,
    "exploitable": 5,
    "patched": false
  }
}
```

---

## 🎯 Phase 2: 人力情报整合（第3-4周）

### 模块6：员工信息收集 (humint_module.py)

```python
class HUMINTModule(BaseModule):
    """人力情报收集模块"""
    
    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        """
        收集组织员工信息
        
        数据源:
        1. LinkedIn (公开数据)
        2. GitHub (代码提交)
        3. Twitter/社交媒体
        4. 新闻和新闻稿
        5. 泄露数据库
        """
        
        results = {
            'organization': target,
            'employee_count': self._estimate_employee_count(target),
            'key_personnel': self._identify_key_personnel(target),
            'technical_stack': self._infer_tech_stack(target),
            'leaked_credentials': self._find_leaked_creds(target),
            'social_presence': self._map_social_presence(target),
            'risk_assessment': self._assess_humint_risk()
        }
        
        return self._create_result(target, success=True, data=results)
    
    def _identify_key_personnel(self, org: str):
        """识别关键人员"""
        # 通过LinkedIn查询
        # 识别: CEO, CISO, CTO, 安全团队负责人
        # 返回: [person_obj, ...]
        pass
    
    def _infer_tech_stack(self, org: str):
        """推断技术栈"""
        # 通过GitHub员工账户
        # 分析使用的编程语言和框架
        # 返回: {language: count, ...}
        pass
```

---

## 🏗️ Phase 3: 分析和报告（第5-6周）

### 模块7：风险评分模型 (risk_scoring_module.py)

```python
class RiskScoringModule(BaseModule):
    """综合风险评分模块"""
    
    def score(self, target_data: Dict) -> Dict[str, Any]:
        """
        计算综合风险评分
        
        评分维度:
        1. 基础设施成熟度 (20%)
        2. 安全配置评分 (25%)
        3. 已知漏洞 (30%)
        4. 外部暴露程度 (15%)
        5. 员工安全意识 (10%)
        """
        
        scores = {
            'infrastructure_maturity': self._score_infrastructure(target_data),
            'security_config': self._score_security_config(target_data),
            'vulnerability_risk': self._score_vulnerabilities(target_data),
            'exposure_level': self._score_exposure(target_data),
            'employee_risk': self._score_employee_risk(target_data),
        }
        
        # 加权计算总分
        total_score = (
            scores['infrastructure_maturity'] * 0.20 +
            scores['security_config'] * 0.25 +
            scores['vulnerability_risk'] * 0.30 +
            scores['exposure_level'] * 0.15 +
            scores['employee_risk'] * 0.10
        )
        
        return {
            'total_score': total_score,
            'risk_level': self._get_risk_level(total_score),
            'dimension_scores': scores,
            'recommendations': self._generate_recommendations(scores)
        }
```

---

## 📊 完整模块清单（Phase 1-3）

```
Phase 1 (第1-2周) - 核心能力
├─ domain_history_module.py          域名历史追踪
├─ web_fingerprint_module.py         Web指纹识别
├─ ip_network_module.py              IP段分析
├─ email_recon_module.py             邮件侦察
└─ cve_lookup_module.py              CVE关联

Phase 2 (第3-4周) - 人力情报
├─ humint_module.py                  员工信息
├─ github_analysis_module.py         GitHub分析
├─ social_media_module.py            社交媒体
└─ leaked_data_module.py             泄露数据

Phase 3 (第5-6周) - 分析报告
├─ risk_scoring_module.py            风险评分
├─ anomaly_detection_module.py       异常检测
├─ relationship_graph_module.py      关系图谱
├─ dashboard_generator.py            仪表盘
└─ report_generator.py               报告生成

总计: 18个新模块 + 13个原有 = 31个模块
覆盖率: 85%+
```

---

## 💻 技术栈建议

### 后端扩展
```python
# 数据处理
pandas              # 数据分析
numpy               # 数值计算

# 数据库
sqlalchemy          # ORM
psycopg2            # PostgreSQL
redis               # 缓存

# 异步处理
asyncio             # 异步编程
aiohttp             # 异步HTTP

# 爬虫和解析
beautifulsoup4      # HTML解析
selenium            # 浏览器自动化
playwright          # 现代浏览器自动化

# 数据可视化
plotly              # 交互式图表
networkx            # 图论分析
```

### 前端（可选）
```javascript
// Web框架
Vue.js / React      // 前端框架
D3.js               // 数据可视化
Cytoscape.js        // 图谱展示

// 实时更新
WebSocket           // 实时通信
Server-Sent Events  // 服务器推送
```

---

## 📈 预期效果

### 功能覆盖率提升

```
当前: 55% (28/51)
Phase 1后: 70% (36/51)
Phase 2后: 78% (40/51)
Phase 3后: 85% (43/51)
```

### 数据源增长

```
当前: 10个免费API
Phase 1: 15个API
Phase 2: 18个API
Phase 3: 22个API
```

### 模块增长

```
当前: 13个模块
Phase 1: 18个模块
Phase 2: 22个模块
Phase 3: 31个模块
```

---

## ⏱️ 时间和资源估计

```
Phase 1: 10-14个工作日
├─ 需求分析: 1天
├─ 设计: 2天
├─ 开发: 7天
├─ 测试: 2天
└─ 文档: 1天

Phase 2: 12-16个工作日
├─ 开发: 9天
├─ 测试: 2天
├─ 文档: 1天
└─ 集成: 2天

Phase 3: 14-18个工作日
├─ 开发: 10天
├─ 测试: 3天
├─ 文档: 1天
└─ 优化: 2天

总计: 36-48个工作日 (约6-8周)
```

---

## ✅ 成功指标

```
功能指标:
✅ 支持30+个模块
✅ 85%功能覆盖率
✅ 22个数据源集成

性能指标:
✅ 单个查询<5秒
✅ 批量查询支持
✅ 缓存命中率>80%

质量指标:
✅ 代码覆盖率>80%
✅ 文档完整度100%
✅ 用户满意度>4.5/5

安全指标:
✅ API密钥加密存储
✅ 审计日志完整
✅ 隐私合规性检查
```

---

## 🎯 立即行动

### 下周任务
```
Day 1-2: 需求细化和设计评审
Day 3-4: SecurityTrails API集成
Day 5: Wappalyzer指纹库集成
```

### 关键决策
```
1. 选择数据库: PostgreSQL vs SQLite
2. 缓存方案: Redis vs 本地缓存
3. 前端框架: Vue vs React
4. 部署方式: Docker vs 直接部署
```

---

*路线图版本: v1.0*  
*最后更新: 2026-04-09*  
*预计完成: 2026-05-31*
