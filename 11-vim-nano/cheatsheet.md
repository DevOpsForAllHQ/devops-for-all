# Vim & nano for DevOps: Never Get Stuck Again: cheat sheet

Every shell command and every key from the video, by chapter, exactly as on screen.

How to read the key blocks (`text`): each line is one key or one piece of typed text, pressed in that order.
`<Escape>` = Esc, `<Enter>` = Enter, `<C-x>` = Ctrl+X, `<M-u>` = Alt+U, `<Up>` `<Down>` = arrow keys,
`<End>` = End, `<BSpace>` = Backspace, `<paste>` / `<bpaste>` = paste from your terminal (without / with
bracketed paste). Anything else is typed exactly as shown, spaces included (`:q!` is the four keys `:` `q` `!`).
Shell commands are in `sh` blocks.

The video works in the home folder of `sara` (`~`) and in the team's git repo `~/ops`. The example files are in
[`files/`](files/).

## Opening

Install both editors on Ubuntu (in a container you may already be root: then leave out sudo).

```sh
sudo apt update && sudo apt install vim nano
```

Show the staged change in the team's config repo `~/ops` (short format).

```sh
git status --short
```

Commit without -m: git opens the system editor, which is Vim on the lab server.

```sh
git commit
```

Typed in Normal mode, the letters run as Vim commands: only "rt" ends up as text.

```text
fix port
```

Ctrl+C does not quit Vim: it only shows a hint.

```text
<C-c>
```

The way out: Esc (back to Normal mode), :q! (quit and throw changes away), Enter. git cancels the empty commit.

```text
<Escape>
:q!
<Enter>
```

## Chapter 1: nano: The Quick Fix

Show the nano version (GNU nano 7.2).

```sh
nano --version | head -n 1
```

Open a file in nano: no modes, just type. The shortcuts are at the bottom (^ = Ctrl, M- = Alt).

```sh
nano app.env
```

Ctrl+G: the help screen (Ctrl+X closes it).

```text
<C-g>
```

Arrow keys move; End jumps to the end of the line.

```text
<Down>
<Down>
<End>
```

Backspace four times and type the new value: info becomes debug.

```text
<BSpace>
<BSpace>
<BSpace>
<BSpace>
debug
```

Ctrl+O = Write Out (save): nano asks for the file name.

```text
<C-o>
```

Enter keeps the name: [ Wrote 4 lines ].

```text
<Enter>
```

Ctrl+W = Where Is (search).

```text
<C-w>
```

Type the search word and press Enter: the cursor jumps to it.

```text
DB_HOST
<Enter>
```

Ctrl+K cuts the whole line.

```text
<C-k>
```

Move up three lines and paste it with Ctrl+U.

```text
<Up>
<Up>
<Up>
<C-u>
```

Alt+U undoes the paste.

```text
<M-u>
```

Ctrl+_ (Ctrl+Shift+-) = go to line.

```text
<C-_>
```

Type the line number and press Enter.

```text
1
<Enter>
```

Alt+N turns line numbers on (nano -l file starts with them).

```text
<M-n>
```

Type a new first line.

```text
# shop settings
<Enter>
```

Ctrl+X = exit: nano asks "Save modified buffer?".

```text
<C-x>
```

Y = save (N = discard, Ctrl+C = cancel) ...

```text
y
```

Check the saved file on disk.

```sh
cat app.env
```

Open a root-owned file as a normal user: nano warns that it is unwritable.

```sh
nano /etc/webapp/site.conf
```

Open it as root with sudo (change only what you came for).

```sh
sudo nano /etc/webapp/site.conf
```

## Chapter 2: Vim: Modes and Getting Out

Show the Vim version (VIM 9.1).

```sh
vim --version | head -n 1
```

Find out what vi really is on this server: vim.basic.

```sh
readlink -f "$(command -v vi)"
```

Open a file in Vim: it starts in Normal mode, where keys are commands.

```sh
vim web.conf
```

i = Insert mode: now you can type text (-- INSERT -- at the bottom).

```text
i
```

