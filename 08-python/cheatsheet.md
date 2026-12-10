# Python for DevOps: Zero to Real Automation: cheat sheet

## Chapter 1: Setup and First Run

Show which Python 3 is installed (Python 3.12 on Ubuntu 24.04).

```sh
python3 --version
```

On Ubuntu 24.04 there is no `python` command, only `python3`: the shell tells you so.

```sh
python --version
```

Make a folder for your scripts and move into it.

```sh
mkdir tools && cd tools
```

Start the interactive prompt with `python3`, try an expression and `print`, then leave with `exit()`.

```python
>>> 2 + 3
>>> print("Hello, devbox")
>>> exit()
```

Run a script by handing it to the interpreter (later the same command shows a real IndentationError).

```sh
python3 hello.py
```

Make the script executable; the shebang line `#!/usr/bin/env python3` says which program runs it.

```sh
chmod +x hello.py
```

Run the executable script directly, like any other command.

```sh
./hello.py
```

If `python3 --version` says command not found, or pip / venv are missing: install them (on Ubuntu).

```sh
sudo apt install python3 python3-pip python3-venv
```

## Chapter 2: Values and Variables

Strings, numbers, booleans and None; `type()` tells you what a value is.

```python
>>> name = "web-1"
>>> port = 8080
>>> load = 0.75
>>> online = True
>>> owner = None
>>> type(name)
>>> type(port)
>>> type(load)
>>> type(online)
```

f-strings put values into text; `:.1f` rounds to one decimal, and any expression works inside the braces.

```python
>>> name = "web-1"
>>> port = 8080
>>> f"{name} listens on port {port}"
>>> load = 0.756
>>> f"load is {load:.1f}"
>>> print(f"{name}: {port + 1}")
```

Clean up a log line with string methods: strip, lower, startswith, in, replace, split and slicing.

```python
>>> line = "  ERROR: Disk Full on web-1 \n"
>>> text = line.strip().lower()
>>> text
>>> text.startswith("error")
>>> "disk" in text
>>> text.replace("web-1", "web-2")
>>> text.split()
>>> text[0:5]
```

Text and numbers do not mix: convert with `int()`, `str()` and `float()` (and see the ValueError for bad input).

```python
>>> "3" + 4
>>> int("3") + 4
>>> "3" + str(4)
>>> float("0.5")
>>> int("abc")
```

Run a script that asks for input with `input()` and converts the answer.

```sh
python3 ask.py
```

## Chapter 3: Decisions and Loops

Run the if / elif / else example.

```sh
python3 decide.py
```

Comparisons give True or False; combine them with `and`, `or` and `not`.

```python
>>> disk = 72
>>> online = True
>>> disk == 72
>>> disk != 72
>>> disk < 80 and online
>>> disk > 90 or not online
```

Empty things ("", 0, [], None) count as false, everything else as true.

```python
>>> errors = []
>>> if not errors:
...     print("No errors")
...
>>> bool(""), bool("web-1")
>>> bool(0), bool([]), bool(None)
```

Run the `for` loops over a list and over `range(3)`.

```sh
python3 loops.py
```

The same small task in Bash...

```sh
bash compare.sh
```

...and in Python, side by side.

```sh
python3 compare.py
```

## Chapter 4: Lists, Dicts, Tuples and Sets

A list: index from 0, negative index from the end, `append`, `len` and slices.

```python
>>> servers = ["web-2", "db-1", "web-1"]
>>> servers[0]
>>> servers[-1]
>>> servers.append("cache-1")
>>> len(servers)
>>> servers[0:2]
```

Sort a list in place and test membership with `in`.

```python
>>> servers = ["web-2", "db-1", "web-1", "cache-1"]
>>> servers.sort()
>>> servers
>>> "db-1" in servers
>>> "db-9" in servers
```

A dict maps keys to values; a missing key raises KeyError, `.get()` gives None or a default instead.

```python
>>> server = {"name": "web-1", "port": 8080}
>>> server["name"]
>>> server["region"] = "eu"
>>> server
>>> server["owner"]
>>> server.get("owner")
>>> server.get("owner", "nobody")
```

Loop over a dict's keys and values with `.items()`.

```python
>>> server = {"name": "web-1", "port": 8080}
>>> for key, value in server.items():
...     print(key, "=", value)
...
>>> "port" in server
>>> len(server)
```

Tuples unpack into variables and cannot be changed; a set removes duplicates.

```python
>>> address = ("web-1", 8080)
>>> name, port = address
>>> port
>>> address[0] = "web-2"
>>> ips = ["192.0.2.10", "192.0.2.44", "192.0.2.10"]
>>> len(set(ips))
>>> sorted(set(ips))
```

