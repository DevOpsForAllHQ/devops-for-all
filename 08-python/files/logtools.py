"""Helpers for reading the web access log."""
import re
from datetime import datetime

LINE = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] '
    r'"(?P<method>\S+) (?P<path>\S+) [^"]*" '
    r'(?P<status>\d{3}) (?P<size>\S+)'
)


def parse_line(line):
    """Turn one log line into a dict, or None."""
    match = LINE.match(line)
    if match is None:
        return None
    entry = match.groupdict()
    entry["status"] = int(entry["status"])
    entry["time"] = datetime.strptime(
        entry["time"], "%d/%b/%Y:%H:%M:%S %z")
    if entry["size"] == "-":
        entry["size"] = 0
    else:
        entry["size"] = int(entry["size"])
    return entry
