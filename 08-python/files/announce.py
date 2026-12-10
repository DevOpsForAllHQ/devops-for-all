import os
import sys

import requests

token = os.environ.get("API_TOKEN")
if token is None:
    print("Set API_TOKEN first", file=sys.stderr)
    sys.exit(1)

url = "http://localhost:8080/deploys"
headers = {"Authorization": f"Bearer {token}"}
payload = {"service": "shop", "version": "1.4.3"}
response = requests.post(url, json=payload, headers=headers,
                         timeout=5)
print(response.status_code, response.json())
if not response.ok:
    sys.exit(1)