Run the inventory script: a list of dicts, the shape of real data.

```sh
python3 inventory.py
```

## Chapter 5: Functions and Modules

Run the script with your first function: `def`, a docstring, a default argument and `return`.

```sh
python3 checks.py
```

A variable made inside a function does not exist outside it.

```python
>>> def check():
...     result = "OK"
...     return result
...
>>> check()
>>> result
```

Import standard modules; importing your own file without a guard runs its code too.

```python
>>> import os
>>> os.getcwd()
>>> from datetime import datetime
>>> datetime.now().year
>>> import checks
```

With `if __name__ == "__main__":`, the import is quiet and you can use the functions and their docstrings.

```python
>>> import checks
>>> checks.disk_status(85)
>>> host, port = checks.split_address("web-1:8080")
>>> port
>>> checks.__name__
>>> help(checks.disk_status)
```

## Chapter 6: Files and Paths

Build a path with `pathlib` and the `/` operator, and check that it exists.

```python
>>> from pathlib import Path
>>> log = Path("/var/log/coffee") / "access.log"
>>> log
>>> log.exists()
>>> log.is_file()
```

Parts of a path: name, suffix, stem and parent.

```python
>>> from pathlib import Path
>>> log = Path("/var/log/coffee") / "access.log"
>>> log.name
>>> log.suffix
>>> log.stem
>>> log.parent
```

Make folders, write and read a text file with utf-8, and list files with `glob`.

```python
>>> from pathlib import Path
>>> folder = Path("reports") / "daily"
>>> folder.mkdir(parents=True, exist_ok=True)
>>> note = folder / "note.txt"
>>> note.write_text("disk ok\n", encoding="utf-8")
>>> note.read_text(encoding="utf-8")
>>> logs = Path("/var/log/coffee")
>>> for path in sorted(logs.glob("*.log")):
...     print(path.name)
...
```

Count lines in a log file, reading it line by line with `with open`.

```sh
python3 countlog.py
```

Open modes: `"w"` replaces the file, `"a"` adds to the end.

```python
>>> with open("deploy.log", "w", encoding="utf-8") as f:
...     f.write("deploy started\n")
...
>>> with open("deploy.log", "a", encoding="utf-8") as f:
...     f.write("deploy finished\n")
...
```

Check the result: both lines are there.

```sh
cat deploy.log
```

Copy and archive files with `shutil`, and check free disk space.

```sh
python3 backup.py
```

See the backup the script made.

```sh
ls ~/backups
```

## Chapter 7: Errors and Exceptions

Run the script that reads a missing file and read the traceback from the bottom up; the second version catches the errors with try / except.

```sh
python3 readconf.py
```

Error messages go to standard error, so `2>/dev/null` hides them.

```sh
python3 readconf.py 2>/dev/null
```

Put a bad value in the config file to trigger the ValueError branch.

```sh
echo high > limit.txt
```

Show the exit code of the last command (0 means success).

```sh
echo $?
```

Put a valid value back.

```sh
echo 90 > limit.txt
```

Run the example with `raise`, `else` and `finally`.

```sh
python3 percent.py
```

Three common errors to recognise: PermissionError, ValueError and KeyError.

```python
>>> open("/etc/shadow")
>>> int("ten")
>>> {"name": "web-1"}["port"]
```

## Chapter 8: Command-Line Tools

Pass arguments to a script; `sys.argv` holds them as strings.

```sh
python3 args.py web-1 8080
```

Run the first disk checker with a path and a limit.

```sh
python3 diskcheck.py / 80
```

Without arguments, the `sys.argv` version crashes with an IndexError.

```sh
python3 diskcheck.py
```

Make the argparse version executable.

```sh
chmod +x diskcheck.py
```

argparse writes the help text for you.

```sh
./diskcheck.py --help
```

A limit the disk is under: prints OK and exits 0.

```sh
./diskcheck.py / --limit 99
```

A limit the disk is over: prints FULL and exits 1.

```sh
./diskcheck.py / --limit 1
```

Check the exit code.

```sh
echo $?
```

argparse explains the missing argument and exits with code 2.

```sh
./diskcheck.py
```

A wrong type for `--limit` is rejected too.

```sh
./diskcheck.py / --limit high
```

`--quiet` prints nothing; the exit code alone drives `&&`.

```sh
./diskcheck.py / --limit 99 --quiet && echo "Disk is fine"
```

Read environment variables with `os.environ.get()` (none set yet).

```sh
python3 showenv.py
```

