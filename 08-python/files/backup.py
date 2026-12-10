import shutil
from pathlib import Path

site = Path.home() / "site"
backups = Path.home() / "backups"
backups.mkdir(exist_ok=True)

shutil.copy2(site / "menu.txt", backups / "menu.txt.bak")

base = str(backups / "site")
archive = shutil.make_archive(base, "gztar", site)
print(f"Created {archive}")

usage = shutil.disk_usage("/")
percent = usage.used / usage.total * 100
print(f"Disk used: {percent:.0f}%")
