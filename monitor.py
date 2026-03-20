import psutil
import time

while True:
    # CPU usage
    cpu = psutil.cpu_percent(interval=1)
    
    # Memory usage
    ram = psutil.virtual_memory().percent
    
    # Disk usage
    disk = psutil.disk_usage('/').percent
    
    # Clear previous output
    print("\033[H\033[J", end="")  # works in PowerShell
    
    # Print updated stats
    print(f"CPU Usage: {cpu}%")
    print(f"RAM Usage: {ram}%")
    print(f"Disk Usage: {disk}%")
    
    # Wait 1 second before next update
    time.sleep(1)