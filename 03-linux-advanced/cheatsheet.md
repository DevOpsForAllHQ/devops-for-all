# Linux for DevOps: Advanced: cheat sheet

Every command shown in the video, in the order it appears, with a one-line explanation.
Watch the video for the full story and the real output.

## Going Deeper

Before you start: install the two extra tools used in the video (on a spare Ubuntu 24.04 VM, never production).

```sh
sudo apt update && sudo apt install -y nginx sysstat
```

## Chapter 1: Streams, Pipes & Redirection

List one file that exists and one that does not, sending stdout to a file: the error still reaches the screen.

```sh
ls /etc/hostname /nope > out.txt
```

The file holds only the normal output.

```sh
cat out.txt
```

`>` sends stdout to a file and overwrites it (`cmd` stands for any command).

```sh
cmd > file
```

`>>` appends to the end of the file instead.

```sh
cmd >> file
```

`2>` sends stderr (errors) to their own file.

```sh
cmd 2> errors.log
```

Both streams to one file: stdout to the file first, then stderr to wherever stdout goes.

```sh
cmd > all.log 2>&1
```

Wrong order: stderr is pointed at the screen first, so errors still escape.

```sh
cmd 2>&1 > all.log
```

Bash shortcut for both streams at once.

```sh
cmd &> all.log
```

Throw all output away into `/dev/null`.

```sh
cmd > /dev/null 2>&1
```

A pipeline: count nginx processes (`[n]ginx` stops grep from counting its own line).

```sh
ps aux | grep '[n]ginx' | wc -l
```

Merge errors into stdout, then `tee` shows it on screen and saves it to a file.

```sh
ls /etc/hostname /nope 2>&1 | tee build.log
```

Fails with Permission denied: your own shell opens the file, before sudo runs.

```sh
sudo echo "10.0.0.5 db01" >> /etc/hosts
```

The fix: pipe into `sudo tee`, with `-a` to append.

```sh
echo "10.0.0.5 db01" | sudo tee -a /etc/hosts
```

## Chapter 2: Text Processing Power Tools

Find "error" in every file of a folder: `-r` recursive, `-i` ignore case, `-n` line numbers.

```sh
sudo grep -rin "error" /var/log/nginx/
```

Pipe long output into `less` to scroll and search.

```sh
sudo grep -rin error /var/log/nginx/ | less
```

Hide comments and blank lines (`-v` inverts, `-E` extended regex): only active settings remain. Add `-c` to count matches instead.

```sh
grep -vE '^\s*(#|$)' /etc/ssh/sshd_config
```

Cut the first field (separator `:`) of `/etc/passwd`: every user name.

```sh
cut -d: -f1 /etc/passwd
```

Count lines.

```sh
wc -l
```

Sort as numbers (`-n`), reversed (`-r`).

```sh
sort -nr
```

Collapse repeated lines and count them (adjacent lines only).

```sh
uniq -c
```

Without sort, uniq only merges neighbours, so nothing is merged here.

```sh
printf 'b\na\nb\na\nb\n' | uniq -c
```

Sort first, then `uniq -c` counts correctly.

```sh
printf 'b\na\nb\na\nb\n' | sort | uniq -c
```

sed: replace every match on every line (add `-i` to edit the file in place).

```sh
sed 's/old/new/g'
```

Create the small test file `site.conf` (see `files/site.conf`).

```sh
printf 'server {\n    listen 80;\n    server_name example.com;\n}\n' \
  > site.conf
```

Print the file with `listen 80;` replaced. Without `-i` the file itself is unchanged.

```sh
sed 's/listen 80;/listen 8080;/g' site.conf
```

awk splits lines into fields: print column 1.

```sh
awk '{print $1}'
```

Top 10 client IPs in an nginx access log: field 1, sort, count, rank, head.

```sh
awk '{print $1}' /var/log/nginx/access.log \
  | sort | uniq -c | sort -nr | head
```

Top missing pages: where field 9 (status) is 404, print field 7 (path), then count and rank.

