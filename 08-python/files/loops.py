servers = ["web-1", "web-2", "db-1", "db-2"]

for number, server in enumerate(servers, start=1):
    if server == "web-2":
        continue
    if server == "db-2":
        break
    print(f"{number}. {server}")

tries = 0
while tries < 3:
    tries += 1
    print(f"Attempt {tries}")
