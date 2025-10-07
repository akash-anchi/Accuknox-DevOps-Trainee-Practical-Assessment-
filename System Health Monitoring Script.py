import psutil

CPU_THRESHOLD = 80
MEM_THRESHOLD = 80
DISK_THRESHOLD = 80

cpu_usage = psutil.cpu_percent(interval=1)
print("CPU Usage is", cpu_usage, "percent")
if cpu_usage > CPU_THRESHOLD:
    print("Alert: CPU usage is high!")

memory_usage = psutil.virtual_memory().percent
print("Memory Usage is", memory_usage, "percent")
if memory_usage > MEM_THRESHOLD:
    print("Alert: Memory usage is high!")

disk_usage = psutil.disk_usage('/').percent
print("Disk Usage is", disk_usage, "percent")
if disk_usage > DISK_THRESHOLD:
    print("Alert: Disk usage is high!")

processes = []
for p in psutil.process_iter(['name','cpu_percent']):
    processes.append((p.info['name'], p.info['cpu_percent']))

top_processes = sorted(processes, key=lambda x: x[1], reverse=True)[:5]

print("\nTop 5 processes consuming CPU:")
for name, cpu in top_processes:
    print(name, "-", cpu, "percent")
