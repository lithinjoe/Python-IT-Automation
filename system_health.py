import platform
import shutil

# Display system information
print("System Health Report")
print("Operating system:", platform.system())
print("Kernel version:", platform.release())
print("Architecture:", platform.machine())

# Check disk usage
total, used, free = shutil.disk_usage("/")

print("\nDisk Usage")
print(f"Total: {total / 1024**3:.2f} GiB")
print(f"Used: {used / 1024**3:.2f} GiB")
print(f"Available: {free / 1024**3:.2f} GiB")

# Check memory usage
with open("/proc/meminfo", "r") as file:
    memory = {}

    for line in file:
        key, value = line.split(":", 1)
        memory[key] = int(value.split()[0])

total_memory = memory["MemTotal"]
available_memory = memory["MemAvailable"]

print("\nMemory Usage")
print(f"Total: {total_memory / 1024**2:.2f} GiB")
print(f"Available: {available_memory / 1024**2:.2f} GiB")

# Check available disk space
disk_usage = used / total * 100

print(f"\nDisk usage: {disk_usage:.1f}%")

if disk_usage >= 90:
    print("Warning: Low disk space")
else:
    print("Disk space: OK")
