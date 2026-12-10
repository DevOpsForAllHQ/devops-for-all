from pathlib import Path

log = Path("/var/log/coffee/access.log")
total = 0
errors = 0

with open(log, encoding="utf-8") as f:
    for line in f:
        total += 1
        if '" 500 ' in line:
            errors += 1

print(f"{total} lines, {errors} server errors")
