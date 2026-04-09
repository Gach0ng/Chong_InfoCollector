# Additional Documentation

This directory contains extended documentation for the InfoCollector project.

## Files

| Document | Description |
|----------|-------------|
| [USAGE_EXAMPLES.md](USAGE_EXAMPLES.md) | Practical usage scenarios and examples |
| [OUTPUT_FORMATS.md](OUTPUT_FORMATS.md) | Detailed output format specifications |
| [NEW_FEATURES.md](NEW_FEATURES.md) | Description of new modules added |
| [SECURITY_EXPERT_ANALYSIS.md](SECURITY_EXPERT_ANALYSIS.md) | Expert analysis of potential features |
| [IMPLEMENTATION_ROADMAP.md](IMPLEMENTATION_ROADMAP.md) | Future development roadmap |

## Quick Reference

For basic usage, see the main [README.md](../README.md).

### Common Commands

```bash
# IP lookup
python collector.py -t 8.8.8.8 -m ipinfo

# Domain analysis  
python collector.py -t example.com -m ipinfo portscan sslcert

# Full scan with export
python collector.py -t target.com -m all -v -o report.json
```
