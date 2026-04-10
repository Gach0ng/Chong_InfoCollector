# InfoCollector

> A modular, extensible information gathering tool.

[![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## Features

- **Modular Architecture** - Plugin-based design, easy to extend
- **13 Collection Modules** - IP info, port scan, SSL cert, threat intel, and more
- **Multiple Output Formats** - Console, verbose JSON, file export
- **Concurrent Execution** - Multi-threaded for performance
- **Graceful Degradation** - Module failures don't crash the tool
- **No API Keys Required** - Most modules work out of the box

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# List available modules
python collector.py -l

# Query IP information
python collector.py -t 8.8.8.8 -m ipinfo

# Multiple modules
python collector.py -t example.com -m ipinfo portscan sslcert

# Export to JSON
python collector.py -t example.com -m all -o report.json
```

## Available Modules

| Module | Description | Data Source |
|--------|-------------|-------------|
| `ipinfo` | IP geolocation, ISP, organization | ip-api.com |
| `portscan` | Common port scanning | TCP connect |
| `httpheader` | HTTP response headers analysis | Direct request |
| `sslcert` | SSL/TLS certificate details | Direct request |
| `asn` | ASN lookup, network range | ipapi.co, bgpview.io |
| `ipreputation` | IP abuse/threat scoring | AbuseIPDB |
| `certtransparency` | Certificate transparency logs | crt.sh |
| `threatintel` | Threat intelligence feeds | AlienVault OTX |
| `whois`* | Domain registration info | python-whois |
| `dns`* | DNS record queries | dnspython |
| `subdomain`* | Subdomain enumeration | crt.sh + DNS |
| `reversedns`* | Reverse DNS lookup | dnspython |
| `ipprofile`* | Comprehensive IP analysis | Multiple sources |

*Requires optional dependencies (see Installation)

## Installation

### Basic (Core Modules)
```bash
pip install requests
```

### Full (All Modules)
```bash
pip install -r requirements.txt
```

### Optional Dependencies
```bash
# For DNS modules
pip install dnspython

# For WHOIS module  
pip install python-whois
```

## Usage

### Command Line Options

```
usage: collector.py [-h] [-t TARGET] [-m MODULE [MODULE ...]] [-l] [-v] [-o FILE]

Options:
  -t, --target TARGET     Target (IP, domain, or URL)
  -m, --modules MODULE    Module(s) to run (use 'all' for all modules)
  -l, --list              List available modules
  -v, --verbose           Show full JSON output
  -o, --output FILE       Save results to JSON file
```

### Examples

```bash
# Single module query
python collector.py -t 8.8.8.8 -m ipinfo

# Multiple modules
python collector.py -t github.com -m ipinfo portscan sslcert

# All modules with verbose output
python collector.py -t example.com -m all -v

# Export comprehensive report
python collector.py -t example.com -m all -v -o report.json

# Batch processing
for ip in 8.8.8.8 1.1.1.1; do
  python collector.py -t $ip -m ipinfo -o result_$ip.json
done
```

## Output Format

All modules return a standardized JSON structure:

```json
{
  "success": true,
  "module": "ipinfo",
  "target": "8.8.8.8",
  "data": {
    "ip": "8.8.8.8",
    "country": "United States",
    "city": "Ashburn",
    "isp": "Google LLC",
    "org": "Google Public DNS"
  },
  "error": null
}
```

## Project Structure

```
info_collector/
├── collector.py          # Main CLI program
├── requirements.txt      # Python dependencies
├── README.md             # This file
├── modules/
│   ├── __init__.py
│   ├── base.py           # BaseModule abstract class
│   ├── ipinfo_module.py
│   ├── portscan_module.py
│   ├── httpheader_module.py
│   ├── sslcert_module.py
│   ├── asn_module.py
│   ├── ipreputation_module.py
│   ├── certtransparency_module.py
│   ├── threatintel_module.py
│   ├── whois_module.py
│   ├── dns_module.py
│   ├── subdomain_module.py
│   ├── reversedns_module.py
│   └── ipprofile_module.py
└── docs/                 # Additional documentation
```

## Adding New Modules

1. Create `modules/mymodule_module.py`:

```python
from typing import Dict, Any
from .base import BaseModule

class MyModule(BaseModule):
    @property
    def name(self) -> str:
        return "mymodule"

    @property
    def description(self) -> str:
        return "My custom module description"

    def collect(self, target: str, **kwargs) -> Dict[str, Any]:
        try:
            # Your collection logic here
            data = {"result": "data"}
            return self._create_result(target, success=True, data=data)
        except Exception as e:
            return self._create_result(target, success=False, error=str(e))
```

2. Register in `collector.py`:

```python
MODULE_REGISTRY = {
    # ... existing modules ...
    'mymodule': 'modules.mymodule_module.MyModule',
}
```

3. Use it:

```bash
python collector.py -t example.com -m mymodule
```

## API Keys (Optional)

Some modules support optional API keys for enhanced functionality:

```bash
# AlienVault OTX (threatintel module)
export OTX_API_KEY="your_key_here"

# AbuseIPDB (ipreputation module)  
export ABUSEIPDB_API_KEY="your_key_here"
```

## Notes

- **Port Scanning**: Scans common ports only (20-80, 443, 3306, etc.)
- **Rate Limits**: Free APIs have rate limits (ip-api.com: 45/min)
- **Network Required**: Most modules require internet connectivity
- **Legal Use**: Only use on targets you have permission to scan

## License

MIT License - See [LICENSE](LICENSE) for details.

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Submit a pull request

---

**Version**: 1.0.0  
**Author**: Chong

## Star History

<a href="https://www.star-history.com/?repos=Gach0ng%2FChong_InfoCollector&type=timeline&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=Gach0ng/Chong_InfoCollector&type=timeline&theme=dark&logscale&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=Gach0ng/Chong_InfoCollector&type=timeline&logscale&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=Gach0ng/Chong_InfoCollector&type=timeline&logscale&legend=top-left" />
 </picture>
</a>
