import platform
import psutil
import time
from datetime import datetime

def get_size(bytes, suffix="B"):
    factor = 1024
    for unit in ["", "K", "M", "G", "T"]:
        if bytes < factor:
            return f"{bytes:.2f}{unit}{suffix}"
        bytes /= factor

def get_sys_info():
    print("====================== System Information ======================")

    print(f"System: {platform.system()}")
    print(f"NodeName: {platform.node()}")
    print(f"Release: {platform.release()}")
    print(f"Version: {platform.version()}")
    print(f"Machine: {platform.machine()}")
    print(f"Processor: {platform.processor()}")

def get_uptime():
    uptime_seconds = time.time() - psutil.boot_time()
    uptime_hours = uptime_seconds / 3600

    print("====================== Uptime Information ======================")
    print(f"Uptime: {uptime_hours:.2f} hours")

def get_cpu_info():
    print("======================= CPU Information ========================")
    print(f"Physical cores: {psutil.cpu_count(logical=False)}")
    print(f"Total cores: {psutil.cpu_count(logical=True)}")
    cpufreq = psutil.cpu_freq()
    print(f"Max Frequency: {cpufreq.max:.2f} MHz")
    print(f"Min Frequency: {cpufreq.min:.2f} MHz")
    print(f"Current Frequency: {cpufreq.current:.2f} MHz")

    print("CPU Usage per Core:")
    for i, percentage in enumerate(psutil.cpu_percent(percpu=True, interval=1)):
        print(f"Core {i}: {percentage}%")
    print(f"Total CPU Usage: {psutil.cpu_percent()}%")

def get_mem_info():
    print("====================== Memory Information ======================")
    svmem = psutil.virtual_memory()
    print(f"Total: {get_size(svmem.total)}")
    print(f"Available: {get_size(svmem.available)}")
    print(f"Used: {get_size(svmem.used)}")
    print(f"Percentage: {svmem.percent}")

def get_disk_info():
    print("======================= Disk Information =======================")
    partitions = psutil.disk_partitions()
    for partition in partitions:
        print(f"Device: {partition.device}")
        print(f"    Mountpoint: {partition.mountpoint}")
        print(f"    File system type: {partition.fstype}")

        try:
            usage = psutil.disk_usage(partition.mountpoint)
            print(f"    Total Size: {get_size(usage.total)}")
            print(f"    Used: {get_size(usage.used)}")
            print(f"    Free: {get_size(usage.free)}")
            print(f"    Usage: {usage.percent}%")
            print("\n")
        except PermissionError:
            continue
        
def get_net_io():
    net = psutil.net_io_counters()
    print("==================== Network I/O Information ====================")
    print(f"Network I/O Sent: {get_size(net.bytes_sent)}")
    print(f"Network I/O Receive: {get_size(net.bytes_recv)}")

def main():
    get_sys_info()
    print("\n")
    get_uptime()
    print("\n")
    get_cpu_info()
    print("\n")
    get_mem_info()
    print("\n")
    get_disk_info()
    print("\n")
    get_net_io()

if __name__ == "__main__":
    now = datetime.now()
    date_time = now.strftime("%A, %B %d %Y %H:%M:%S")
    print(f"\n===== System Report on {date_time} =====")
    main()