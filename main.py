import platform
import psutil
import json
import argparse
from datetime import datetime, timezone

parser = argparse.ArgumentParser(description="Infrastructure Monitor")
parser.add_argument("--disk-path", help="Path to the disk to monitor")

def collect_metrics(disk_path=None):
    if disk_path is None:
        disk_path = 'C:/' if platform.system() == 'Windows' else '/'

    metrics = {
        "CPU Usage": psutil.cpu_percent(interval=1),
        "Memory Usage": psutil.virtual_memory().percent,
        "Disk Usage": psutil.disk_usage(disk_path).percent
    }

    collected_at = datetime.now(timezone.utc)
    metrics["collected_at"] = collected_at.isoformat(timespec='seconds')
    metrics["uptime_hours"] = int(collected_at.timestamp() - psutil.boot_time()) // 3600
    metrics["host_name"] = platform.node()
    metrics["os"] = platform.system()
    return metrics

def main():
    args = parser.parse_args()
    try:
        metrics = collect_metrics(disk_path=args.disk_path)
    except FileNotFoundError:
        raise SystemExit(f"Disk path not found {args.disk_path}")
    except OSError as exc:
        if getattr(exc, "winerror", None) == 123:
            raise SystemExit(f"Invalid disk path {args.disk_path}")
        raise
    print("Infrastructure Monitor online.")
    print(f"OS: {metrics['os']}")
    print(f"Host Name: {metrics['host_name']}")
    print(f"Uptime: {metrics['uptime_hours']} hours")
    print(f"Collected At: {metrics['collected_at']}")
    print(json.dumps(metrics, indent=4))

if __name__ == "__main__":
    main()