def disk_status(percent, limit=80):
    """Return OK or FULL for a disk usage percent."""
    if percent >= limit:
        return "FULL"
    return "OK"


def split_address(address: str) -> tuple:
    """Split 'host:port' into a name and a number."""
    host, port = address.split(":")
    return host, int(port)


if __name__ == "__main__":
    print(disk_status(91))
    print(split_address("web-1:8080"))
