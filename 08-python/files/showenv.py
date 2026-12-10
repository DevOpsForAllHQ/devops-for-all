import os

region = os.environ.get("REGION", "eu")
token = os.environ.get("API_TOKEN")

print(f"Region: {region}")
if token is None:
    print("API_TOKEN is not set")
else:
    print(f"Token ends with ...{token[-4:]}")
