# Linux for DevOps: Advanced

Video: https://youtu.be/4kySwjD96mg
Watch the video, then come back here.

Part 2 of Linux for DevOps: the skills you use every day to run, automate, debug and secure real Linux servers, ending with one Bash script that turns a fresh server into a ready one. Watch [02-linux-essentials](../02-linux-essentials/) first: everything here builds on it.

## What you'll learn
- **0:00 Going Deeper**: why deeper Linux matters at 2 a.m., and what this video covers
- **2:34 Chapter 1: Streams, Pipes & Redirection**: stdin, stdout and stderr, redirecting output and errors to files, pipes, `tee` and `/dev/null`
- **5:40 Chapter 2: Text Processing Power Tools**: `grep`, `cut`, `sort`, `uniq -c`, `wc`, `sed` and `awk`, with a real access-log analysis (top IPs and 404s)
- **8:59 Chapter 3: Bash Scripting That Holds Up**: the shebang, variables and quoting, arguments, `if`, `for`, functions, exit codes and `set -euo pipefail`
- **12:40 Chapter 4: Environment & Scheduling**: environment variables, `export` and `PATH`, cron and crontab, and systemd timers
- **16:16 Chapter 5: systemd in Depth**: writing a unit file for your own app, `Restart=on-failure`, `daemon-reload`, `enable --now`, journald and logrotate
- **20:11 Chapter 6: Disks & Storage**: `df`, `du`, `lsblk`, mounting, `/etc/fstab` with UUIDs, inodes and LVM
- **24:02 Chapter 7: Networking from the Shell**: `ip`, `ss -tulpn`, `ping`, `curl`, `dig`, `/etc/hosts` and `ufw`
- **27:37 Chapter 8: Performance & Troubleshooting**: load average, `free`, `vmstat`, `iostat`, the OOM killer, `dmesg`, and a step-by-step checklist
- **31:00 Chapter 9: Hardening a Server**: SSH without root login or passwords, least-privilege sudo, unattended-upgrades, a firewall with `ufw`, and fail2ban
- **34:41 Chapter 10: Mini Project: Automate a Server Setup**: one Bash script that creates a user, installs packages, configures the firewall, installs a systemd service and adds a cron health check
- **38:30 Wrapping Up**: what you can do now, and the next step on the roadmap: networking

Every chapter ends with a short recap and a quick question, so you can check yourself as you go.

## The lab
Same as the video: Ubuntu 24.04 LTS. Use a **spare** Ubuntu 24.04 server or virtual machine, never a production one: this video changes the firewall, SSH settings, disks and services. Several chapters (systemd, ufw, fail2ban, mounting disks) need a real machine with systemd, so a VM or a small cloud server works best.

The install lines the video uses:

```sh
sudo apt update && sudo apt install -y nginx sysstat
sudo apt install -y fail2ban
```

The mini project (`files/setup.sh`) installs `curl ufw fail2ban python3 python3-systemd` by itself. For the disk chapter you need an extra, empty data disk (the video calls it `sdb`); `mkfs` erases the disk you point it at, so check the name with `lsblk` first.

Versions in the video: Ubuntu 24.04 LTS, systemd 255, OpenSSH 9.6p1, nginx 1.24.0, fail2ban 1.0.2, ufw 0.36.2.

## Files in this folder
- `cheatsheet.md`: every command from the video, by chapter, with a one-line explanation each
- `files/backup.sh`: the chapter 3 backup script; chapter 4 installs it to `/usr/local/bin/`
- `files/site.conf`: the small test file for `sed` in chapter 2 (created with `printf`)
- `files/etc/systemd/system/backup.service` and `backup.timer`: the systemd timer pair from chapter 4 (backup every night at 02:30)
- `files/opt/myapp/bin/myapp`: the stand-in app from chapter 5 (a tiny Python web server)
- `files/etc/systemd/system/myapp.service`: the unit file for your own service, chapter 5
- `files/etc/logrotate.d/myapp`: the logrotate config from chapter 5
- `files/etc/ssh/sshd_config.d/00-hardening.conf`: SSH hardening from chapter 9 (no root login, no passwords). Test a key login in a second terminal before you restart SSH
- `files/etc/sudoers.d/deploy`: the narrow sudo rule from chapter 9. Edit it with `sudo visudo -f /etc/sudoers.d/deploy`, never directly
- `files/etc/fail2ban/jail.local`: the fail2ban jail from chapter 9 (5 failures in 10 minutes: banned for 1 hour)
- `files/setup.sh`: the chapter 10 mini project. Run it with `sudo bash setup.sh`; it is safe to run twice. It also writes `/usr/local/bin/healthcheck.sh` and `/etc/cron.d/myapp-health` for you

The paths under `files/` mirror where each file goes on the server.

## Sources
- The Linux man-pages project (man7.org)
- The GNU Bash and grep manuals
- The systemd documentation
- Ubuntu Server docs (UFW, automatic updates)
- The OpenSSH and fail2ban documentation

The server `web-01`, the users `ubuntu`, `deploy` and `myapp`, the app and the addresses (`203.0.113.x`, `198.51.100.x`, `192.0.2.x`, `10.0.0.5`) are examples; the public-looking IPs come from ranges reserved for documentation. Some outputs in chapters 2, 6 and 8 (marked "Production server" in the video) show a busy server's situation in the real output format.

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
