#!/usr/bin/env python3
"""Check how full a disk is."""
import argparse
import shutil
import sys

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("path", help="folder to check")
parser.add_argument("--limit", type=int, default=80,
                    help="warn at this percent")
parser.add_argument("--unit", choices=["gb", "mb"],
                    default="gb", help="size unit")
parser.add_argument("--quiet", action="store_true",
                    help="print problems only")
args = parser.parse_args()

usage = shutil.disk_usage(args.path)
percent = usage.used / usage.total * 100
if args.unit == "gb":
    free = usage.free / 1024**3
else:
    free = usage.free / 1024**2

if percent >= args.limit:
    print(f"FULL {args.path}: {percent:.0f}% used",
          file=sys.stderr)
    sys.exit(1)
if not args.quiet:
    print(f"OK {args.path}: {percent:.0f}% used,"
          f" {free:.1f} {args.unit} free")