```sh
awk '$9 == 404 {print $7}' /var/log/nginx/access.log \
  | sort | uniq -c | sort -nr | head
```

## Chapter 3: Bash Scripting That Holds Up

Create the script (see `files/backup.sh`).

```sh
nano backup.sh
```

Running it before it is executable fails with Permission denied.

```sh
./backup.sh /etc
```

Make the script executable.

```sh
chmod +x backup.sh
```

Check: the `x` bits are now set.

```sh
ls -l backup.sh
```

Run it as root, because it writes to `/backups`.

```sh
sudo ./backup.sh /etc
```

A variable: name, `=`, value, then read it back with `$`.

```sh
name="web01"
echo "Hello, $name"
```

Wrong: with spaces around `=`, Bash looks for a command called `name`.

```sh
name = "web01"
```

Unquoted variable: the file name with a space splits into two arguments, and cp fails.

```sh
mkdir -p bk && touch "my report.pdf"
file="my report.pdf"
cp $file bk/
```

Always quote variables.

```sh
cp "$file" bk/
```

Single quotes keep everything literal: this prints `$HOME`, not your home folder.

```sh
echo '$HOME'
```

`$( )` runs a command and puts its output in the string.

```sh
today="$(date +%F)"
```

A for loop over a list.

```sh
for host in web01 web02 db01; do
  echo "Checking $host"
done
```

Back up two folders; `/nope` is skipped and the script exits with 1.

```sh
sudo ./backup.sh /etc /var/www /nope
```

No arguments: the script prints its usage to stderr and exits with 1.

```sh
./backup.sh
```

Print the exit code of the last command (0 = success).

```sh
echo $?
```

A failing command...

```sh
ls /nope
```

...and one that succeeds: `true` always exits with 0.

```sh
true; echo $?
```

Write a test line into `app.log`.

```sh
echo "02:11 ERROR db timeout" > app.log
```

`if` can test a command directly: `grep -q` is true when it finds a match.

```sh
if grep -q "ERROR" app.log; then
  echo "Errors found"
fi
```

Fail fast: `-e` stops on the first error, `-u` makes unset variables an error, `pipefail` fails a pipeline if any part fails.

```sh
set -euo pipefail
```

Without pipefail, a failing command on the left of a pipe goes unnoticed.

```sh
bash -c 'set -e; false | true; echo survived'
```

With pipefail the pipeline fails, so the script stops.

```sh
bash -c 'set -eo pipefail; false | true; echo survived'
```

## Chapter 4: Environment & Scheduling

List the environment variables.

```sh
printenv
```

Read one variable.

```sh
echo "$HOME"
```

A plain shell variable: the child process does not see it.

```sh
PORT=8080; bash -c 'echo "child sees [$PORT]"'
```

After `export`, child processes see it.

```sh
export PORT=8080; bash -c 'echo "child sees [$PORT]"'
```

Show which program runs when you type a command (searched in PATH).

```sh
command -v python3
```

Add your own folder to the front of PATH (put it in `~/.bashrc` to keep it).

```sh
export PATH="$HOME/bin:$PATH"
```

Apply `~/.bashrc` changes to the current shell.

```sh
source ~/.bashrc
```

Copy the backup script into `/usr/local/bin` with mode 755.

```sh
sudo install -m 755 backup.sh /usr/local/bin/
```

Edit root's crontab. The line from the video runs the backup every day at 02:30: `30 2 * * * /usr/local/bin/backup.sh /etc /var/www >> /var/log/backup.log 2>&1`

```sh
sudo crontab -e
```

List root's crontab.

```sh
sudo crontab -l
```

Create the service unit of a systemd timer pair (then `backup.timer` the same way). See `files/etc/systemd/system/`.

```sh
sudo nano /etc/systemd/system/backup.service
```

Make systemd read new or changed unit files.

```sh
sudo systemctl daemon-reload
```

Enable the timer at boot and start it now.

```sh
sudo systemctl enable --now backup.timer
```

Show the next and the last run of the timer.

```sh
systemctl list-timers backup.timer
```

Check what an OnCalendar expression means before you trust it.