Set a variable for this shell (a fake demo token, never a real secret in code).

```sh
export API_TOKEN=demo-token-12345
```

Set a variable for one command only.

```sh
REGION=us python3 showenv.py
```

## Chapter 9: Running Commands

Run a command from Python with `subprocess.run` and a list; capture its output as text.

```python
>>> import subprocess
>>> cmd = ["df", "-h", "/"]
>>> result = subprocess.run(
...     cmd, capture_output=True, text=True)
>>> result.returncode
>>> print(result.stdout)
>>> result.stderr
```

List a folder that does not exist: without `check=True`, the failure is easy to miss.

```sh
python3 listlogs.py
```

Check the exit code.

```sh
echo $?
```

`timeout=` stops a command that takes too long.

```sh
python3 wait.py
```

Why `shell=True` with a string is risky: the injected command runs; with a list it does not.

```sh
python3 unsafe.py
```

Often a library is better than a command: `shutil.disk_usage` instead of parsing `df`.

```python
>>> import shutil
>>> usage = shutil.disk_usage("/")
>>> round(usage.used / usage.total * 100)
>>> usage.free // 1024**3
```

## Chapter 10: JSON, YAML and Config

`json.loads` turns JSON text into Python dicts and lists.

```python
>>> import json
>>> text = '{"name": "web-1", "port": 8080, "ok": true}'
>>> server = json.loads(text)
>>> type(server)
>>> server["port"] + 1
>>> server
```

`json.dumps` and `json.dump` go the other way, to text or to a file.

```python
>>> import json
>>> report = {"host": "devbox", "ok": True, "owner": None}
>>> json.dumps(report)
>>> print(json.dumps(report, indent=2))
>>> with open("report.json", "w", encoding="utf-8") as f:
...     json.dump(report, f, indent=2)
...
```

Look at the JSON file Python wrote.

```sh
cat report.json
```

`json.load` reads it back from the file.

```python
>>> import json
>>> with open("report.json", encoding="utf-8") as f:
...     data = json.load(f)
...
>>> data["host"]
>>> data["owner"] is None
```

On Ubuntu 24.04, pip refuses to install into the system Python (externally-managed-environment, PEP 668).

```sh
pip install pyyaml
```

Create a virtual environment in the folder `.venv`.

```sh
python3 -m venv .venv
```

Activate it: `python` and `pip` now point into `.venv`.

```sh
source .venv/bin/activate
```

Check which python runs now.

```sh
which python
```

Read a YAML file with `yaml.safe_load`: you get normal dicts and lists.

```python
>>> import yaml
>>> with open("servers.yaml", encoding="utf-8") as f:
...     config = yaml.safe_load(f)
...
>>> config["disk"]
>>> config["process"]
>>> len(config["servers"])
>>> config["servers"][0]
>>> config["servers"][0]["url"]
```

Save the exact package versions to `requirements.txt`.

```sh
pip freeze > requirements.txt
```

Look at the file.

```sh
cat requirements.txt
```

pip and the venv module are two small system packages on Ubuntu: the apt line from chapter 1, if you skipped it.

```sh
sudo apt install python3-pip python3-venv
```

## Chapter 11: Talking to APIs

Install the requests library quietly.

```sh
pip install -q requests
```

List what is installed in the venv.

```sh
pip list
```

GET a URL with a timeout; read the status code, the JSON body and a header.

```python
>>> import requests
>>> url = "http://localhost:8080/status"
>>> response = requests.get(url, timeout=5)
>>> response.status_code
>>> response.json()
>>> data = response.json()
>>> data["status"]
>>> response.headers["Content-Type"]
```

Send query parameters with `params=`.

```python
>>> import requests
>>> url = "http://localhost:8080/servers"
>>> query = {"region": "eu"}
>>> response = requests.get(url, params=query, timeout=5)
>>> response.url
>>> for server in response.json():
...     print(server["name"], server["status"])
...
```

A server error is not an exception by itself: check `status_code` or `.ok`.

```python
>>> import requests
>>> url = "http://localhost:8080/orders"
>>> response = requests.get(url, timeout=5)
>>> response.status_code
>>> response.ok
>>> response.json()
```

Run the API checker against a working endpoint.

```sh
python3 api_check.py http://localhost:8080/status
```

Against a port where nothing listens: only the last line of the long traceback, the exception name.

```sh
python3 api_check.py http://localhost:8081/status 2>&1 | tail -n 1 | cut -d: -f1
```

The second version catches the error and prints a short message instead.

```sh
python3 api_check.py http://localhost:8081/status
```

A slow endpoint hits the 2-second timeout.

