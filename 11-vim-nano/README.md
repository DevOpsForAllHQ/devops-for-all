# Vim & nano for DevOps: Never Get Stuck Again

Video: https://youtu.be/ysLHj5Ak1cI
Watch the video, then come back here.

## What you'll learn
- **0:00 Opening**: two in the morning, `git commit` opens Vim, typed letters vanish and Ctrl+C won't quit; the way out is Esc, `:q!`, Enter. Why git, cron, sudo and Kubernetes all drop you into a terminal editor.
- **3:37 Chapter 1: nano: The Quick Fix**: the help bar (^ is Ctrl, M- is Alt), save with Ctrl+O, exit with Ctrl+X, search, cut and paste, undo, line numbers, and what an unwritable file looks like.
- **6:54 Chapter 2: Vim: Modes and Getting Out**: why typing scrambles your text, `i` and Esc, `:w` `:q` `:wq` `:x` `ZZ` `:q!`, the E37, E45 and E212 messages, and the swap file screen (E325).
- **11:34 Chapter 3: Moving Around**: `h j k l`, `w b e`, `0 ^ $`, `gg G`, `:42`, search with `/` `n` `N`, `*` and `%`.
- **13:59 Chapter 4: Editing Like You Mean It**: `x`, `dd`, `yy`, `p`, `u` and Ctrl+R, `o`, `A`, `cw`, `ciw`, `D`, the dot, counts, Visual mode, indent and join.
- **17:31 Chapter 5: Real DevOps Edits**: find and replace with `:%s`, YAML with spaces, pasting into Vim, `sudoedit`, `:w !sudo tee`, `visudo` and its syntax check, `crontab -e`, git commit messages, and choosing your editor with `EDITOR`, `VISUAL`, `select-editor` and `update-alternatives`.
- **24:33 Chapter 6: Traps and Rescue**: Ctrl+S freezes the terminal, Caps Lock, recording by accident, Ctrl+Z, Windows line endings, the missing final newline, `vimtutor`, and the one-line rescue.
- **28:23 Wrapping Up**: nano or Vim? Both. The cheat sheet for both editors and a checklist before you save a config.

## The lab

The video runs in a small Ubuntu 24.04 container with the users `sara`, `max` and `lina`, Vim, nano, git, cron
and sudo. On this lab server the team set the system editor to Vim (on a fresh Ubuntu it is nano), and there is
a root-owned config `/etc/webapp/site.conf` for the sudo scenes. From this folder:

```sh
docker build -t devops-lab-11 lab/
docker run -d --init --name devops-lab-11 --hostname devbox devops-lab-11
docker exec -it -u sara -w /home/sara devops-lab-11 bash
```

The container only waits (`sleep infinity`), so you run it in the background (`-d`) and open a shell in it as
`sara` with `docker exec`. `sara` may use sudo without a password (lab only). The build needs internet (it
downloads the Ubuntu packages). When you are done: `docker rm -f devops-lab-11`.

The video starts with two files in Sara's home folder. Copy them in from this folder (on your machine):

```sh
docker cp files/web.conf devops-lab-11:/home/sara/web.conf
docker cp files/app.env.v1 devops-lab-11:/home/sara/app.env
docker exec devops-lab-11 chown sara:sara /home/sara/web.conf /home/sara/app.env
```

For the opening and the commit in chapter 2, the team's config repo `~/ops` has `web.conf` committed, and the
port already changed and staged. Inside the container, as `sara`, set your git name and e-mail
(`git config --global user.name` / `user.email`), then run the lab's setup line:

```sh
mkdir ops && cp web.conf ops/ && cd ops && git init -q && git add . && git commit -qm 'First config' && sed -i 's/8080/8081/' web.conf && git add web.conf
```

No Docker? Follow along on Ubuntu 24.04: `sudo apt update`, then `sudo apt install vim nano` (in a container
you may already be root: then leave out sudo). Check with `vim --version` and `nano --version`.

Versions used in the video: Ubuntu 24.04 LTS, Vim 9.1, GNU nano 7.2, git 2.43.0, sudo 1.9.15p5, cron 3.0.
Every screen is a capture of a real 72 by 24 terminal. The dropped SSH connection in chapter 2 is simulated
with a hang-up signal. `kubectl edit` and `systemctl edit` are only named, not run. Other systems and versions
can show slightly different screens. The users (Sara, Max, Lina), the shop and its files are fictional.

## Files in this folder
- `cheatsheet.md`: every command and every key from the video, by chapter
- `files/web.conf`: the shop's web server config, the practice file for most Vim lessons (chapters 2 to 6)
- `files/app.env.v1`: the environment file as it starts in chapter 1 (copy it in as `app.env`)
- `files/app.env`: the same file after the nano edits of chapter 1 (`LOG_LEVEL=debug`, a new first line)
- `files/app.yaml.v1`: broken on purpose: line 5 is indented with a real tab (chapter 5)
- `files/app.yaml`: the same file after `:set expandtab tabstop=2 shiftwidth=2` and `:retab`: spaces only
- `files/.vimrc`: a tiny `~/.vimrc` (line 1 keeps Vim's own defaults) (chapter 5)
- `files/deploy`: the sudo rule written with `visudo` in chapter 5 (`/etc/sudoers.d/deploy`, mode 0440). Only ever edit sudo rules with `visudo`
- `files/backup.sh.v1`: broken on purpose: a script saved on Windows, with CR LF line endings (chapter 6)
- `files/backup.sh`: the same script after `:set ff=unix` and `:w`: Linux line endings, it runs
- `files/noeol.txt.v1`: on purpose: the last line has no newline at the end (chapter 6)
- `files/noeol.txt`: the same file after `:wq` in Vim, which adds the final newline
- `lab/Dockerfile`: the lab image (Ubuntu 24.04 with Vim, nano, tmux, cron, git and sudo)
- `lab/sara.sudoers`: lets `sara` use sudo without a password (lab only)
- `lab/site.conf`: the root-owned config `/etc/webapp/site.conf` used in the sudo scenes (chapters 1, 2 and 5)

Files with `.v1` are the version before the edit; the file without it is the final version. If your git
setup converts line endings (for example `core.autocrlf` on Windows), `backup.sh.v1` may lose or `backup.sh`
may gain its CR LF: check with `cat -A`, as in the video.

## Sources
- Vim's built-in help for Vim 9.1 (vimhelp.org)
- The GNU nano 7.2 manual (nano-editor.org)
- The POSIX vi and crontab pages
- The man pages of crontab, visudo, sudoers, sudo, git-var, update-alternatives and select-editor

Kubernetes, Git and Ubuntu are trademarks of their respective owners.

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
