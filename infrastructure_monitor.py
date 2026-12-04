import os
import platform
import shutil
from datetime import datetime
from pathlib import Path

def read_memory():
    try:
        values = {}
        with open("/proc/meminfo") as file:
            for line in file:
                key, value = line.split(":", 1)
                values[key] = int(value.strip().split()[0])

        total = values["MemTotal"]
        available = values.get("MemAvailable", 0)
        used = total - available

        return (
            f"Total: {total / 1024:.2f} MB\n"
            f"Used: {used / 1024:.2f} MB\n"
            f"Available: {available / 1024:.2f} MB"
        )
    except Exception as error:
        return f"Memory information unavailable: {error}"

def read_uptime():
    try:
        with open("/proc/uptime") as file:
            seconds = float(file.read().split()[0])
        hours = seconds / 3600
        return f"{hours:.2f} hours"
    except Exception:
        return "Unavailable"

def monitor():
    disk = shutil.disk_usage(Path.home())

    report = f"""
========================================
IT INFRASTRUCTURE MONITORING REPORT
========================================
Generated: {datetime.now()}

SYSTEM INFORMATION
Operating System: {platform.system()}
Platform: {platform.platform()}
Architecture: {platform.machine()}
Python Version: {platform.python_version()}

MEMORY MONITORING
{read_memory()}

STORAGE MONITORING
Total: {disk.total / (1024**3):.2f} GB
Used: {disk.used / (1024**3):.2f} GB
Free: {disk.free / (1024**3):.2f} GB
Usage: {(disk.used / disk.total) * 100:.2f}%

SYSTEM UPTIME
{read_uptime()}

========================================
MONITORING COMPLETE
========================================
"""

    output = Path("reports/infrastructure_report.txt")
    output.write_text(report)

    print(report)
    print(f"Report saved to: {output}")

if __name__ == "__main__":
    monitor()
