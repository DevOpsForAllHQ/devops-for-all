import sys

import requests

url = sys.argv[1]
try:
    response = requests.get(url, timeout=2)
    response.raise_for_status()
except requests.exceptions.Timeout:
    print(f"TIMEOUT {url}", file=sys.stderr)
    sys.exit(1)
except requests.exceptions.ConnectionError:
    print(f"DOWN {url}", file=sys.stderr)
    sys.exit(1)
except requests.exceptions.RequestException as e:
    print(f"FAILED {url}: {type(e).__name__}",
          file=sys.stderr)
    sys.exit(1)

print(f"OK {url}: {response.json()['status']}")
