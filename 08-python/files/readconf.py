import sys


def read_limit(path):
    try:
        with open(path, encoding="utf-8") as f:
            return int(f.read().strip())
    except FileNotFoundError:
        print(f"{path} missing, using 80", file=sys.stderr)
        return 80
    except ValueError as e:
        print(f"Bad number in {path}: {e}", file=sys.stderr)
        sys.exit(1)


limit = read_limit("limit.txt")
print(f"Disk limit is {limit}%")
