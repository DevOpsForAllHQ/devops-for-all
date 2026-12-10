servers = [
    {"name": "web-1", "region": "eu", "cpu": 35},
    {"name": "web-2", "region": "us", "cpu": 91},
    {"name": "db-1", "region": "eu", "cpu": 62},
]

for server in servers:
    print(server["name"], server["cpu"])

names = [s["name"] for s in servers]
busy = [s["name"] for s in servers if s["cpu"] > 80]
cpu_by_name = {s["name"]: s["cpu"] for s in servers}

print(names)
print(busy)
print(cpu_by_name)
