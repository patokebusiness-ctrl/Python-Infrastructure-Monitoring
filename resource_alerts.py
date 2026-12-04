import shutil
from pathlib import Path

def classify_usage(usage):
    if usage is None:
        return "REVIEW"
    if usage >= 95:
        return "CRITICAL"
    if usage >= 85:
        return "WARNING"
    return "NORMAL"

def get_memory_usage():
    try:
        data = {}
        with open("/proc/meminfo") as file:
            for line in file:
                key, value = line.split(":", 1)
                data[key] = int(value.strip().split()[0])

        total = data["MemTotal"]
        available = data["MemAvailable"]
        return ((total - available) / total) * 100
    except Exception:
        return None

def main():
    disk = shutil.disk_usage(Path.home())
    disk_usage = (disk.used / disk.total) * 100
    memory_usage = get_memory_usage()

    print("=== RESOURCE HEALTH CHECK ===")
    print(f"MEMORY: {classify_usage(memory_usage)} - "
          f"{memory_usage:.2f}%" if memory_usage is not None
          else "MEMORY: REVIEW - unavailable")
    print(f"STORAGE: {classify_usage(disk_usage)} - {disk_usage:.2f}%")
    print("=== CHECK COMPLETE ===")

if __name__ == "__main__":
    main()
