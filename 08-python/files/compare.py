#!/usr/bin/env python3
disk = 91
if disk >= 90:
    print("CRITICAL")

for server in ["web-1", "web-2"]:
    print(f"Checking {server}")
