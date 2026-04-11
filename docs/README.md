# Documentation

Extended documentation for InfoCollector.

## Available Documents

| Document | Description |
|----------|-------------|
| [MODULES.md](MODULES.md) | Complete module documentation with examples |
| [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) | Practical usage scenarios |
| [OUTPUT_FORMATS.md](OUTPUT_FORMATS.md) | Output format specifications |

## Quick Start

For installation and basic usage, see the main [README.md](../README.md).

## Module Overview

The tool includes 13 information gathering modules:

**Core Modules** (no extra dependencies):
- `ipinfo` - IP geolocation
- `portscan` - Port scanning
- `httpheader` - HTTP header analysis
- `sslcert` - SSL certificate details
- `asn` - ASN lookup
- `ipreputation` - IP reputation check
- `certtransparency` - Certificate transparency logs
- `threatintel` - Threat intelligence

**Optional Modules** (require additional packages):
- `whois` - Domain registration info
- `dns` - DNS record queries
- `subdomain` - Subdomain enumeration
- `reversedns` - Reverse DNS lookup
- `ipprofile` - Comprehensive IP analysis

## Common Commands

```bash
# List modules
python collector.py -l

# Single module
python collector.py -t 8.8.8.8 -m ipinfo

# Multiple modules
python collector.py -t example.com -m ipinfo portscan sslcert

# All modules with JSON export
python collector.py -t example.com -m all -o report.json
```

For detailed documentation, see [MODULES.md](MODULES.md).
