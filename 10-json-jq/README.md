# JSON & jq for DevOps: Tame Any JSON

Video: coming soon on https://www.youtube.com/@DevOpsForAllHQ
Watch the video, then come back here.

## What you'll learn
- **0:00 Opening**: a status API answers with one line of JSON, 820 characters long, and one jq line turns it into the three servers that are down.
- **2:16 Chapter 1: What JSON Is**: the six kinds of values, the strict rules with real error messages (trailing comma, single quotes, comments), pretty vs compact, JSON Lines for logs.
- **5:58 Chapter 2: jq Basics**: `jq .` to pretty print and check, `-r` for raw strings, paths like `.servers[0].name`, `[]` and slices, `keys`, `length` and `type`.
- **9:19 Chapter 3: Filters and Pipes**: `select()` with comparisons, `and`, `or`, `test()`; `map()`; building objects, arrays and strings; the `//` default and `has()`.
- **12:44 Chapter 4: Shaping Data**: `sort_by`, `group_by`, `unique`, `max_by`, `add`, `to_entries`, `-s` slurp, `--arg` and `--argjson`, `@csv`, `@tsv`, `@sh`, `@base64d`.
- **16:20 Chapter 5: jq in Your Scripts**: curl into jq, `-fsS` and `pipefail`, `jq -e` in `if` tests, loops, building JSON safely, editing a file with a temporary file and `mv`, filtering logs.
- **20:55 Chapter 6: Real DevOps JSON**: `ip -j`, `docker compose config`, `kubectl -o json`, a Kubernetes Secret, `terraform output -json`, and an AWS CLI-shaped example.
- **24:44 Chapter 7: Traps and Tips**: shell quoting, `Cannot iterate over null`, `//` and `false`, big numbers, duplicate keys, and building a filter one pipe at a time.
- **28:59 Wrapping Up**: five ideas to keep, the cheat sheet, and a checklist before you ship a script.

## The lab

The video runs in a small Ubuntu 24.04 container with the users `sara`, `max` and `lina`. It has jq and every
other tool the video uses, plus `status-api`: the lab's fictional status API, a small Python script that answers
on `localhost:8080` inside the container. From this folder:

```sh
docker build -t devops-lab-10 lab/
docker run -d --name devops-lab-10 --hostname devbox devops-lab-10
docker exec -it -u sara -w /home/sara devops-lab-10 bash
```

The container starts the status API and then waits, so you run it in the background (`-d`) and open a shell
in it as `sara` with `docker exec`. Then work in a new folder, as the lab does: `mkdir json && cd json`.
When you are done: `docker rm -f devops-lab-10`.

- The build needs internet: it downloads the Ubuntu packages, yq, kubeconform, the Docker CLI with the
  Compose plugin, kubectl and Terraform. The downloaded tools are the x86_64 (amd64) builds.
- There is no Docker daemon and no Kubernetes cluster in the lab: `docker compose config` needs neither, and
  `kubectl` only runs with `--dry-run=client`. Terraform has no providers and creates nothing.
- No Docker? Follow along on Ubuntu 24.04 with `sudo apt install jq` (check it with `jq --version`; other
  systems: jqlang.org). The status API's real answer is in [`files/servers.json`](files/servers.json): use
  that file for every command that reads `servers.json` (in the video it is saved with
  `curl -s localhost:8080/servers > servers.json`).

Versions used in the video: Ubuntu 24.04 LTS, jq 1.7.1 (`jq --version` prints `jq-1.7`), curl 8.5.0,
Python 3.12.3, Docker Compose v5.8.1, kubectl v1.37.4, Terraform v1.17.3. Older jq versions can change big numbers.

The API, the servers and the names (Sara, Max, Lina) are a fictional lab; the IP addresses are documentation
addresses. kubectl ran with `--dry-run=client` (no cluster), Terraform created nothing, and the AWS file is an
example shaped like the documented output of `aws ec2 describe-instances`, not a real account.

## Files in this folder
- `cheatsheet.md`: every command from the video, by chapter
- `files/servers.json`: the status API's real answer (one line of JSON), used by most commands of the video
- `files/server.json`: one server as a JSON object, with all six kinds of values (chapter 1)
- `files/trailing.json`: broken on purpose: a trailing comma (chapter 1)
- `files/single.json`: broken on purpose: single quotes (chapter 1)
- `files/comment.json`: broken on purpose: a comment (chapter 1)
- `files/app.log`: a JSON Lines log, one object per line (chapters 1, 4 and 5)
- `files/limits.json`: an object of settings for `to_entries` (chapter 4)
- `files/check.sh`: tells whether one server is up, using `jq -r --arg` (chapter 5)
- `files/down.sh`: one alert per server that is down: `curl -fsS | jq | while read`, with `pipefail` (chapter 5)
- `files/config.json`: the settings file edited safely with a temporary file and `mv` (chapter 5)
- `files/compose.yaml`: a two-service Compose file for `docker compose config --format json` (chapter 6)
- `files/main.tf`: a Terraform file with outputs only, it creates nothing (chapter 6)
- `files/ec2-example.json`: an example shaped like `aws ec2 describe-instances` output, not a real account (chapter 6)
- `lab/Dockerfile`: the lab image (Ubuntu 24.04 with jq, yq, curl, iproute2, the Docker CLI and Compose plugin, kubectl and Terraform)
- `lab/status-api`: the lab's fictional status API (`GET /servers`, `GET /health`), started with the container

## Sources
- RFC 8259
- ECMA-404
- The jq 1.7 manual (jqlang.org/manual/v1.7)
- jsonlines.org
- The official curl, Docker, Kubernetes, Terraform and AWS CLI documentation

Kubernetes, Docker, Terraform and AWS are trademarks of their respective owners.

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
