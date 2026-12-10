# Bash Scripting for DevOps: Zero to Real Automation: cheat sheet

Every command from the video, in the order it appears on screen. You type them as Sara, in `~/scripts` unless a line says otherwise (see the README for the lab). The scripts themselves are in `files/`.

Notes:
- From chapter 3 on, every new script is made executable off-screen: `chmod +x name.sh`.
- The video ran on 14 March 2026. Dates in your file names and logs will be today's.

## Opening

The six commands typed by hand three times a week, before the course turns them into scripts.

How full is the disk?
```sh
df -h /home
```

How much memory is free?
```sh
free -m
```

Back up the site into an archive.
```sh
tar -czf site.tar.gz site
```

Is the backup there?
```sh
ls -l ~/backups
```

How many server errors are in the web log?
```sh
grep -c ' 500 ' access.log
```

Is the site alive?
```sh
curl localhost:8080/health
```

## Chapter 1: Your First Script

A folder for your scripts.
```sh
mkdir scripts && cd scripts
```

Write the first script in nano.
```sh
nano hello.sh
```

Script: `hello.sh` (`files/hello.sh`).

A new file has no execute permission (`x`).
```sh
ls -l hello.sh
```

Run it: Permission denied.
```sh
./hello.sh
```

Make the script executable.
```sh
chmod +x hello.sh
```

Or give the script to Bash directly: no `x` needed.
```sh
bash hello.sh
```

On Ubuntu `sh` is dash, not Bash: don't run Bash scripts with `sh`.
```sh
ls -l /bin/sh
```

Without `./` the shell only searches the folders in PATH: command not found.
```sh
hello.sh
```

The folders the shell searches for commands.
```sh
echo $PATH
```

Put a copy, without the extension, in your own `~/bin`.
```sh
mkdir -p ~/bin && cp hello.sh ~/bin/hello
```

Reload the login settings: Ubuntu adds `~/bin` to PATH when it exists.
```sh
source ~/.profile
```

Now it runs like any command.
```sh
hello
```

## Chapter 2: Variables and Quoting

No spaces around `=`: Bash reads `name` as a command.
```sh
name = Sara
```

Create a variable.
```sh
name="Sara"
```

Use it with `$`.
```sh
echo $name
```

Double quotes: variables are replaced.
```sh
echo "Hello, $name"
```

Single quotes: everything stays exactly as written.
```sh
echo 'Hello, $name'
```

Empty: Bash looks for a variable called `name_backup`.
```sh
echo "$name_backup"
```

Braces mark where the name ends.
```sh
echo "${name}_backup"
```

Command substitution: store a command's output in a variable.
```sh
today=$(date +%F)
```

Use it.
```sh
echo "Backup of $today"
```

A file name with a space in it.
```sh
touch "team notes.txt"
```

Store that name in a variable.
```sh
file="team notes.txt"
```

Unquoted, the variable splits into two words: two wrong file names.
```sh
ls -l $file
```

Quoted, it stays one name. Quote your variables.
```sh
ls -l "$file"
```

Script: `showenv.sh` (`files/showenv.sh`).

Make the script executable.
```sh
chmod +x showenv.sh
```

A plain shell variable...
```sh
APP_ENV=staging
```

...is not seen by the script (a child program).
```sh
./showenv.sh
```

Export it: from now on it is copied to child programs.
```sh
export APP_ENV
```

Exported variables are in the environment.
```sh
env | grep APP_ENV
```

Set a variable for one command only.
```sh
APP_ENV=production ./showenv.sh
```

Variables every shell already has.
```sh
echo "$USER lives in $HOME"
```

A constant: it cannot be changed.
```sh
readonly MAX_TRIES=3
```

Trying to change it fails.
```sh
MAX_TRIES=5
```

## Chapter 3: Input and Exit Codes

Script: `greet.sh` (this version: `files/greet.v1.sh`).

