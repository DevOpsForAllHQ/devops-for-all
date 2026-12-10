# Linux for DevOps: The Essentials: cheat sheet

Every command shown in the video, in the order it appears, with a one-line explanation.
Watch the video for the full story and the real output.

## Chapter 1: Why Linux for DevOps

Install WSL (Linux on Windows). Run it in PowerShell as administrator.

```sh
wsl --install
```

## Chapter 2: The Terminal & the Shell

Anatomy of a command: the command `ls`, the option `-l` (long format) and the argument `/etc`.

```sh
ls -l /etc
```

A long option: list all files, hidden ones included.

```sh
ls --all
```

Short options can be combined: `-la` is `-l` plus `-a`.

```sh
ls -la
```

Open the manual page of `ls` (arrows scroll, `/` searches, `q` quits).

```sh
man ls
```

Print a quick summary of the options of `ls`.

```sh
ls --help
```

## Chapter 3: The Linux Filesystem

Print the folder you are in right now.

```sh
pwd
```

Go to a folder using an absolute path (it starts at `/`).

```sh
cd /var/log
```

List the files in the current folder.

```sh
ls
```

Go to your home folder (`~`).

```sh
cd ~
```

Go up one level (`..`).

```sh
cd ..
```

`cd` on its own also takes you home.

```sh
cd
```

Show all files, hidden ones (starting with a dot) included, with long details.

```sh
ls -la
```

## Chapter 4: Working with Files

Create a folder.

```sh
mkdir app
```

This fails: the parent folders do not exist yet.

```sh
mkdir app/config/prod
```

`-p` creates the whole path, parents included, and does not complain if it already exists.

```sh
mkdir -p app/config/prod
```

Create an empty file (or only update its timestamp if it already exists).

```sh
touch app/notes.txt
```

Create a config file to practise on.

```sh
touch app/app.conf
```

Copy a file: here, a backup before you edit it.

```sh
cp app/app.conf app/app.conf.bak
```

Copy a whole folder with everything inside (`-r` = recursive).

```sh
cp -r app app-backup
```

Move or rename a file.

```sh
mv app/notes.txt app/todo.txt
```

Delete a file. There is no recycle bin and no undo.

```sh
rm app/todo.txt
```

Delete a folder and everything inside it, without asking. Run `pwd` and read the path twice first.

```sh
rm -rf app-backup
```

Print a short file all at once.

```sh
cat /etc/hostname
```

Read a long file page by page (arrows scroll, `/` searches, `q` quits). System logs need `sudo`.

```sh
sudo less /var/log/syslog
```

Show the first 10 lines of a file.

```sh
head /etc/passwd
```

Show the last 10 lines of a file.

```sh
sudo tail /var/log/syslog
```

Choose how many lines with `-n`.

```sh
sudo tail -n 50 /var/log/syslog
```

Follow a log live: new lines appear as they are written. Ctrl+C stops it.

```sh
sudo tail -f /var/log/syslog
```

In a second terminal: write a message to the system log, to see `tail -f` pick it up.

```sh
logger "hello from dev"
```

No `/var/log/syslog` on your system? Follow the journal instead.

```sh
sudo journalctl -f
```

Edit a file with nano: Ctrl+O then Enter saves, Ctrl+X exits.

```sh
nano app/app.conf
```

Make a folder for the wildcard example.

```sh
mkdir backup
```

Create three empty log files.

```sh
touch access.log app.log error.log
```

Copy every file ending in `.log` with one wildcard (`*` = any characters).

```sh
cp *.log backup/
```

Check that all three files were copied.

```sh
ls backup
```

## Chapter 5: Users, Groups & Permissions

Show your user name.

```sh
whoami
```

Show your user ID, your main group and every group you belong to.

```sh
id
```

Create a tiny script (one line: `echo "Deploying..."`), see `files/deploy.sh`.

```sh
nano deploy.sh
```

Show the type, the permissions (user, group, others), the owner and the group of the file.

```sh
ls -l deploy.sh
```

`rwxr-xr-x`: the owner can do everything, group and others can read and run. For scripts and folders.

```sh
chmod 755 deploy.sh
```

`rw-r--r--`: the owner reads and writes, everyone else only reads. For normal files.

```sh
chmod 644 app/app.conf
```

`rw-------`: only the owner can read and write. For secrets (ssh-keygen already sets this for your key, chapter 9).

```sh
chmod 600 ~/.ssh/id_ed25519
```

Symbolic mode: add execute for the user (owner).

```sh
chmod u+x deploy.sh
```

Symbolic mode: remove write for the group and others.

```sh
chmod go-w app/app.conf.bak
```

Make `dev` the owner and `www-data` the group of the folder, recursively (`-R`), as root with `sudo`.

```sh
sudo chown -R dev:www-data app
```

## Chapter 6: Processes

List all processes, from every user, with user-friendly columns.

```sh
ps aux
```

Keep only the lines that mention bash (the grep itself shows up too).

```sh
ps aux | grep bash
```

