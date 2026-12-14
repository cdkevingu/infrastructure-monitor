import platform
import psutil
import json
from datetime import datetime, timezone

def collect_metrics():
    metrics = {
        "CPU Usage": psutil.cpu_percent(interval=1),
        "Memory Usage": psutil.virtual_memory().percent,
        "Disk Usage": psutil.disk_usage('C:/').percent
    }
    collected_at = datetime.now(timezone.utc)
    metrics["collected_at"] = collected_at.isoformat(timespec='seconds')
    metrics["uptime_hours"] = int(collected_at.timestamp() - psutil.boot_time()) // 3600
    metrics["host_name"] = platform.node()
    metrics["os"] = platform.system()
    return metrics

def main():
    metrics = collect_metrics()
    print("Infrastructure Monitor online.")
    print(f"OS: {metrics['os']}")
    print(f"Host Name: {metrics['host_name']}")
    print(f"Uptime: {metrics['uptime_hours']} hours")

    print(json.dumps(metrics, indent=4))

if __name__ == "__main__":
    main()