Run a script with two arguments: `$1`, `$2`, and `$#` counts them.
```sh
./greet.sh Max Lina
```

Quotes keep "Max and Lina" as one argument.
```sh
./greet.sh "Max and Lina" Sara
```

Script: `ask.sh` (`files/ask.sh`).

`read -r -p` asks a question and stores the answer.
```sh
./ask.sh
```

A command that works...
```sh
ls ~/site
```

Print the exit status of the last command: 0 means success, anything else is an error.
```sh
echo $?
```

...and one that fails.
```sh
ls ~/nothing
```

`&&`: run the second command only if the first one succeeded.
```sh
mkdir -p ~/backups && echo "backups folder is ready"
```

`||`: run the second command only if the first one failed.
```sh
cd ~/nothing || echo "could not go there"
```

Script: `greet.sh` (`files/greet.sh`).

No argument: the script prints its usage line and exits with 1.
```sh
./greet.sh
```

With an argument it works.
```sh
./greet.sh Lina
```

The usage line still shows: error messages go to stderr, not to the file.
```sh
./greet.sh > out.txt
```

The file is empty: 0 bytes.
```sh
wc -c out.txt
```

## Chapter 4: Decisions

Script: `check.sh` (`files/check.sh`).

A folder...
```sh
./check.sh ~/site
```

...a file...
```sh
./check.sh ~/site/menu.txt
```

...and neither.
```sh
./check.sh ~/site/prices.txt
```

With `sh` (dash), `[[` does not exist: the script gives a wrong answer.
```sh
sh check.sh ~/site
```

`test` is the old command behind the tests.
```sh
test -d ~/site && echo "site found"
```

`[` is the same command, with a closing `]`.
```sh
[ -f ~/site/menu.txt ] && echo "menu found"
```

What are they? `test` and `[` are builtins, `[[` is a Bash keyword.
```sh
type test [ [[
```

Single brackets split an unquoted variable: an error.
```sh
[ -f $file ] && echo "found"
```

Double brackets don't split: `[[ ]]` is safer.
```sh
[[ -f $file ]] && echo "found"
```

Compare text.
```sh
[[ "$USER" = "sara" ]] && echo "hello Sara"
```

`-z`: is the text empty?
```sh
[[ -z "$answer" ]] && echo "answer is empty"
```

Compare numbers with `-lt`, `-gt`, `-eq`...
```sh
[[ 5 -lt 10 ]] && echo "five is less"
```

Careful: inside `[[ ]]`, `<` compares text, so "10" sorts before "9".
```sh
[[ 10 < 9 ]] && echo "ten is less than nine?"
```

For numbers, use `(( ))`.
```sh
(( 10 < 9 )) || echo "no, it is not"
```

Script: `diskwarn.sh` (`files/diskwarn.sh`).

Under 75: OK.
```sh
./diskwarn.sh 42
```

75 or more: WARNING.
```sh
./diskwarn.sh 80
```

90 or more: CRITICAL.
```sh
./diskwarn.sh 95
```

Not a whole number: the usage line.
```sh
./diskwarn.sh abc
```

Combine tests with `&&` and `!` inside `[[ ]]`.
```sh
[[ -d ~/site && ! -e ~/site/prices.txt ]] && echo "no prices"
```

Script: `envinfo.sh` (`files/envinfo.sh`).

`case` picks the first matching pattern.
```sh
./envinfo.sh prod
```

Another environment.
```sh
./envinfo.sh staging
```

`dev*` matches anything that starts with dev.
```sh
./envinfo.sh developer
```

`*` catches everything else.
```sh
./envinfo.sh banana
```

## Chapter 5: Loops

A `for` loop over a list of words.
```sh
for name in Sara Max Lina; do echo "Hello, $name"; done
```

Script: `greetall.sh` (`files/greetall.sh`).

`"$@"` loops over every argument, each one kept whole.
```sh
./greetall.sh Max "Lina and Sara"
```

