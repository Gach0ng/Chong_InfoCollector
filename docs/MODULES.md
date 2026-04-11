# Module Documentation

Detailed documentation for all available modules.

## Core Modules

### 1. IP Info Module (`ipinfo`)

Query IP address geolocation and ISP information.

**Command:**
```bash
python collector.py -t 8.8.8.8 -m ipinfo
```

**Output:**
- IP address
- Country, region, city
- Coordinates (latitude/longitude)
- ISP and organization
- AS number
- Timezone

**Data Source:** ip-api.com (free, no API key required)

---

### 2. Port Scan Module (`portscan`)

Scan common ports on target host.

**Command:**
```bash
python collector.py -t example.com -m portscan
```

**Output:**
- Host IP address
- Scanned port count
- Open ports with service names
- Port state (open/closed)

**Scanned Ports:** 20-25, 53, 80, 110, 143, 443, 3306, 3389, 5432, 8000-8080

---

### 3. HTTP Header Module (`httpheader`)

Analyze HTTP response headers.

**Command:**
```bash
python collector.py -t example.com -m httpheader
```

**Output:**
- Server type
- Content type
- Security headers (CSP, HSTS, X-Frame-Options)
- Cache control
- Cookies

---

### 4. SSL Certificate Module (`sslcert`)

Retrieve SSL/TLS certificate details.

**Command:**
```bash
python collector.py -t github.com -m sslcert
```

**Output:**
- Subject and issuer information
- Validity period (start/end dates)
- Days remaining until expiration
- TLS version
- Cipher suite
- Subject Alternative Names (SANs)

---

### 5. ASN Module (`asn`)

Query Autonomous System Number information.

**Command:**
```bash
python collector.py -t 8.8.8.8 -m asn
```

**Output:**
- ASN number and organization
- Network address range
- Country and city
- ISP information
- Timezone

**Data Sources:** ipapi.co, bgpview.io (free)

---

### 6. IP Reputation Module (`ipreputation`)

Check IP address for malicious activity.

**Command:**
```bash
# Without API key (limited info)
python collector.py -t 192.168.1.1 -m ipreputation

# With API key (full data)
export ABUSEIPDB_API_KEY=your_api_key
python collector.py -t 192.168.1.1 -m ipreputation
```

**Output:**
- Abuse confidence score (0-100)
- Threat level (Clean/Low/Medium/High)
- Total reports
- Last reported date
- Attack categories

**API Key:** Get free key at https://www.abuseipdb.com/account/api
- Free tier: 300 requests/day

---

### 7. Certificate Transparency Module (`certtransparency`)

Query SSL certificate history and discover subdomains.

**Command:**
```bash
python collector.py -t example.com -m certtransparency
```

**Output:**
- Historical SSL certificates
- Discovered subdomains
- Certificate issuers
- Validity periods
- Common names and SANs

**Data Source:** crt.sh (free, no API key)
**Note:** Query may take 30+ seconds

---

### 8. Threat Intelligence Module (`threatintel`)

Query AlienVault OTX threat intelligence.

**Command:**
```bash
# Without API key (shows info only)
python collector.py -t example.com -m threatintel

# With API key (full threat data)
export OTX_API_KEY=your_otx_key
python collector.py -t 1.2.3.4 -m threatintel
```

**Output:**
- Threat pulses
- Malware samples
- APT tags
- Reputation score
- Related indicators

**API Key:** Register at https://otx.alienvault.com/
**Threat Levels:**
- Clean: No threat intel
- Low: <5 pulses
- Medium: 5-20 pulses
- High: >20 pulses

---

## Optional Modules

These modules require additional dependencies.

### 9. WHOIS Module (`whois`)

Query domain registration information.

**Requires:** `python-whois`

**Command:**
```bash
python collector.py -t example.com -m whois
```

**Output:**
- Domain registrar
- Registration dates
- Name servers
- Registrant information

---

### 10. DNS Module (`dns`)

Query DNS records.

**Requires:** `dnspython`

**Command:**
```bash
python collector.py -t example.com -m dns
```

**Output:**
- A, AAAA records
- MX records
- NS records
- TXT records
- SOA record

---

### 11. Subdomain Enumeration Module (`subdomain`)

Discover subdomains via certificate transparency.

**Requires:** `dnspython`

**Command:**
```bash
python collector.py -t example.com -m subdomain
```

**Output:**
- Discovered subdomains
- DNS validation results
- Active/inactive status

---

### 12. Reverse DNS Module (`reversedns`)

Perform reverse DNS lookup (PTR records).

**Requires:** `dnspython`

**Command:**
```bash
python collector.py -t 8.8.8.8 -m reversedns
```

**Output:**
- PTR records
- Forward validated domains
- Socket and DNS query results

---

### 13. IP Profile Module (`ipprofile`)

Comprehensive IP analysis combining multiple modules.

**Requires:** Other modules

**Command:**
```bash
python collector.py -t 8.8.8.8 -m ipprofile
```

**Output:**
- Basic IP information
- ASN details
- Reverse DNS
- Open ports (optional)
- Risk assessment
- Overall evaluation

**Risk Score (0-100):**
- Low: <30
- Medium: 30-60
- High: 60-80
- Critical: >80

---

## Usage Examples

### Complete IP Analysis
```bash
python collector.py -t 1.2.3.4 -m ipinfo asn reversedns ipreputation -o report.json
```

### Domain Security Scan
```bash
python collector.py -t example.com -m certtransparency sslcert httpheader portscan
```

### Threat Assessment
```bash
python collector.py -t suspicious.com -m threatintel ipreputation certtransparency
```

### Full Reconnaissance
```bash
python collector.py -t example.com -m all -v -o full_report.json
```

---

## Module Dependencies

| Module | Python Libs | External API | Free |
|--------|-------------|--------------|------|
| ipinfo | requests | ip-api.com | ✅ |
| portscan | - | - | ✅ |
| httpheader | requests | - | ✅ |
| sslcert | - | - | ✅ |
| asn | requests | ipapi.co, bgpview.io | ✅ |
| ipreputation | requests | AbuseIPDB | ⚠️ API key |
| certtransparency | requests | crt.sh | ✅ |
| threatintel | requests | AlienVault OTX | ⚠️ API key |
| whois | python-whois | - | ✅ |
| dns | dnspython | - | ✅ |
| subdomain | dnspython | crt.sh | ✅ |
| reversedns | dnspython | - | ✅ |
| ipprofile | multiple | multiple | ✅ |

---

## API Configuration

### AbuseIPDB
```bash
export ABUSEIPDB_API_KEY=your_key_here
```

### AlienVault OTX
```bash
export OTX_API_KEY=your_key_here
```

---

## Rate Limits

- **ip-api.com**: 45 requests/minute
- **crt.sh**: No strict limit (slow responses)
- **AbuseIPDB**: 300 requests/day (free tier)
- **AlienVault OTX**: 2000 requests/day

---

## Notes

1. All modules handle errors gracefully
2. Failed modules don't affect other modules
3. JSON export preserves all data
4. Verbose mode shows complete output
5. Some modules require network connectivity
