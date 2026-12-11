
import time
import sys
import pyfiglet

def clear_line():
    sys.stdout.write("\r")
    sys.stdout.flush()

# Display startup banner
print(pyfiglet.figlet_format("CYBERBOOT", font="slant"))

print("Initializing system...")
time.sleep(1)

# Loading animation
total_steps = 10

for i in range(total_steps + 1):
    progress = "=" * i
    remaining = "-" * (total_steps - i)

    percentage = i * 10

    sys.stdout.write(
        f"\rLoading: [{progress}{remaining}] {percentage}%"
    )
    sys.stdout.flush()

    time.sleep(0.5)

print("\n")

time.sleep(1)

# Completion message
print(pyfiglet.figlet_format("Complete", font="small"))
print("[+] SYSTEM INITIALIZED SUCCESSFULLY")