Loop over files with a pattern (globbing).
```sh
for item in ~/site/*; do ./check.sh "$item"; done
```

No match: the loop runs once, with the pattern itself.
```sh
for f in ~/site/*.pdf; do echo "Found: $f"; done
```

With `nullglob`, a pattern without matches becomes nothing.
```sh
shopt -s nullglob
```

Switch it off again.
```sh
shopt -u nullglob
```

A brace range.
```sh
echo {1..5}
```

Loop a number of times.
```sh
for i in {1..3}; do echo "attempt $i"; done
```

The C-style `for` loop.
```sh
for ((i = 1; i <= 3; i++)); do echo "web-$i"; done
```

Script: `wait.sh` (`files/wait.sh`).

A `while` loop that waits for a file, three tries at most.
```sh
./wait.sh
```

Create the file it waits for...
```sh
touch /tmp/ready
```

A small file: one server and its IP per line (`files/servers.txt`).
```sh
cat servers.txt
```

Wrong way: `for` over `$(cat ...)` splits on every space.
```sh
for line in $(cat servers.txt); do echo "Server: $line"; done
```

Script: `readlines.sh` (`files/readlines.sh`).

Right way: `while IFS= read -r line`, one whole line at a time.
```sh
./readlines.sh
```

`read` can also split each line into fields.
```sh
while read -r name ip; do echo "$name -> $ip"; done < servers.txt
```

Script: `scan.sh` (`files/scan.sh`).

`continue` skips an item, `break` stops the loop.
```sh
./scan.sh
```

## Chapter 6: Functions

Script: `fn-greet.sh` (`files/fn-greet.sh`).

A first function, called twice with arguments.
```sh
./fn-greet.sh
```

Script: `fn-local.sh` (`files/fn-local.sh`).

`local` keeps a variable inside the function.
```sh
./fn-local.sh
```

Script: `fn-return.sh` (`files/fn-return.sh`).

A function's status (for `if`) and its output (with `$( )`) are two different things.
```sh
./fn-return.sh
```

Script: `lib.sh` (`files/lib.sh`).

Load a library of functions into the current shell.
```sh
source lib.sh
```

Use one of its functions.
```sh
log "hello from the terminal"
```

Script: `uselib.sh` (`files/uselib.sh`).

A script that sources the library: `die` stops it with an error.
```sh
./uselib.sh
```

Its exit status is 1.
```sh
echo $?
```

## Chapter 7: Pipes, Redirects and Text Tools

The folder of the web log.
```sh
cd /var/log/coffee
```

The first lines of the log.
```sh
head -n 3 access.log
```

Count the lines.
```sh
wc -l access.log
```

`>` sends the output into a file (and replaces it).
```sh
ls ~/site > ~/list.txt
```

What is in the file.
```sh
cat ~/list.txt
```

`>>` adds to the end of the file.
```sh
echo "checked by Sara" >> ~/list.txt
```

The last two lines.
```sh
tail -n 2 ~/list.txt
```

`>` only redirects stdout: the error still shows on screen.
```sh
ls ~/site/menu.txt ~/nothing > ~/list.txt
```

`2>` sends stderr to its own file.
```sh
ls ~/site/menu.txt ~/nothing > ~/list.txt 2> ~/errors.txt
```

The error is in there.
```sh
cat ~/errors.txt
```

`2>&1`: stderr goes where stdout goes, both into one file.
```sh
ls ~/site/menu.txt ~/nothing > ~/all.txt 2>&1
```

Both are in the file.
```sh
cat ~/all.txt
```

Throw errors away into `/dev/null`.
```sh
ls ~/nothing 2> /dev/null
```

Lines that contain " 500 ": the server errors.
```sh
grep ' 500 ' access.log
```

`-c` counts the matching lines.
```sh
grep -c ' 404 ' access.log
```

`-i` ignores upper and lower case.
```sh
grep -ci 'LOGO' access.log
```

