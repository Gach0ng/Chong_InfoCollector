# Output Formats

Documentation of output formats for the InfoCollector tool.

## Console Output (Default)

**Command:**
```bash
python collector.py -t 8.8.8.8 -m ipinfo
```

**Output:**
```
==============================================================
  Info Collector v1.0
==============================================================

  Target: 8.8.8.8
  Module: ipinfo

[*] Executing module: ipinfo ...
    [+] Success

==============================================================
  Results

--------------------------------------------------------------
  Module: ipinfo   Target: 8.8.8.8
  Status: [Success]
--------------------------------------------------------------
  ip: 8.8.8.8
  country: United States
  region: Virginia
  city: Ashburn
  isp: Google LLC
  org: Google Public DNS
  as: AS15169 Google LLC

==============================================================
  Completed | 1 module, 1 success, 0 failed
==============================================================
```

## Verbose Mode

**Command:**
```bash
python collector.py -t 8.8.8.8 -m ipinfo -v
```

**Output:**
Shows full JSON output for each module:
```
Module: ipinfo   Target: 8.8.8.8
Status: [Success]
--------------------------------------------------------------
{
  "ip": "8.8.8.8",
  "country": "United States",
  "country_code": "US",
  "region": "Virginia",
  "city": "Ashburn",
  "zip": "20149",
  "latitude": 39.03,
  "longitude": -77.5,
  "timezone": "America/New_York",
  "isp": "Google LLC",
  "org": "Google Public DNS",
  "as": "AS15169 Google LLC"
}
```

## JSON Export

**Command:**
```bash
python collector.py -t 8.8.8.8 -m ipinfo -o report.json
```

**File Content (report.json):**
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
      "region": "Virginia",
      "city": "Ashburn",
      "zip": "20149",
      "latitude": 39.03,
      "longitude": -77.5,
      "timezone": "America/New_York",
      "isp": "Google LLC",
      "org": "Google Public DNS",
      "as": "AS15169 Google LLC"
    },
    "error": null
  }
]
```

## Multiple Modules Output

**Command:**
```bash
python collector.py -t example.com -m ipinfo portscan -o multi.json
```

**File Content:**
```json
[
  {
    "success": true,
    "module": "ipinfo",
    "target": "example.com",
    "data": { ... },
    "error": null
  },
  {
    "success": true,
    "module": "portscan",
    "target": "example.com",
    "data": {
      "host": "example.com",
      "ip": "93.184.216.34",
      "open_ports": [
        {"port": 80, "state": "open", "service": "http"},
        {"port": 443, "state": "open", "service": "https"}
      ]
    },
    "error": null
  }
]
```

## Error Output

When a module fails:

```json
{
  "success": false,
  "module": "asn",
  "target": "invalid.target",
  "data": null,
  "error": "Connection failed: 429 Too Many Requests"
}
```

## Module-Specific Output Examples

### Port Scan Module
```json
{
  "host": "example.com",
  "ip": "93.184.216.34",
  "scanned_ports": 16,
  "open_ports_count": 2,
  "open_ports": [
    {"port": 80, "state": "open", "service": "http"},
    {"port": 443, "state": "open", "service": "https"}
  ]
}
```

### SSL Certificate Module
```json
{
  "host": "github.com",
  "port": 443,
  "subject": {
    "common_name": "github.com"
  },
  "issuer": {
    "common_name": "Sectigo RSA DV",
    "organization": "Sectigo Limited"
  },
  "not_before": "2026-03-06 00:00:00",
  "not_after": "2026-06-03 23:59:59",
  "days_remaining": 53,
  "tls_version": "TLSv1.3",
  "cipher": {
    "name": "TLS_AES_128_GCM_SHA256",
    "bits": 128
  }
}
```

### ASN Module
```json
{
  "ip": "8.8.8.8",
  "asn": "AS15169",
  "organization": "GOOGLE",
  "network": "8.8.8.0/24",
  "country": "US"
}
```

### Threat Intel Module
```json
{
  "target": "8.8.8.8",
  "reputation": "good",
  "pulse_count": 0,
  "threat_score": 0
}
```

## Data Structure

All modules follow this standard format:

```json
{
  "success": boolean,
  "module": string,
  "target": string,
  "data": object | null,
  "error": string | null
}
```

**Fields:**
- `success`: Whether the module executed successfully
- `module`: Module name that generated the data
- `target`: The target that was queried
- `data`: Module-specific data (null if failed)
- `error`: Error message (null if successful)
