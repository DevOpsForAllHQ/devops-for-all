# Bash Scripting for DevOps: Zero to Real Automation

Video: https://youtu.be/g65gIrPy-lA
Watch the video, then come back here.

## What you'll learn
- **0:00 Opening**: the six commands typed by hand every week, and the rule: typed it three times? Script it.
- **3:59 Chapter 1: Your First Script**: the shebang, `chmod +x`, `./script.sh` versus `bash script.sh`, why `sh` is not Bash on Ubuntu, and PATH
- **7:58 Chapter 2: Variables and Quoting**: double versus single quotes, command substitution, the unquoted-variable bug, `export` and `readonly`
- **12:54 Chapter 3: Input and Exit Codes**: `$1`, `$#`, `$@`, `read -r`, `$?`, `exit`, `&&` and `||`, and error messages on stderr
- **17:09 Chapter 4: Decisions**: `if`, `elif`, `else`, `[[ ]]` versus `[ ]`, file, string and number tests, `(( ))`, and `case`
- **22:37 Chapter 5: Loops**: `for`, globbing and `nullglob`, brace ranges, C-style `for`, `while`, `until`, and reading a file line by line the safe way
- **27:46 Chapter 6: Functions**: arguments, `local`, return status versus output, `log` and `die` helpers, and `source`
- **31:46 Chapter 7: Pipes, Redirects and Text Tools**: stdout, stderr, `/dev/null`, grep, cut, sort, `uniq -c`, wc, head, tail, tr, sed, awk and here-documents, with the top IPs in a web log
- **38:22 Chapter 8: Arrays, Expansion and Arithmetic**: indexed and associative arrays, default values, trimming paths and extensions, and `$(( ))`
- **43:06 Chapter 9: Scripts That Don't Break**: `set -e`, `set -u`, `set -o pipefail` (and their limits), `trap` and `mktemp`, `bash -x`, and ShellCheck finding a real bug
- **49:03 Chapter 10: Real Script: Backup**: arguments and checks, tar with the date in the name, verifying the archive, keeping only the last few, logging, and a dry run
- **55:25 Chapter 11: Real Script: Health Check**: disk, memory, load, a process and an HTTP check, with OK and FAIL lines and a useful exit code
- **1:00:46 Chapter 12: APIs and JSON**: curl with `-f`, `--max-time` and `--retry`, jq filters and `select`, a POST request, and building JSON safely with `jq -n --arg`
- **1:06:30 Chapter 13: Scheduling**: crontab and its five fields, cron's small environment, logging, `flock` against overlapping runs, and systemd timers
- **1:11:08 Wrapping Up**: a reusable script template, a one-page cheat sheet, and an honest look at when Bash is the wrong tool

Every command and script in the video was run for real on Ubuntu 24.04 LTS with Bash 5.2, and the video shows its
real output. Any Linux with Bash 5 works for following along (a virtual machine or a container is fine; a Mac's
built-in Bash is the old 3.2). Sara, Max, Lina, the Corner Coffee website, the web log and the practice API are fictional.

## The lab
The video runs in one Ubuntu 24.04 container named `devbox`. The image in `lab/` has Bash and every tool the video
uses (curl, jq, shellcheck, cron, systemd-analyze, flock), the users `sara`, `max` and `lina`, Sara's copy of the
coffee-shop site in `~/site`, the web log `/var/log/coffee/access.log`, and a tiny practice JSON API.

```sh
docker build -t devops-lab-07 lab/
docker run -d --name devops-lab-07 --hostname devbox devops-lab-07
docker exec -d -u www-data devops-lab-07 python3 /opt/coffee/coffee_api.py
docker exec -it devops-lab-07 su - sara
```

- The container runs `sleep infinity`, so it stays up in the background; `su - sara` gives you Sara's login shell
  in her home folder. In chapter 10, Max's terminal is `docker exec -it devops-lab-07 su - max`.
- The third line starts the practice API on `localhost:8080` (as the user www-data). Chapters 11 and 12 need it,
  and the health check looks for its process. Start it again after a container restart.
- The build needs internet (it installs packages with apt-get). The lessons themselves only talk to `localhost`.
- When you are done: `docker rm -f devops-lab-07`.

