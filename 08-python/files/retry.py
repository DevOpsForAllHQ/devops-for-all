import sys
import time

import requests

url = "http://localhost:8080/flaky"
ok = False

for attempt in range(1, 4):
    try:
        response = requests.get(url, timeout=2)
        code = response.status_code
        if code == 200:
            print(f"Attempt {attempt}: OK")
            ok = True
            break
        print(f"Attempt {attempt}: HTTP {code}")
    except requests.exceptions.RequestException as e:
        print(f"Attempt {attempt}: {type(e).__name__}")
    time.sleep(1)

if not ok:
    print("Giving up", file=sys.stderr)
    sys.exit(1)