`-v` keeps the lines that do NOT match; the pipe sends them to `wc -l`.
```sh
grep -v ' 200 ' access.log | wc -l
```

`-E`: a pattern with alternatives.
```sh
grep -cE ' (404|500) ' access.log
```

`cut` takes one field: here the IP address.
```sh
cut -d' ' -f1 access.log | head -n 4
```

Sort, then `uniq -c` counts each IP.
```sh
cut -d' ' -f1 access.log | sort | uniq -c
```

The top five visitors: sort the counts, biggest first.
```sh
cut -d' ' -f1 access.log | sort | uniq -c | sort -rn | head -n 5
```

`awk` prints chosen fields: the IP and the status code.
```sh
awk '{print $1, $9}' access.log | head -n 3
```

Only the lines where field 9 is 404: print the path.
```sh
awk '$9 == 404 {print $7}' access.log
```

Add up a field: the bytes sent.
```sh
awk '{sum += $10} END {print sum}' access.log
```

`sed` prints a changed copy...
```sh
sed 's/18:00/19:00/' ~/site/hours.txt
```

...the file itself is unchanged.
```sh
cat ~/site/hours.txt
```

`sed -i` changes the file in place.
```sh
sed -i 's/18:00/19:00/' ~/site/hours.txt
```

Back to the scripts folder.
```sh
cd ~/scripts
```

Script: `report.sh` (`files/report.sh`).

A report script with a here-document and the top-five pipeline.
```sh
./report.sh
```

Save the report to a file.
```sh
./report.sh > ~/report.txt
```

## Chapter 8: Arrays, Expansion and Arithmetic

Script: `arr.sh` (`files/arr.sh`).

An indexed array: items, count, append, slice, loop.
```sh
./arr.sh
```

Script: `ports.sh` (`files/ports.sh`).

An associative array: look things up by name.
```sh
./ports.sh
```

A path to take apart.
```sh
path="/home/sara/backups/site-2026-03-14.tar.gz"
```

`##*/`: remove everything up to the last `/`, the file name is left.
```sh
echo "${path##*/}"
```

`%/*`: remove the last `/` and what follows, the folder is left.
```sh
echo "${path%/*}"
```

`%.tar.gz`: remove the extension.
```sh
echo "${path%.tar.gz}"
```

`#`: the length.
```sh
echo "${#path}"
```

`/site/shop`: replace text.
```sh
echo "${path/site/shop}"
```

`^^`: upper case.
```sh
echo "${USER^^}"
```

`:-`: a default value when the variable is empty or unset.
```sh
echo "Region: ${REGION:-eu-west}"
```

Script: `need.sh` (`files/need.sh`).

`${1:?...}`: a required argument, or stop with a message.
```sh
./need.sh
```

With the argument, and the default for KEEP.
```sh
./need.sh ~/site
```

Override the default for one run.
```sh
KEEP=3 ./need.sh ~/site
```

Arithmetic with `$(( ))`.
```sh
echo $(( 7 * 6 ))
```

Integers only: 10 / 4 is 2.
```sh
echo $(( 10 / 4 ))
```

The remainder.
```sh
echo $(( 10 % 4 ))
```

For decimals, use `awk`.
```sh
awk 'BEGIN {print 10 / 4}'
```

Two numbers...
```sh
used=37 total=50
```

...and a percentage: multiply first, then divide.
```sh
echo "$(( used * 100 / total ))%"
```

A leading 0 means octal: 08 is an error.
```sh
echo $(( 08 + 1 ))
```

`10#` forces base 10.
```sh
echo $(( 10#08 + 1 ))
```

## Chapter 9: Scripts That Don't Break

Script: `cleanup.sh` (this version: `files/cleanup-v1.sh`).

A file that must survive.
```sh
touch keep-me.tmp
```

The `cd` fails, the script goes on in the wrong folder and deletes the file.
```sh
./cleanup.sh
```

