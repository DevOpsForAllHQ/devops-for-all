import subprocess

name = "hello.py; echo INJECTED"

print("--- shell=True, one string ---")
subprocess.run(f"ls {name}", shell=True)

print("--- a list, no shell ---")
subprocess.run(["ls", name])