```sh
systemd-analyze calendar "*-*-* 02:30:00"
```

## Chapter 5: systemd in Depth

Set up the stand-in app: a system user `myapp`, its folder, the start script (see `files/opt/myapp/bin/myapp`), made executable.

```sh
sudo useradd --system --no-create-home --shell /usr/sbin/nologin myapp
sudo mkdir -p /opt/myapp/bin
sudo nano /opt/myapp/bin/myapp
sudo chmod +x /opt/myapp/bin/myapp
```

After creating `/etc/systemd/system/myapp.service` (see `files/`), make systemd read it.

```sh
sudo systemctl daemon-reload
```

Start the service now and at every boot (without `--now`, only at boot).

```sh
sudo systemctl enable --now myapp
```

State, main PID and the latest log lines.

```sh
systemctl status myapp
```

Test the safety net: kill it with signal 9; `Restart=on-failure` brings it back 5 seconds later.

```sh
sudo systemctl kill -s KILL myapp
```

This service's logs only. Add `--since "1 hour ago"`, `-p err` (errors and worse), `-f` (follow) or `-b` (current boot).

```sh
journalctl -u myapp
```

Trim the journal to a maximum size.

```sh
sudo journalctl --vacuum-size=500M
```

After fixing the cause of "Start request repeated too quickly", clear the counter so you can start it again.

```sh
sudo systemctl reset-failed myapp
```

Dry run of the logrotate config (see `files/etc/logrotate.d/myapp`): it changes nothing.

```sh
sudo logrotate -d /etc/logrotate.d/myapp
```

## Chapter 6: Disks & Storage

Space used and free on every mounted filesystem.

```sh
df -h
```

Total size of one folder.

```sh
du -sh /var
```

Rank the top-level folders by size, staying on this filesystem (`-x`).

```sh
sudo du -xh --max-depth=1 / 2>/dev/null | sort -h
```

Drill down one level at a time.

```sh
sudo du -xh --max-depth=1 /var/log 2>/dev/null | sort -h
```

Deleted files still held open by a process (they keep using space).

```sh
sudo lsof +L1
```

Empty a log file in place instead of deleting it while the app writes to it.

```sh
sudo truncate -s 0 /var/log/myapp/debug.log
```

Inode usage: inodes can run out while there is still free space.

```sh
df -i
```

Lab: a small disk image with only 64 inodes, filled up to show "No space left on device".

```sh
truncate -s 256M lab.img
sudo losetup -f --show lab.img          # prints e.g. /dev/loop2
sudo mkfs.ext4 -q -N 64 /dev/loop2
sudo mkdir -p /mnt/lab && sudo mount /dev/loop2 /mnt/lab
for i in $(seq 60); do sudo touch /mnt/lab/f$i || break; done
```

Disks, partitions and mount points as a tree.

```sh
lsblk
```

New empty data disk: create a filesystem (this erases the disk: check the name with lsblk first), make a mount point, mount it.

```sh
sudo mkfs.ext4 /dev/sdb
sudo mkdir -p /data
sudo mount /dev/sdb /data
```

Show what is mounted where.

```sh
findmnt /data
```

Get the UUID for `/etc/fstab`. The line from the video: `UUID=6f1c2b8e-3a4d-4e5f-9a1b-2c3d4e5f6a7b  /data  ext4  defaults,nofail  0  2`

```sh
sudo blkid /dev/sdb
```

After editing `/etc/fstab`, let systemd re-read it.

```sh
sudo systemctl daemon-reload
```

Check `/etc/fstab` for errors.

```sh
sudo findmnt --verify
```

Unmount, mount everything from fstab, and confirm it is back: a mistake shows up now, not at boot.

```sh
sudo umount /data && sudo mount -a && findmnt /data
```

LVM: turn a new disk into a physical volume...

```sh
sudo pvcreate /dev/sdc
```

...add it to the volume group...

```sh
sudo vgextend vgdata /dev/sdc
```

...and grow the logical volume and its filesystem (`-r`), online.

