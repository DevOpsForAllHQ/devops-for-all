# Linux for DevOps: The Essentials

Video: https://youtu.be/cmWOIZ7zfMM
Watch the video, then come back here.

Almost every DevOps tool, from Docker to Kubernetes, runs on Linux. This video takes you from your first terminal command to a live web server. No prior experience needed. Watch [01-what-is-devops](../01-what-is-devops/) first; next comes [03-linux-advanced](../03-linux-advanced/).

## What you'll learn
- **0:00 Welcome**: where Linux sits on the DevOps roadmap (step 1) and what this video covers
- **2:00 Chapter 1: Why Linux for DevOps**: servers, the cloud and containers; the kernel vs a distribution (Ubuntu, Debian, Red Hat, Rocky, Alpine); where to practise (a VM, WSL on Windows, or a small cloud server)
- **4:56 Chapter 2: The Terminal & the Shell**: reading the prompt, command anatomy, `man`, `--help`, Tab completion, history and Ctrl+C
- **8:19 Chapter 3: The Linux Filesystem**: one tree from `/`, the key folders (`/etc`, `/var/log`, `/home`...), absolute vs relative paths, `pwd`, `cd` and `ls -la`
- **11:31 Chapter 4: Working with Files**: `mkdir -p`, `touch`, `cp`, `mv`, `rm` (and why `rm -rf` deserves respect), `cat`, `less`, `head`, `tail -f`, nano and wildcards
- **15:35 Chapter 5: Users, Groups & Permissions**: `whoami`, `id`, reading `ls -l`, `chmod 755` / `644`, `chown` and `sudo`
- **19:13 Chapter 6: Processes**: `ps aux`, `top` and `htop`, `kill`, SIGTERM vs SIGKILL, and background jobs
- **22:49 Chapter 7: Installing Software**: `apt` (update, upgrade, install, search, remove, purge), and the `dnf` equivalents
- **25:26 Chapter 8: Services & Logs**: `systemctl status / start / stop / restart / enable`, `journalctl` and `/var/log`
- **28:37 Chapter 9: Remote Servers with SSH**: `ssh`, `ssh-keygen`, Ed25519 keys, `ssh-copy-id`, `scp`, and the golden rule for private keys
- **32:26 Chapter 10: Mini Project: Your First Web Server**: nginx, from an empty machine to a live page
- **35:38 Wrapping Up**: the cheat sheet, and what comes next in the Advanced video

Every chapter ends with a short recap and a quick question, so you can check yourself as you go.

## The lab
Same as the video: Ubuntu 24.04 LTS. Use a virtual machine (VirtualBox + Ubuntu), WSL on Windows, or a small cloud server. Start safe with a VM or WSL, and pause the video to type every command yourself.

On Windows, install WSL from PowerShell (as administrator):

```sh
wsl --install
```

The install lines the video uses:

```sh
sudo apt update
sudo apt install htop
sudo apt install -y nginx
sudo apt install openssh-server
sudo apt install curl
```

`openssh-server` is only needed if you practise SSH on a VM or WSL (then connect with `ssh dev@localhost`). `htop` and `curl` are often already installed. Versions in the video: Ubuntu 24.04 LTS, nginx 1.24.0.

## Files in this folder
- `cheatsheet.md`: every command from the video, by chapter, with a one-line explanation each
- `files/deploy.sh`: the one-line script from chapter 5, used to practise `ls -l` and `chmod`
- `files/index.html`: the page from the chapter 10 mini project; it goes in `/var/www/html/index.html` (edit it with `sudo nano`)

## Sources
- The GNU coreutils manual
- The systemd documentation
- The OpenSSH documentation
- Ubuntu and Debian docs
- The TOP500 list and W3Techs

The server `web-01`, the user `dev` and the address `203.0.113.10` are examples: the IP comes from a range reserved for documentation, so it never points at a real machine. Use your own server's user and address.

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