And it even reports success.
```sh
echo $?
```

The file is gone.
```sh
ls keep-me.tmp
```

Keep the first version for ShellCheck, later.
```sh
cp cleanup.sh cleanup-v1.sh
```

Script: `cleanup.sh` (`files/cleanup.sh`).

Script: `typo.sh` (this version: `files/typo.v1.sh`).

A typo in a variable name: Bash quietly uses an empty value.
```sh
./typo.sh
```

Script: `typo.sh` (`files/typo.sh`).

Script: `errors.sh` (this version: `files/errors.v1.sh`).

A failed `grep` inside a pipeline: the script still prints 0.
```sh
./errors.sh
```

Script: `errors.sh` (this version: `files/errors.v2.sh`).

Script: `errors.sh` (`files/errors.sh`).

Script: `tmpdemo.sh` (`files/tmpdemo.sh`).

`mktemp -d` makes a temporary folder; `trap ... EXIT` removes it, even after an error.
```sh
./tmpdemo.sh
```

`bash -x` traces every command as it runs.
```sh
bash -x ./diskwarn.sh 80
```

ShellCheck finds the bug of the first `cleanup.sh`: a `cd` without a check.
```sh
shellcheck cleanup-v1.sh
```

## Chapter 10: Real Script: Backup

Script: `backup.sh` (this version: `files/backup.v1.sh`).

Version 1: archive a folder into `~/backups`, with the date in the name.
```sh
./backup.sh ~/site
```

`tar -tzf` lists what is inside the archive. Use today's date in the name.
```sh
tar -tzf ~/backups/site-2026-03-14.tar.gz
```

Let others enter and read your home folder (Ubuntu creates it with mode 750).
```sh
chmod o+rx ~
```

Max runs it with a wrong folder: tar fails but leaves an empty archive behind.
```sh
/home/sara/scripts/backup.sh site
```

The broken archive.
```sh
ls -l ~/backups
```

Script: `backup.sh` (this version: `files/backup.v2.sh`).

Version 2 checks its arguments: no argument, the usage line.
```sh
./backup.sh
```

Exit status 2: a usage error.
```sh
echo $?
```

Not a folder: a clear error.
```sh
./backup.sh ~/sight
```

Script: `backup.sh` (`files/backup.sh`).

Five empty files with older dates, to test the rotation.
```sh
touch ~/backups/site-2026-03-{09..13}.tar.gz
```

The backups folder.
```sh
ls ~/backups
```

Version 3 has a dry run (`-n`): it only says what it would do.
```sh
./backup.sh -n ~/site
```

Keep only three.
```sh
KEEP=3 ./backup.sh ~/site
```

Add both stdout and stderr to a log file.
```sh
./backup.sh ~/site >> ~/backup.log 2>&1
```

The log.
```sh
cat ~/backup.log
```

## Chapter 11: Real Script: Health Check

Disk usage of a file system, in a fixed format (`-P`).
```sh
df -P /home
```

Only the percentage, with `awk`.
```sh
df -P /home | awk 'NR==2 {print $5}'
```

Without the `%` sign, with `tr`: a number for `(( ))`.
```sh
df -P /home | awk 'NR==2 {print $5}' | tr -d '%'
```

Script: `health.sh` (this version: `files/health.v1.sh`).

Version 1 of the health check: the disk.
```sh
./health.sh
```

A limit of 0 always fails: the FAIL line.
```sh
DISK_MAX=0 ./health.sh
```

Exit status 1 when a check fails.
```sh
echo $?
```

Memory, in megabytes.
```sh
free -m
```

The load averages.
```sh
cat /proc/loadavg
```

The number of CPU cores.
```sh
nproc
```

Is the process running?
```sh
pgrep -af coffee_api
```

Only the HTTP status code of a URL.
```sh
curl -s -o /dev/null -w '%{http_code}\n' localhost:8080/health
```

Script: `health.sh` (`files/health.sh`).

