# Usage Examples

Complete usage examples and common scenarios.

## Quick Reference

```bash
# List all modules
python collector.py -l

# Single module query
python collector.py -t 8.8.8.8 -m ipinfo

# Multiple modules
python collector.py -t example.com -m ipinfo portscan asn

# Run all modules
python collector.py -t example.com -m all

# Verbose output
python collector.py -t 8.8.8.8 -m ipinfo -v

# Save to JSON
python collector.py -t example.com -m all -o report.json

# Full analysis with export
python collector.py -t example.com -m all -v -o full_report.json
```

## Scenario 1: IP Information Lookup

**Command:**
```bash
python collector.py -t 8.8.8.8 -m ipinfo
```

**Output:**
```
Target: 8.8.8.8
Module: ipinfo

ip: 8.8.8.8
country: United States
country_code: US
region: California
city: Mountain View
isp: Google LLC
org: Google Public DNS
as: AS15169 Google LLC
```

## Scenario 2: Domain Analysis

**Command:**
```bash
python collector.py -t example.com -m ipinfo portscan asn sslcert
```

**Returns:**
- IP address and geolocation
- Open ports list
- ASN information
- SSL certificate details

## Scenario 3: JSON Export

**Command:**
```bash
python collector.py -t 8.8.8.8 -m ipinfo asn -v -o analysis.json
```

**JSON Structure:**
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

## Scenario 4: Port and HTTP Header Analysis

**Command:**
```bash
python collector.py -t example.com -m portscan httpheader
```

**Includes:**
- Open ports (80, 443, etc.)
- HTTP response headers
- Server type
- Security headers

## Scenario 5: SSL Certificate Check

**Command:**
```bash
python collector.py -t github.com -m sslcert -v
```

**Includes:**
- Certificate subject and issuer
- Validity period and days remaining
- TLS version
- Cipher suite
- Subject Alternative Names (SAN)

## Scenario 6: Batch Processing

**Script Example:**
```bash
for ip in 8.8.8.8 1.1.1.1 114.114.114.114; do
  python collector.py -t $ip -m ipinfo -o result_$ip.json
done
```

**Output:**
- Separate JSON file per target
- Easy for batch processing and comparison

## Best Practices

1. **Quick lookup**: Use default mode
2. **Data analysis**: Use verbose mode (-v) or JSON export (-o)
3. **Batch processing**: Export to JSON, process with scripts
4. **Automation**: Programmatic calls, parse JSON output
5. **Report generation**: Export JSON, convert to HTML/PDF

## Command Parameters

| Parameter | Description |
|-----------|-------------|
| `-t, --target TARGET` | Target (IP/domain/URL) |
| `-m, --modules MODULE` | Module name(s) to run |
| `-l, --list` | List all modules |
| `-v, --verbose` | Show full JSON output |
| `-o, --output FILE` | Save to JSON file |
