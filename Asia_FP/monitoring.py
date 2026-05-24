import psutil

def get_system_status():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()

    status = {
        "cpu_usage": f"{cpu}%",
        "ram_total": f"{round(ram.total / (1024**3), 2)} GB",
        "ram_used": f"{round(ram.used / (1024**3), 2)} GB",
        "ram_percent": f"{ram.percent}%"
    }

    print("\n📊 System Status:")
    print(f"  CPU Usage    : {status['cpu_usage']}")
    print(f"  RAM Total    : {status['ram_total']}")
    print(f"  RAM Used     : {status['ram_used']}")
    print(f"  RAM Usage    : {status['ram_percent']}")

    return status