```sh
python3 api_check.py http://localhost:8080/slow
```

`raise_for_status()` turns the HTTP 500 into an error.

```sh
python3 api_check.py http://localhost:8080/orders
```

Check the exit code.

```sh
echo $?
```

Remove the token from the shell.

```sh
unset API_TOKEN
```

Without the token, the script stops with a clear message.

```sh
python3 announce.py
```

A wrong token: the API answers 401.

```sh
API_TOKEN=wrong python3 announce.py
```

Set the (fake demo) token again.

```sh
export API_TOKEN=demo-token-12345
```

A simple retry loop: try three times, with a pause between tries.

```sh
python3 retry.py
```

## Chapter 12: Logs and Regular Expressions

By default, logging shows only WARNING and above.

```python
>>> import logging
>>> logging.info("Check started")
>>> logging.warning("Disk is at 85%")
```

Run the script that logs to a file with a level and a format.

```sh
python3 logdemo.py
```

Read the log file: time, level and message on each line.

```sh
cat tools.log
```

Look at the first two lines of the web access log.

```sh
head -n 2 /var/log/coffee/access.log
```

Split a log line into fields by spaces.

```python
>>> from pathlib import Path
>>> log = Path("/var/log/coffee/access.log")
>>> lines = log.read_text(encoding="utf-8").splitlines()
>>> len(lines)
>>> parts = lines[0].split()
>>> parts[0]
>>> parts[8]
>>> parts[3]
>>> parts[6]
```

Regular expressions: `re.search`, groups in parentheses, and named groups.

```python
>>> import re
>>> line = 'GET /menu HTTP/1.1" 404 512'
>>> m = re.search(r"\d{3}", line)
>>> m.group()
>>> m = re.search(r'" (\d{3}) (\d+)', line)
>>> m.group(1), m.group(2)
>>> m = re.search(r'" (?P<status>\d{3})', line)
>>> m["status"]
>>> re.search(r"\d{3}", "no digits here") is None
```

Turn the log's time text into a datetime with `strptime`, and format it with `strftime`.

```python
>>> from datetime import datetime
>>> stamp = "10/Mar/2026:11:42:07 +0000"
>>> when = datetime.strptime(stamp, "%d/%b/%Y:%H:%M:%S %z")
>>> print(when)
>>> when.hour
>>> when.strftime("%H:00")
```

`collections.Counter` counts things for you.

```python
>>> from collections import Counter
>>> codes = ["200", "404", "200", "500", "200"]
>>> counts = Counter(codes)
>>> counts
>>> counts["200"]
>>> counts["301"]
>>> counts.most_common(1)
```

Make the log report script executable.

```sh
chmod +x logreport.py
```

Report on the web log: requests per status, top IPs, errors per hour.

```sh
./logreport.py /var/log/coffee/access.log
```

## Chapter 13: Real Tool: Health Checker

Make the health checker executable.

```sh
chmod +x healthcheck.py
```

Run all checks from `servers.yaml` and print a table.

```sh
./healthcheck.py servers.yaml
```

Exit code 1, because some checks failed.

```sh
echo $?
```

The last lines of the tool's own log file.

```sh
tail -n 3 healthcheck.log
```

The same results as JSON (only the top, with `head`).

```sh
./healthcheck.py servers.yaml --json | head -n 12
```

List your crontab. Add the line with `crontab -e`; it shows `*/5 * * * * cd ~/tools && .venv/bin/python healthcheck.py servers.yaml` (every 5 minutes, using the venv's python by its path). Delete it again with `crontab -e` when you are done.

```sh
crontab -l
```

## Chapter 14: Testing and Sharing

After a change in logtools.py, the report crashes on lines whose size is `-`.

```sh
./logreport.py /var/log/coffee/access.log
```

Install pytest into the venv.

```sh
pip install -q pytest
```

Run the tests: one fails, and the short traceback shows why.

```sh
pytest -q --tb=short
```

After the fix, all tests pass.

```sh
pytest
```

The report works again (last 6 lines).

```sh
./logreport.py /var/log/coffee/access.log | tail -n 6
```

Save the package versions again, now with pytest.

```sh
pip freeze > requirements.txt
```

Look at the file.

```sh
cat requirements.txt
```

Max, on his own account: create his own venv in his copy of the tools.

```sh
python3 -m venv .venv
```

Activate it.

```sh
source .venv/bin/activate
```

Install exactly the versions from `requirements.txt`.

```sh
pip install -q -r requirements.txt
```

Just enough about classes to read other people's code: `__init__`, `self` and a method.

```sh
python3 server.py
```