In Insert mode, the arrow keys move and the text you type goes into the file.

```text
<Down>
<Down>
<Down>
<Down>
<Down>
    # reviewed by Sara
```

Esc = back to Normal mode. In doubt? Esc.

```text
<Escape>
```

:q = quit. With unsaved changes Vim refuses: E37: No write since last change.

```text
:q
<Enter>
```

:w = write (save).

```text
:w
<Enter>
```

dd deletes a line (here by mistake).

```text
dd
```

:q! = quit and throw the changes away.

```text
:q!
<Enter>
```

Open a root-owned file as a normal user: Vim shows [readonly].

```sh
vim /etc/webapp/site.conf
```

Changing it gives the warning W10: Changing a readonly file.

```text
x
```

:w! still fails: E212: Can't open file for writing. ! can't give you permissions.

```text
:w!
<Enter>
```

Insert mode, End, and a note at the end of the line. Then the connection drops (simulated in the video with a hang-up signal).

```text
i
<End>
, TODO: check the port
```

R = recover the changes from the swap file.

```text
R
```

Enter to continue.

```text
<Enter>
```

D = delete the swap file (only when no other session is editing the file).

```text
D
```

List all files, hidden ones too: no swap file is left.

```sh
ls -a
```

Back in the team repo: the commit, done right.

```sh
git commit
```

Type the commit message.

```text
Fix proxy port
```

Esc, :wq, Enter: save and quit, and git makes the commit.

```text
<Escape>
:wq
<Enter>
```

## Chapter 3: Moving Around

Open a clean practice copy of web.conf.

```sh
vim web.conf
```

:set number shows line numbers; gg goes to the first line.

```text
:set number
<Enter>
gg
```

h j k l = left, down, up, right (the arrow keys work too).

```text
j
j
j
l
l
l
l
```

w = next word.

```text
w
```

b = back a word.

```text
b
```

e = end of the word.

```text
e
```

0 = start of the line.

```text
0
```

^ = first non-blank character of the line.

```text
^
```

$ = end of the line.

```text
$
```

G = last line.

```text
G
```

gg = first line.

```text
gg
```

:9 Enter = go to line 9.

```text
:9
<Enter>
```

A count first: 5k = 5 lines up.

```text
5k
```

/word Enter = search forward (?word searches backwards).

```text
/location
<Enter>
```

n = next match.

```text
n
```

N = previous match.

```text
N
```