Point it at a broken URL: one check fails.
```sh
URL=localhost:8080/api/broken ./health.sh
```

Use it as a gate: deploy only when every check passes.
```sh
./health.sh > /dev/null && echo "safe to deploy"
```

## Chapter 12: APIs and JSON

Ask the API: the answer is JSON.
```sh
curl -s http://localhost:8080/health
```

`jq '.'` prints it neatly.
```sh
curl -s http://localhost:8080/health | jq '.'
```

A longer answer, on one line.
```sh
curl -s http://localhost:8080/api/status
```

Save it to a file.
```sh
curl -s http://localhost:8080/api/status > status.json
```

grep on JSON is fragile...
```sh
grep -o '"state":"[a-z]*"' status.json
```

...jq reads it properly: one field.
```sh
jq '.status' status.json
```

`-r`: raw text, without the quotes.
```sh
jq -r '.status' status.json
```

The first item of a list.
```sh
jq '.services[0]' status.json
```

One field of every item.
```sh
jq -r '.services[].name' status.json
```

How many items.
```sh
jq '.services | length' status.json
```

`select()` keeps only the items that match: the services that are down.
```sh
jq -r '.services[] | select(.state == "down") | .name' status.json
```

Script: `apicheck.sh` (`files/apicheck.sh`).

A script that exits 1 when a service is down.
```sh
./apicheck.sh
```

Print the exit status of the last command.
```sh
echo $?
```

A server error...
```sh
curl -s http://localhost:8080/api/broken
```

`-f` turns HTTP errors into a failure (exit 22); `-sS` stays quiet but shows errors.
```sh
curl -fsS http://localhost:8080/api/broken
```

`--max-time` so a dead server never hangs your script; nothing listens here: exit 7.
```sh
curl -fsS --max-time 5 http://localhost:9999/health
```

Script: `notify.sh` (this version: `files/notify.v1.sh`).

Send a message with a POST request.
```sh
./notify.sh "backup finished"
```

Quotes inside the text break JSON made by hand.
```sh
./notify.sh 'disk "root" is full'
```

`jq -n --arg` builds the JSON safely.
```sh
jq -n --arg text 'disk "root" is full' '{text: $text}'
```

Script: `notify.sh` (`files/notify.sh`).

## Chapter 13: Scheduling

Edit your crontab: one line per job, five time fields and a command (`files/sara.cron`).
```sh
crontab -e
```

Show your crontab.
```sh
crontab -l
```

Cron's small environment, simulated: `~/bin` is not in its PATH.
```sh
env -i PATH=/usr/bin:/bin HOME="$HOME" sh -c 'hello'
```

Full paths always work.
```sh
env -i PATH=/usr/bin:/bin HOME="$HOME" sh -c '~/bin/hello'
```

`flock -n`: if the last run still holds the lock, skip this run.
```sh
flock -n ~/backup.lock ~/scripts/backup.sh ~/site
```

A line for `crontab -e`, not a command: the nightly backup, with the lock and a log.
```sh
0 2 * * * flock -n ~/backup.lock ~/scripts/backup.sh ~/site >> ~/backup.log 2>&1
```

Unit file: `backup.service`: what to run (`files/backup.service`).

Unit file: `backup.timer`: when to run it (`files/backup.timer`).

When does a systemd timer calendar fire?
```sh
systemd-analyze calendar "*-*-* 02:00:00"
```

On a real server (systemd does not run in the lab): copy both files to `/etc/systemd/system/`, then enable and start the timer.
```sh
sudo systemctl enable --now backup.timer
```

List the timers and their next run (real server only).
```sh
systemctl list-timers
```

## Wrapping Up

Script: `template.sh` (`files/template.sh`).

The template without an argument: the usage line.
```sh
./template.sh
```

With an argument.
```sh
./template.sh demo
```

ShellCheck has nothing to say.
```sh
shellcheck template.sh
```