Live view of processes, busiest first. `q` quits.

```sh
top
```

Refresh the package lists before installing htop.

```sh
sudo apt update
```

Install htop, a friendlier, colorful version of top.

```sh
sudo apt install htop
```

Start a harmless test process in the background; the shell prints its job number and PID.

```sh
sleep 300 &
```

Send SIGTERM (15) to a PID: ask the process to exit cleanly. Use the PID your shell printed.

```sh
kill 4821
```

Send SIGKILL (9) to a second test process: it cannot be caught or ignored. A last resort.

```sh
kill -9 4822
```

List your background jobs.

```sh
jobs
```

Bring job number 1 back to the foreground (Ctrl+Z pauses a foreground command).

```sh
fg %1
```

End job number 1.

```sh
kill %1
```

## Chapter 7: Installing Software

Refresh the list of available packages and versions (it does not upgrade anything).

```sh
sudo apt update
```

Install newer versions of the packages you already have.

```sh
sudo apt upgrade
```

Install a package (apt asks you to confirm).

```sh
sudo apt install nginx
```

`-y` answers yes automatically, for scripts.

```sh
sudo apt install -y nginx
```

Search the package lists (no sudo needed).

```sh
apt search nginx
```

Remove a package but keep its config files.

```sh
sudo apt remove nginx
```

Remove the package and its config files too (nginx keeps its config in `nginx-common`).

```sh
sudo apt purge nginx nginx-common
```

Red Hat, Rocky, Fedora only (not Ubuntu): install a package with dnf.

```sh
sudo dnf install nginx
```

dnf: upgrade installed packages.

```sh
sudo dnf upgrade
```

dnf: search for a package.

```sh
dnf search nginx
```

dnf: remove a package.

```sh
sudo dnf remove nginx
```

## Chapter 8: Services & Logs

Install nginx again (it was removed in chapter 7).

```sh
sudo apt install -y nginx
```

Is the service running, enabled at boot, which PID, latest log lines.

```sh
sudo systemctl status nginx
```

Start the service now.

```sh
sudo systemctl start nginx
```

Stop the service.

```sh
sudo systemctl stop nginx
```

Stop and start it again, for example after a config change.

```sh
sudo systemctl restart nginx
```

Start the service at every boot (start alone does not survive a reboot).

```sh
sudo systemctl enable nginx
```

Enable at boot and start now, in one step.

```sh
sudo systemctl enable --now nginx
```

Read the journal of one service only.

```sh
sudo journalctl -u nginx
```

Follow that journal live, like `tail -f`.

```sh
sudo journalctl -u nginx -f
```

Test the nginx config before you restart: if it fails, do not restart.

```sh
sudo nginx -t
```

nginx also writes plain text logs: `access.log` and `error.log`.

```sh
ls /var/log/nginx
```

## Chapter 9: Remote Servers with SSH

Practising on a VM or WSL? Install the SSH server first.

```sh
sudo apt install openssh-server
```

Then connect to the same machine.

```sh
ssh dev@localhost
```

Open a terminal on a remote server: user, `@`, address (port 22 by default). Compare the fingerprint before you type yes.

```sh
ssh dev@203.0.113.10
```

Create an Ed25519 key pair: `~/.ssh/id_ed25519` (private, never share it) and `~/.ssh/id_ed25519.pub` (public). Add a passphrase.

```sh
ssh-keygen -t ed25519
```

Put your public key in `~/.ssh/authorized_keys` on the server (on Windows, run it from WSL).

```sh
ssh-copy-id dev@203.0.113.10
```

Make a small file to upload.

```sh
touch notes.txt
```

Upload: local file first, then server, colon, destination path.

```sh
scp notes.txt dev@203.0.113.10:~/
```

Download: server and path first, then where to put it (`.` = this folder).

```sh
scp dev@203.0.113.10:~/app/app.conf .
```

Copy a whole folder with `-r`.

```sh
scp -r dev@203.0.113.10:~/app .
```

## Chapter 10: Mini Project: Your First Web Server

Step 1: connect to your server (on a VM or WSL, just open your terminal).

```sh
ssh dev@203.0.113.10
```

Step 2: refresh the package lists.

```sh
sudo apt update
```

If nginx is still installed from chapter 8, purge it first to really start fresh.

```sh
sudo apt purge nginx nginx-common
```

Step 3: install nginx (on Ubuntu it starts now and is enabled at boot).

```sh
sudo apt install -y nginx
```

Step 4: look for `active (running)`.

```sh
systemctl status nginx
```

Step 5: fetch the page from the server itself.

```sh
curl localhost
```

No curl? Install it.

```sh
sudo apt install curl
```

Step 6: edit the page (the folder belongs to root, so sudo). See `files/index.html`. Then run `curl localhost` again: no restart needed.

```sh
sudo nano /var/www/html/index.html
```

Step 7: watch requests arrive in the access log.

```sh
sudo tail -f /var/log/nginx/access.log
```

Or read the service journal when something goes wrong.

```sh
sudo journalctl -u nginx
```
