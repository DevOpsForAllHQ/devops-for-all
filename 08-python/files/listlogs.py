import subprocess
import sys

cmd = ["ls", "/var/log/tea"]
try:
    subprocess.run(cmd, capture_output=True, text=True,
                   check=True)
except subprocess.CalledProcessError as e:
    print(f"Command failed with code {e.returncode}",
          file=sys.stderr)
    print(e.stderr.strip(), file=sys.stderr)
    sys.exit(1)

print("The script kept going")
