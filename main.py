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
    return metrics

def main():
    metrics = collect_metrics()
    print("Infrastructure Monitor online.")
    print(platform.system())
    print(platform.node())
    for metric, value in metrics.items():
        print(f"{metric}: {value}")

    print(json.dumps(metrics, indent=4))

if __name__ == "__main__":
    main()