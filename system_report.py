import platform
import psutil
from datetime import datetime

# Get system information
os_name = platform.system()
os_version = platform.release()
processor = platform.processor()

memory = psutil.virtual_memory()
mem_total = memory.total / (1024**3)
mem_available = memory.available / (1024**3)
mem_percent = memory.percent

# Get disk information
disk = psutil.disk_usage('/')
disk_total = disk.total / (1024**3)  # Convert bytes to GB
disk_free = disk.free / (1024**3)
disk_percent = disk.used / disk.total * 100  # Percentage used

# Get CPU information
cpu_percent = psutil.cpu_percent(interval=1)
cpu_count = psutil.cpu_count()

# Create the report
report = f"""
=== SYSTEM REPORT ===
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

OPERATING SYSTEM:
  OS: {os_name}
  Version: {os_version}
  Processor: {processor}

MEMORY:
  Total: {mem_total:.2f} GB
  Available: {mem_available:.2f} GB
  Used: {mem_percent}%

DISK:
  Total: {disk_total:.2f} GB
  Free: {disk_free:.2f} GB
  Used: {disk_percent:.2f}%

CPU:
  Cores: {cpu_count}
  Usage: {cpu_percent}%

=== END REPORT ===
"""

print(report)