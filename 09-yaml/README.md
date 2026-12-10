# YAML for DevOps: The Easy Way

Video: https://youtu.be/5p-CsFVszfQ
Watch the video, then come back here.

## What you'll learn
- **0:00 Opening**: Sara adds Norway (`NO`) to the shop's config, the deploy reports zero errors, and Norway stays closed: the Norway problem
- **2:45 Chapter 1: What YAML Is**: data, not a program; JSON and YAML side by side; scalars, maps and lists; reading a file with yq and with Python
- **5:53 Chapter 2: Keys, Values and Indentation**: key, colon, space, value; strings, numbers, booleans and null; spaces only, never tabs; how one line at the wrong level changes the meaning without any error
- **8:53 Chapter 3: Lists and Nesting**: the dash, lists of maps (the shape of containers and tasks), flow style with square and curly brackets, paths like `.servers[0].name`
- **11:22 Chapter 4: Strings and Quoting**: when you need quotes, single vs double quotes, `|` and `>` for multi-line text, and `|-` to strip the last line break
- **14:48 Chapter 5: The Traps**: NO, yes, on and off as booleans (YAML 1.1 vs 1.2), version 1.10 read as 1.1, leading zeros, 22:22, duplicate keys, and what PyYAML, yq, Ansible, Docker Compose and a Kubernetes checker really do with them
- **19:38 Chapter 6: Many Documents, Anchors and Merges**: three dashes, the ampersand and the asterisk, the merge key and where it works
- **22:14 Chapter 7: Tools: yamllint and yq**: yamllint (rules, exit codes, a `.yamllint` file) and yq (read, select, edit in place, convert to JSON)
- **25:15 Chapter 8: Reading Real Files**: a Docker Compose file, a Kubernetes Deployment and Service, an Ansible playbook and a CI pipeline, with the same three questions every time
- **29:02 Wrapping Up**: the five ideas, a one-screen cheat sheet, and a checklist before you commit a YAML file

Versions used in the video: Ubuntu 24.04 LTS, PyYAML 6.0.1, yq v4.54.3, yamllint 1.33.0, ansible-core 2.16.3,
Docker Compose v5.8.1, kubeconform v0.8.0. Tools change: a different version may behave differently, so read your
files back with the parser your tool uses.
The shop, its deploy script, the servers and all names are a fictional lab. The CI pipeline example uses GitLab CI's format;
other CI systems use YAML too, with their own key names.

## The lab

The lab image has every tool from the video installed. From the folder that contains `lab/`:

```sh
docker build -t devops-lab-09 lab/
docker run -d --name devops-lab-09 --hostname devbox devops-lab-09
docker exec -it -u sara -w /home/sara devops-lab-09 bash
```

- The image's main process is `sleep infinity`, so the container runs in the background and you open a shell with `docker exec`.
- The build needs internet (apt packages, and the yq, kubeconform, docker CLI and compose downloads). The downloads are the x86_64 (amd64) builds.
- `kubeconform` also needs internet when it runs: it downloads the Kubernetes schemas.
- There is no Docker daemon in the image: `docker compose config` only reads and checks files, which is all the video does.
- In the video, everything happens in `~/yaml` (`mkdir yaml && cd yaml`). Before chapter 5, put `ansible.cfg` and `inventory.yaml` from `files/` there: the video created them off screen, and `ansible-playbook` uses them.
- When you are done: `docker rm -f devops-lab-09`.

Without the lab, on Ubuntu 24.04 (on other systems, install the same three tools):

```sh
sudo apt install python3-yaml yamllint
sudo snap install yq
```

Use the Go yq by Mike Farah, version 4 (the Ubuntu apt package called yq is a different tool). Other systems and the
plain binary: mikefarah.gitbook.io/yq. Check it with `yq --version`.

