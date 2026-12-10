# Python for DevOps: Zero to Real Automation

Video: https://youtu.be/hxvL8u5UIgw
Watch the video, then come back here.

## What you'll learn
- **0:00 Opening**: Sara's Bash health check has grown to 120 lines, and her manager wants JSON, a log report and 30 servers from a YAML file: time for Python
- **3:45 Chapter 1: Setup and First Run**: python3, the REPL, your first script, the shebang and chmod +x, why indentation matters
- **8:12 Chapter 2: Values and Variables**: strings, numbers, booleans and None, f-strings, string methods, conversions
- **12:46 Chapter 3: Decisions and Loops**: if, elif and else, for and range, while, break and continue, enumerate
- **16:52 Chapter 4: Lists, Dicts, Tuples and Sets**: the data shapes that make Python better than Bash for structured data, plus comprehensions
- **21:21 Chapter 5: Functions and Modules**: def, arguments and defaults, return, docstrings, import, and `if __name__ == "__main__"`
- **25:39 Chapter 6: Files and Paths**: pathlib, with open, read and write modes, utf-8, shutil
- **30:24 Chapter 7: Errors and Exceptions**: reading a traceback from the bottom, try and except, raise, sys.exit codes, standard error
- **34:44 Chapter 8: Command-Line Tools**: sys.argv, argparse, environment variables, and keeping secrets out of the code
- **39:27 Chapter 9: Running Commands**: subprocess.run with a list, capture_output, check, timeout, and why shell=True is risky
- **43:38 Chapter 10: JSON, YAML and Config**: json, the externally-managed-environment error on Ubuntu, venv, pip, yaml.safe_load, requirements.txt
- **49:05 Chapter 11: Talking to APIs**: requests, timeouts, status codes, raise_for_status, tokens from the environment, a simple retry
- **54:30 Chapter 12: Logs and Regular Expressions**: logging, re with named groups, collections.Counter, datetime.strptime
- **1:00:25 Chapter 13: Real Tool: Health Checker**: reads servers.yaml, checks disk, processes and HTTP endpoints, prints a table or JSON, logs, exits with an honest code, runs from cron
- **1:05:07 Chapter 14: Testing and Sharing**: pytest, a failing test fixed calmly, requirements.txt for a teammate, and just enough about classes to read other people's code
- **1:10:10 Wrapping Up**: when to pick Bash and when to pick Python, and a one-screen cheat sheet

Versions used in the video: Python 3.12 on Ubuntu 24.04 LTS (any Python 3.11 or newer works; Mac is almost the same, on Windows use WSL).
The people (Sara, Max, Lina), servers and log entries are fictional, and the web API is a small local demo.
The token `demo-token-12345` is a fake demo value.

## The lab

The lab image has everything from the video ready: Python 3.12, the three users, the web logs in
`/var/log/coffee`, Sara's small website in `~/site` and the demo API. From the folder that contains `lab/`:

```sh
docker build -t devops-lab-08 lab/
docker run -d --name devops-lab-08 --hostname devbox devops-lab-08
docker exec -d -u nobody devops-lab-08 python3 /opt/coffee/demo_api.py
docker exec -it -u sara -w /home/sara devops-lab-08 bash
```

- The container's main process is `cron -f` (chapter 13 checks that cron is running and adds a crontab line), so it runs in the background and you open a shell with `docker exec`.
- The third line starts the demo API on `http://localhost:8080` inside the container (`/status`, `/servers`, `/orders` answers 500, `/slow`, `/flaky`, and `POST /deploys` with the demo token). Start it again if you restart the container.
- The build needs internet (apt packages). So does the video's `pip install pyyaml`, `requests` and `pytest`: they are not in the image, you install them in your own venv in chapters 10, 11 and 14.
- Chapter 14, Max's side: the video copies Sara's tools to Max off screen. To do the same:

  ```sh
  docker exec devops-lab-08 sh -c 'mkdir /home/max/tools && cd /home/sara/tools && cp *.py servers.yaml requirements.txt README.md /home/max/tools/ && chown -R max:max /home/max/tools'
  docker exec -it -u max -w /home/max/tools devops-lab-08 bash
  ```
