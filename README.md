# System Report Generator

A Python script that collects system information and generates a formatted report.

## Features
- Gathers operating system information
- Collects memory statistics (total, available, usage percentage)
- Reports disk space information
- Shows CPU core count and usage
- Generates timestamped report
- Clean, readable output format

## How to Use
1. Install required library: `pip install psutil`
2. Run the script: `python system_report.py`
3. View the generated report in the console

## Requirements
- Python 3.6+
- psutil library (`pip install psutil`)

## Example Output
```
=== SYSTEM REPORT ===
Generated: 2026-01-08 15:30:45

OPERATING SYSTEM:
  OS: Windows
  Version: 11
  Processor: Intel Core i7

MEMORY:
  Total: 15.78 GB
  Available: 10.44 GB
  Used: 66.19%

DISK:
  Total: 476.82 GB
  Free: 400.77 GB
  Used: 15.95%

CPU:
  Cores: 8
  Usage: 45.2%

=== END REPORT ===
```

## Author
Richard

## License
Open source