## Files in this folder
- `cheatsheet.md`: every command from the video, by chapter
- `files/`: the files Sara writes in `~/yaml`, in their final version, plus a few earlier versions that matter (named `.v1`, `.v2`, `.v3`). Several files are broken on purpose, to show a real error.
  - `files/ansible.cfg`, `files/inventory.yaml`: a tiny Ansible project setup with two fictional hosts (created off screen in the video; needed by `vars.yaml` and `site.yaml`)
  - `files/shop.yaml`: the shop's config, final version with `"NO"` quoted (in chapter 7, `yq -i` then sets its version to `"1.10"`)
  - `files/shop.v1.yaml`: the version with the bare `NO` that keeps Norway closed (the bug of the opening)
  - `files/server.json`, `files/server.yaml`: the same server as JSON and as YAML (chapter 1)
  - `files/load.py`: loads a YAML file with PyYAML `safe_load` and prints the result (used all through the video)
  - `files/types.yaml`: one value of each type (chapter 2)
  - `files/nospace.yaml`: broken on purpose, no space after the colon (chapter 2)
  - `files/tab.yaml`: broken on purpose, a real tab character in the indentation (chapter 2)
  - `files/nested.yaml`: a nested map (chapter 2); `files/nested.v2.yaml` has `port` at the wrong level (valid, but it means something else); `files/nested.v3.yaml` is broken on purpose (`port` one space off)
  - `files/servers.yaml`: a list of maps (chapter 3)
  - `files/shapes.yaml`: flow style lists and maps (chapter 3)
  - `files/quotes.yaml`: when values need quotes (chapter 4)
  - `files/colon.yaml`: broken on purpose, an unquoted colon and space in a value (chapter 4)
  - `files/escapes.yaml`: single vs double quotes (chapter 4)
  - `files/block.yaml`, `files/chomp.yaml`: multi-line strings with `|`, `>` and `|-` (chapter 4)
  - `files/traps.yaml`: NO, yes, on, 1.10, 010 and 22:22 without quotes, the traps (chapter 5)
  - `files/vars.yaml`: an Ansible playbook that prints how Ansible reads those values (chapter 5)
  - `files/web.yaml`: a Compose file with the same values in `environment` (chapter 5)
  - `files/cm.yaml`: a Kubernetes ConfigMap with a bare `NO` (chapter 5)
  - `files/dup.yaml`: a duplicate key, on purpose (chapter 5)
  - `files/fixed.yaml`: the traps fixed with quotes and true / false (chapter 5)
  - `files/two.yaml`: two documents in one file (chapter 6)
  - `files/alias.yaml`, `files/merge.yaml`: anchors, aliases and the merge key (chapter 6)
  - `files/messy.yaml`: the cleaned file that yamllint accepts; `files/messy.v1.yaml` is the messy one, on purpose (trailing spaces, a bare NO, a duplicate key) (chapter 7)
  - `files/.yamllint`: yamllint settings that turn off the document-start rule (chapter 7)
  - `files/compose.yaml`: a Docker Compose file with a web and a database service (chapter 8)
  - `files/k8s.yaml`: a Kubernetes Deployment and Service (chapter 8)
  - `files/site.yaml`: an Ansible playbook that installs and starts nginx (chapter 8)
  - `files/.gitlab-ci.yml`: a CI pipeline with a lint and a deploy job (chapter 8)
- `lab/Dockerfile`: the lab image (Ubuntu 24.04 with PyYAML, yamllint, yq, ansible-core, kubeconform and the docker compose CLI)
- `lab/shop-deploy`: the shop's fictional deploy script from the opening, installed as `/usr/local/bin/shop-deploy`

## Sources
- The YAML 1.2.2 specification (yaml.org/spec/1.2.2)
- The YAML 1.1 type repository (yaml.org/type)
- The PyYAML documentation (pyyaml.org)
- The yq documentation (mikefarah.gitbook.io/yq)
- The yamllint documentation (yamllint.readthedocs.io)
- The official Kubernetes (kubernetes.io), Docker Compose (docs.docker.com), Ansible (docs.ansible.com) and GitLab CI (docs.gitlab.com) documentation

Kubernetes, Docker, Ansible and GitLab are trademarks of their respective owners.

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