- When you are done: `docker rm -f devops-lab-08`.

## Files in this folder
- `cheatsheet.md`: every command and every Python prompt session from the video, by chapter
- `files/`: the scripts Sara writes in `~/tools`, in their final version (some files change during the video; earlier versions are not included). Copy them into the lab, or type them yourself as in the video. After copying, run `chmod +x` on the scripts that start with a shebang line.
  - `files/hello.py`: the first script, with a shebang and an indented if block (chapter 1)
  - `files/ask.py`: asks for a server name and a port with `input()` (chapter 2)
  - `files/decide.py`: if / elif / else on a disk percentage (chapter 3)
  - `files/loops.py`: `enumerate`, `continue`, `break` and `while` (chapter 3)
  - `files/compare.sh`, `files/compare.py`: the same small task in Bash and in Python (chapter 3)
  - `files/inventory.py`: a list of dicts, and list and dict comprehensions (chapter 4)
  - `files/checks.py`: two functions, docstrings, type hints and the `__main__` guard (chapter 5)
  - `files/countlog.py`: counts lines and server errors in the access log (chapter 6)
  - `files/backup.py`: copies and archives `~/site` with shutil, prints disk usage (chapter 6)
  - `files/readconf.py`: reads `limit.txt` with try / except and an honest exit code (chapter 7)
  - `files/percent.py`: `raise`, `else` and `finally` (chapter 7)
  - `files/args.py`: prints `sys.argv` (chapter 8)
  - `files/diskcheck.py`: the argparse disk checker with `--limit`, `--unit` and `--quiet` (chapter 8)
  - `files/showenv.py`: reads `REGION` and `API_TOKEN` from the environment (chapter 8)
  - `files/listlogs.py`: subprocess.run with `check=True` and CalledProcessError (chapter 9)
  - `files/wait.py`: subprocess.run with a timeout (chapter 9)
  - `files/unsafe.py`: shows why `shell=True` with a string is risky (chapter 9)
  - `files/servers.yaml`: the health checker's config, final version with the `inventory` endpoint added in chapter 13 (first written in chapter 10)
  - `files/api_check.py`: checks one URL with requests and catches timeouts, refused connections and HTTP errors (chapter 11)
  - `files/announce.py`: POSTs a deploy note with a token from the environment (chapter 11)
  - `files/retry.py`: a simple retry loop against `/flaky` (chapter 11)
  - `files/logdemo.py`: logging to `tools.log` with a level and a format (chapter 12)
  - `files/logtools.py`: parses one access-log line with a regex with named groups; final version, with the fix for the `-` size from chapter 14
  - `files/logreport.py`: the log report (requests per status, top IPs, errors per hour, bytes sent) (chapters 12 and 14)
  - `files/healthcheck.py`: the real tool from chapter 13 (disk, process and HTTP checks, table or `--json`, log file, exit code)
  - `files/test_logtools.py`: the pytest tests for `parse_line` (chapter 14)
  - `files/README.md`: the short README Sara writes for her team (chapter 14)
  - `files/requirements.txt`: the real `pip freeze` output from chapter 14 (versions of that day; newer ones will work too)
  - `files/server.py`: a tiny class, just enough to read other people's code (chapter 14)
- `lab/Dockerfile`: the lab image (Ubuntu 24.04, Python 3.12, users sara, max and lina, cron)
- `lab/access.log`, `lab/error.log`: the coffee shop's fictional web logs, copied to `/var/log/coffee`
- `lab/site/`: Sara's small website (`index.html`, `menu.txt`, `style.css`), copied to `/home/sara/site`
- `lab/demo_api.py`: the small local demo API (listens on 127.0.0.1:8080 only)

## Sources
- The official Python documentation (docs.python.org)
- PEP 668 (peps.python.org/pep-0668)
- The Python Packaging User Guide (packaging.python.org)
- The Requests, PyYAML and pytest documentation

"Python" and the Python logo are trademarks of the Python Software Foundation.

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
