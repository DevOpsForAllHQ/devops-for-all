#!/usr/bin/env python3
"""Summarise the web access log."""
import argparse
from collections import Counter

from logtools import parse_line

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("logfile")
parser.add_argument("--top", type=int, default=3)
args = parser.parse_args()

statuses = Counter()
ips = Counter()
errors_by_hour = Counter()
sent = 0

with open(args.logfile, encoding="utf-8") as f:
    for line in f:
        entry = parse_line(line)
        if entry is None:
            continue
        statuses[entry["status"]] += 1
        ips[entry["ip"]] += 1
        sent += entry["size"]
        if entry["status"] >= 400:
            hour = entry["time"].strftime("%H:00")
            errors_by_hour[hour] += 1

print("Requests per status")
for status, count in sorted(statuses.items()):
    print(f"  {status}  {count}")

print(f"Top {args.top} IPs")
for ip, count in ips.most_common(args.top):
    print(f"  {ip:<15} {count}")

print("Errors per hour")
for hour, count in sorted(errors_by_hour.items()):
    print(f"  {hour}  {count}")

print(f"Bytes sent: {sent}")