About `/home`: the image prepares the home folders at build time (`lab/setup.sh`) and only *copies* them to
`/opt/home.skel`; it does not move them. So the plain `docker run` line above has working homes. In the video, `/home`
was a small file system of its own, so that `df -P /home` in chapter 11 shows a small disk and not the host's.
To get the same, start the container with an empty tmpfs on `/home`, then copy the homes into it:

```sh
docker run -d --name devops-lab-07 --hostname devbox --tmpfs /home:exec,mode=755,size=512m devops-lab-07
docker exec devops-lab-07 cp -a /opt/home.skel/. /home/
```

Other differences from the video:
- The video's clock was set to 14 March 2026. Your archive names and log lines use today's date: in chapter 10, use
  today's date in `tar -tzf ~/backups/site-....tar.gz`. The five fake older archives from the video still sort before today.
- cron and systemd do not run in the container: `crontab -e` and `crontab -l` work, but the jobs never fire, and the
  `systemctl` lines are for a real server (the video says so too). `systemd-analyze calendar` works.
- Disk, memory, load and process numbers depend on your machine.

## Files in this folder
- `cheatsheet.md`: every command from the video, by chapter
- `files/`: every script and file Sara writes in the video, byte for byte as in the lab. When a script grows over a
  chapter, the final version has the real name and the earlier ones are kept next to it:
  - `files/greet.sh` (chapter 3), earlier version `files/greet.v1.sh`
  - `files/cleanup.sh` (chapter 9, with `set -e`); the first version is `files/cleanup-v1.sh`, the real copy Sara makes for ShellCheck
  - `files/typo.sh` (chapter 9, `set -eu`), earlier version `files/typo.v1.sh`; the misspelled variable is the point of the lesson
  - `files/errors.sh` (chapter 9, file name fixed), earlier versions `files/errors.v1.sh` (no pipefail) and `files/errors.v2.sh` (pipefail, still the wrong file name): broken on purpose
  - `files/backup.sh` (chapter 10, final: checks, verify, rotation, dry run), earlier versions `files/backup.v1.sh` and `files/backup.v2.sh`
  - `files/health.sh` (chapter 11, all five checks), earlier version `files/health.v1.sh` (disk only)
  - `files/notify.sh` (chapter 12, JSON built with jq), earlier version `files/notify.v1.sh` (hand-made JSON that breaks on quotes, on purpose)
  - one version only: `hello.sh`, `showenv.sh`, `ask.sh`, `check.sh`, `diskwarn.sh`, `envinfo.sh`, `greetall.sh`,
    `wait.sh`, `readlines.sh`, `scan.sh`, `fn-greet.sh`, `fn-local.sh`, `fn-return.sh`, `lib.sh`, `uselib.sh`,
    `report.sh`, `arr.sh`, `ports.sh`, `need.sh`, `tmpdemo.sh` (fails on purpose, to show the trap), `apicheck.sh`, `template.sh`
  - `files/servers.txt`: the server list of chapter 5 (documentation IP addresses)
  - `files/sara.cron`: Sara's crontab from chapter 13 (what she types in `crontab -e`)
  - `files/backup.service` and `files/backup.timer`: the systemd timer of chapter 13
  - After copying a script, make it executable: `chmod +x name.sh`. Several scripts expect to live in `~/scripts`
    (for example `uselib.sh` and `backup.sh` load `lib.sh` from there or from their own folder).
- `lab/Dockerfile`: the lab machine; build context in the same folder:
  - `lab/setup.sh`: prepares the web log, the API and Sara's site while the image is built
  - `lab/access.log`: the fictional web log (documentation IP ranges only), and `lab/make_access_log.py`, the script that generated it
  - `lab/coffee_api.py`: the practice JSON API (`/health`, `/api/status`, `/api/broken`, `/api/notify`)
  - `lab/site/`: Sara's copy of the coffee-shop website

## Sources
- The GNU Bash Reference Manual: https://www.gnu.org/software/bash/manual/
- The manual pages of every tool used (coreutils, grep, sed, awk, tar, curl, cron, systemd.timer)
- The jq manual
- The ShellCheck wiki

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