```sh
sudo lvextend -r -L +120M vgdata/lvdata
```

## Chapter 7: Networking from the Shell

Network interfaces and their addresses.

```sh
ip a
```

The routing table, with the default gateway.

```sh
ip route
```

What is listening: TCP, UDP, listening sockets, process, numeric ports. `127.0.0.1` means local only.

```sh
sudo ss -tulpn
```

Send 4 echo requests and show the round-trip time.

```sh
ping -c 4 1.1.1.1
```

HEAD request: response headers only, status code on the first line.

```sh
curl -I https://example.com
```

The whole conversation, TLS handshake and every header included.

```sh
curl -v
```

Ask DNS directly; print only the addresses.

```sh
dig +short example.com
```

What the system really resolves, `/etc/hosts` included.

```sh
getent hosts db01
```

ufw: deny incoming, allow outgoing, allow SSH first, then web ports, and only then enable.

```sh
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw allow OpenSSH
sudo ufw allow 80,443/tcp
sudo ufw enable
```

Show the policy and every rule.

```sh
sudo ufw status verbose
```

List the rules with numbers.

```sh
sudo ufw status numbered
```

Delete a rule by number (check the number right before; never delete the SSH rule).

```sh
sudo ufw delete 2
```

## Chapter 8: Performance & Troubleshooting

Load average over 1, 5 and 15 minutes.

```sh
uptime
```

Number of CPU cores, to compare with the load.

```sh
nproc
```

Live processes sorted by CPU; a high `wa` means waiting on disk.

```sh
top
```

Memory totals: read the `available` column, not `free`.

```sh
free -h
```

One line per second: `r` waiting to run, `b` blocked on I/O, `si`/`so` swapping. Ignore the first line.

```sh
vmstat 1
```

How busy each disk is (from the sysstat package).

```sh
iostat -xz 1
```

Find OOM killer messages in the kernel log, with readable times.

```sh
sudo dmesg -T | grep -i "out of memory"
```

Kernel messages from the journal.

```sh
journalctl -k
```

The service's own journal also records "killed by the OOM killer".

```sh
journalctl -u myapp
```

## Chapter 9: Hardening a Server

After adding `files/etc/ssh/sshd_config.d/00-hardening.conf`: check the sshd syntax.

```sh
sudo sshd -t
```

Print the merged config sshd will really use, and check the two settings.

```sh
sudo sshd -T | grep -Ei 'permitrootlogin|passwordauthentication'
```

Apply. Keep your session open and test a key login from a second terminal first.

```sh
sudo systemctl restart ssh
```

Edit a sudoers file safely (see `files/etc/sudoers.d/deploy`).

```sh
sudo visudo -f /etc/sudoers.d/deploy
```

Check the syntax of that sudoers file.

```sh
sudo visudo -cf /etc/sudoers.d/deploy
```

Show what unattended-upgrades would install, without doing it.

```sh
sudo unattended-upgrade --dry-run -v
```

Rate-limit SSH: deny an address that opens 6 or more connections in 30 seconds.

```sh
sudo ufw limit OpenSSH
```

Install fail2ban.

```sh
sudo apt install -y fail2ban
```

Read the current ban time of the sshd jail.

```sh
sudo fail2ban-client get sshd bantime
```

Restart fail2ban so it loads `files/etc/fail2ban/jail.local`.

```sh
sudo systemctl restart fail2ban
```

How many failures and banned addresses the sshd jail has right now.

```sh
sudo fail2ban-client status sshd
```

## Chapter 10: Mini Project: Automate a Server Setup

Without root, the script refuses to run and exits with 1.

```sh
bash setup.sh
```

Run the setup script (see `files/setup.sh`) as root. Run it twice: nothing breaks.

```sh
sudo bash setup.sh
```

Check the app is serving its page.

```sh
curl http://localhost:8080
```

Simulate a crash...

```sh
sudo systemctl stop myapp        # simulate a crash
```

...and after the next 5-minute mark, the health check log shows it restarted the app.

```sh
cat /var/log/healthcheck.log     # after the next 5-minute mark
```
