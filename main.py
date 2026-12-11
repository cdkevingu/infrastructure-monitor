import platform
import psutil
import json

metrics = {
    "CPU Usage": psutil.cpu_percent(interval=1),
    "Memory Usage": psutil.virtual_memory().percent,
    "Disk Usage": psutil.disk_usage('C:/').percent
}
print("Infrastructure Monitor online.")
print(platform.system())
print(platform.node())
for metric, value in metrics.items():
    print(f"{metric}: {value}")

print(json.dumps(metrics, indent=4))