$ to the end of the line (on the {), then % jumps to the matching bracket.

```text
$
%
```

* searches for the word under the cursor.

```text
gg
w
*
```

## Chapter 4: Editing Like You Mean It

Go to line 3, on the second word.

```text
gg
:3
<Enter>
w
```

x = delete the character under the cursor.

```text
x
```

u = undo.

```text
u
```

dd = delete the line.

```text
dd
```

Ctrl+R = redo.

```text
<C-r>
```

Undo, then yy = yank (copy) the line and p = put it below (P = above).

```text
u
yy
p
```

Undo, then o = open a new line below (O = above), type, Esc.

```text
u
o
    listen 443;
<Escape>
```

A = type at the end of the line (I = at the start).

```text
A
 # https
<Escape>
```

Verb + motion: cw = change word. Type the new word, Esc.

```text
^
w
cw
8443
<Escape>
```

ciw = change the whole word the cursor is in, even from its middle.

```text
j
0
w
w
l
l
ciw
store
<Escape>
```

D = delete to the end of the line (same as d$).

```text
j
0
w
w
D
```

u five times: back to the clean file.

```text
u
u
u
u
u
```

Search for proxy, then 3dd = delete 3 lines.

```text
/proxy
<Enter>
3dd
```

Go to line 8, >> = indent the line (<< = unindent).

```text
:8
<Enter>
>>
```

j to the next line, . = repeat the last change.

```text
j
.
```

Undo twice, then V = Visual line mode; j j selects 3 lines (v selects characters).

```text
u
u
gg
j
V
j
j
```

> = indent the selection.

```text
>
```

Undo, go to line 4, J = join the next line onto this one.

```text
u
:4
<Enter>
J
```

Undo, go to line 7, Ctrl+V = block (rectangle) selection over 3 lines.

```text
u
:7
<Enter>
<C-v>
j
j
```

I, type "# ", Esc: the 3 lines are commented out.

```text
I
# 
<Escape>
```

## Chapter 5: Real DevOps Edits

Open web.conf for the find-and-replace lesson.

```sh
vim web.conf
```

:%s/old/new/g = substitute on every line (%), every match in the line (g).

```text
:%s/shop/store/g
<Enter>
```

u undoes the whole substitution.

```text
u
```

Add c to confirm each match.

```text
:%s/shop/store/gc
<Enter>
```

y = yes, replace this one (n = no, a = all, q = quit).

```text
y
```

n = skip this one.

```text
n
```

Open app.yaml (line 5 is indented with a tab: YAML needs spaces).

```sh
vim app.yaml
```

:set list shows tabs as ^I and line ends as $.

```text
:set list
<Enter>
```

Spaces instead of tabs, 2 per level, then :retab converts the tab already in the file.

```text
:set expandtab tabstop=2 shiftwidth=2
<Enter>
:retab
<Enter>
```

Open a new YAML file to paste into.

```sh
vim pod.yaml
```

i and a paste without bracketed paste: auto-indent adds extra spaces to every line.

```text
i
<paste>
```

The same paste with bracketed paste (a terminal that supports it): the text arrives as it was.

```text
i
<bpaste>
```

:set paste first, then i and paste: the text arrives as it was, even without bracketed paste.

```text
:set paste
<Enter>
i
<paste>
```

sudoedit: edit a copy of a root-owned file as yourself, in your editor.

```sh
sudoedit /etc/webapp/site.conf
```

Change the port with :s, then :wq: sudoedit copies the file back as root.

```text
:%s/listen 80;/listen 8080;/
<Enter>
:wq
<Enter>
```

The real file changed.

```sh
cat /etc/webapp/site.conf
```

Open the root-owned file in Vim as a normal user.

```sh
vim /etc/webapp/site.conf
```

Change it, then :w !sudo tee % writes the buffer through sudo (% = this file's name). A trick: sudoedit is the clean way.

```text
:%s/8080/80/
<Enter>
:w !sudo tee %
<Enter>
```

Vim sees the file changed on disk: L = load it again.

```text
L
```

Change the system's default editor (shown in the video, not run).

```sh
sudo update-alternatives --config editor
```

Create a sudo rule safely: visudo checks the syntax before it saves.

```sh
sudo visudo -f /etc/sudoers.d/deploy
```

Type a rule that allows one exact command, with the : after NOPASSWD missing on purpose.

```text
i
max ALL=(ALL) NOPASSWD /usr/bin/systemctl restart webapp
<Escape>
```

:wq: visudo finds the syntax error, shows where, and asks What now?

```text
:wq
<Enter>
```

e = edit again (x = discard, Q = save anyway: never).

```text
e
<Enter>
```

Fix the line with :s (add the colon), then :wq.

```text
:s/NOPASSWD /NOPASSWD: /
<Enter>
:wq
<Enter>
```

visudo -c checks all sudo files.

```sh
sudo visudo -c
```

Give the new file the mode the check asks for (0440).

```sh
sudo chmod 0440 /etc/sudoers.d/deploy
```

Edit your crontab: the first time, it asks you to choose an editor.

```sh
crontab -e
```

2 + Enter picks /usr/bin/vim.basic (1 is nano, the easiest).

```text
2
<Enter>
```

G to the last line, o for a new line, the job (every day at 02:00), Esc.

```text
G
o
0 2 * * * /home/sara/backup.sh
<Escape>
```

crontab -l lists it: the last line is the new job.

```sh
crontab -l | tail -n 1
```

Where that first choice is saved.

```sh
cat ~/.selected_editor
```

Ask git which editor it will open.

```sh
git -C ~/ops var GIT_EDITOR
```

The system's editor alternatives: editor points to vim.basic here; nano has the highest priority.

```sh
update-alternatives --query editor | grep -E 'Val|Alt|Pri'
```

Set VISUAL and EDITOR for this shell: most tools use them.

```sh
export EDITOR=nano VISUAL=nano
```

:q = quit without changes.

```text
:q
<Enter>
```

Set the editor on sudo's command line (only if your sudo rule allows it).

```sh
sudo EDITOR=nano visudo -f /etc/sudoers.d/deploy
```

Ctrl+X leaves nano.

```text
<C-x>
```

Make your choice permanent in ~/.bashrc.

```sh
echo 'export EDITOR=vim VISUAL=vim' >> ~/.bashrc
```

Load it now (or open a new shell) and check.

```sh
source ~/.bashrc && echo $EDITOR
```

select-editor: pick your editor from a menu.

```sh
select-editor
```

## Chapter 6: Traps and Rescue

Clear the screen.

```sh
clear
```

Trap 1: Ctrl+S stops the terminal's output (it looks frozen).

```text
<C-s>
```

Whatever you type now does not show.

```text
echo hello
<Enter>
```

Ctrl+Q starts the output again: the typed command runs.

```text
<C-q>
```

In nano, Ctrl+S is different ...

```sh
nano notes.txt
```

Type a line.

```text
backup checked
```

Open web.conf in Vim.

```sh
vim web.conf
```

Trap 2: Caps Lock. J (capital) joins lines: the empty line is gone.

```text
J
```

u undoes the damage.

```text
u
```

Trap 3: q + a letter starts recording a macro (recording @w).

```text
qw
```

q stops recording.

```text
q
```

Ctrl+C shows the hint: :qa (clean) or :qa! (throw unsaved changes away).

```text
<C-c>
```

Trap 4: Ctrl+Z is not undo: it stops Vim and puts it in the background.

```text
<C-z>
```

fg brings Vim back.

```sh
fg
```

Trap 5: a script saved on Windows fails: cannot execute: required file not found.

```sh
chmod +x backup.sh && ./backup.sh
```

cat -A shows ^M (carriage return) at each line end: Windows line endings.

```sh
cat -A backup.sh
```

nano notices: (Converted from DOS format).

```sh
nano backup.sh
```

Vim shows [dos] at the bottom.

```sh
vim backup.sh
```

:set ff=unix and :w save the file with Linux line endings.

```text
:set ff=unix
<Enter>
:w
<Enter>
```

Now the script runs.

```sh
./backup.sh
```

Trap 6: od -c shows that the last line has no newline at the end.

```sh
od -c noeol.txt | tail -n 2
```

Open the file in Vim.

```sh
vim noeol.txt
```

:wq saves it.

```text
:wq
<Enter>
```

Check that vimtutor is installed (it comes with the vim package).

```sh
command -v vimtutor
```

vimtutor: a 30-minute lesson inside Vim.

```sh
vimtutor
```

A mess: lines deleted and text typed, and you are lost.

```text
3dd
ihello
```

The one-line rescue: Esc, Esc, :q!, Enter. Nothing is saved.

```text
<Escape>
<Escape>
:q!
<Enter>
```

Your 10 survival keys (from the video).

```text
i  Esc  :w  :q  :wq  :q!  u  dd  x  /
```

## Wrapping Up: the cheat sheet card from the video

- **nano: save**: `^O  Enter  ·  ^S`
- **nano: exit**: `^X  (Y / N)`
- **nano: search · cut · paste**: `^W  ·  ^K  ·  ^U`
- **nano: undo · line no.**: `M-U  ·  M-N  ·  nano -l`
- **Vim: type · stop**: `i  ·  Esc`
- **Vim: save · quit**: `:w  :q  :wq  :x  ZZ  :q!`
- **Vim: move**: `h j k l  w b e  0 ^ $  gg G  :42`
- **Vim: search**: `/word  n N  *  %`
- **Vim: edit**: `x dd yy p u ^R o A cw ciw D .`
- **Vim: replace**: `:%s/old/new/g  (gc)`
