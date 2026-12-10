# Git for DevOps: Zero to Team Pro: cheat sheet

Every command from the video, in the order it appears on screen. Run them as the user whose terminal it is (Sara, Max or Lina: see the README for the lab).

Notes:
- Commands with a short hash (like `git show 90e8d93`) use the hash from the video. Your hashes will be different: take them from your own `git log --oneline`, `git reflog` or `git bisect` output.
- The only change to the on-screen text: in `git config --global user.email` the example address is replaced by `<your-email>`.
- When a command opens the editor (merge, revert, `git commit` after a conflict, `git rebase -i`), save and close it as the video shows.

## Chapter 2: Install and First Setup

Check that Git is installed, and which version you have.
```sh
git --version
```

Install Git on Ubuntu, if `git --version` says command not found.
```sh
sudo apt install git
```

Tell Git your name: every commit records its author.
```sh
git config --global user.name "Sara"
```

Tell Git your e-mail address, also recorded in every commit. Replace `<your-email>` with your own address (the video uses a fictional example).
```sh
git config --global user.email <your-email>
```

Call the first branch of every new repository `main`.
```sh
git config --global init.defaultBranch main
```

Use nano as the editor Git opens for commit messages.
```sh
git config --global core.editor nano
```

Stuck in an editor you can't leave? It's probably Vim: press Esc, type `:q!` and press Enter.
```text
Esc  :q!  Enter
```

List your global Git settings.
```sh
git config --global --list
```

The same settings, as Git stores them in the file `~/.gitconfig`.
```sh
cat ~/.gitconfig
```

Open the full manual page of a Git command.
```sh
git help commit
```

Print a short summary of a command's options.
```sh
git commit -h
```

## Chapter 3: Your First Repository

Create the project folder and move into it.
```sh
mkdir coffee-shop && cd coffee-shop
```

Turn the folder into a Git repository (Git creates the hidden `.git` folder).
```sh
git init
```

List all files, hidden ones too: the repository lives in `.git`.
```sh
ls -a
```

See what Git sees: the branch, staged, changed and untracked files. Run it before and after every commit.
```sh
git status
```

Stage one file: put it in the staging area for the next commit.
```sh
git add index.html
```

Save the staged snapshot as a commit, with a message.
```sh
git commit -m "Add home page"
```

Stage every change in the current folder.
```sh
git add .
```

Commit the menu.
```sh
git commit -m "Add menu"
```

Stage every change to tracked files and commit, in one step.
```sh
git commit -am "Add latte to the menu"
```

`-a` only takes files Git already tracks: the new `style.css` stays untracked.
```sh
git commit -am "Link the stylesheet"
```

Stage the new file.
```sh
git add style.css
```

Commit it.
```sh
git commit -m "Add stylesheet"
```

## Chapter 4: Reading History

Show the last two commits in full: hash, author, date and message.
```sh
git log -n 2
```

One line per commit: short hash and message.
```sh
git log --oneline
```

Which files the last commit changed, and how much.
```sh
git log --stat -n 1
```

Show the actual changes under each commit.
```sh
git log -p
```

Show one commit and its changes. Use a hash from your own `git log --oneline`.
```sh
git show 90e8d93
```

Changes in the working directory that are not staged yet (after `git add`, it prints nothing).
```sh
git diff
```

Stage the change.
```sh
git add menu.txt
```

Staged changes, compared with the last commit.
```sh
git diff --staged
```

Commit the new price.
```sh
git commit -m "Raise latte price"
```

Compare two commits (older first); `--stat` gives the summary. Use your own hashes.
```sh
git diff --stat 6dbfcf3 d139a93
```

For each line: which commit and which author changed it last.
```sh
git blame menu.txt
```

The same in operations: when, and why, did this line of a server configuration change?
```sh
git blame nginx.conf
```

Only the commits that touched this file.
```sh
git log --oneline menu.txt
```

Only this person's commits.
```sh
git log --author=Sara
```

Only the commits whose message contains this word.
```sh
git log --grep=price
```

## Chapter 5: Undoing Things Safely

Check what Git sees.
```sh
git status
```

Throw away the unstaged changes to a file: back to the last committed version.
```sh
git restore index.html
```

Stage everything (including a file that should not go in).
```sh
git add .
```

Unstage a file. The file itself is not changed.
```sh
git restore --staged notes.txt
```

A commit with a typo in its message.
```sh
git commit -m "Add READNE"
```

Replace the last commit, here with a corrected message. Only for commits you have not shared.
```sh
git commit --amend -m "Add README"
```

Check the last two commits: the amended one has a new hash.
```sh
git log --oneline -n 2
```

Undo an older commit with a new commit that does the exact opposite. Safe on shared history. Use your own hash.
```sh
git revert d139a93
```

The history shows both the change and its revert.
```sh
git log --oneline -n 3
```

Commit a change that you will undo next.
```sh
git commit -am "Add unicorn latte"
```

Move the branch back one commit, and keep the changes staged.
```sh
git reset --soft HEAD~1
```

Move back one commit (the default, `--mixed`): the changes stay in your files, unstaged.
```sh
git reset HEAD~1
```

Move back one commit and throw the changes away. Careful: there is no undo for uncommitted work.
```sh
git reset --hard HEAD~1
```

Stage two new files.
```sh
git add hours.txt test.html
```

Commit them.
```sh
git commit -m "Add opening hours and a test page"
```

Rename a tracked file, and stage the rename.
```sh
git mv hours.txt opening-hours.txt
```

Delete a tracked file, and stage the deletion.
```sh
git rm test.html
```

Commit the rename and the removal.
```sh
git commit -m "Rename hours file, remove test page"
```

## Chapter 6: Ignoring Files

Check what Git sees: the secrets file `.env` shows up as untracked.
```sh
git status
```

The ignore rules: private notes, `.env`, every `.log` file and the `build/` folder. The file is in `files/.gitignore`.
```sh
cat .gitignore
```

Stage the `.gitignore` file itself.
```sh
git add .gitignore
```

Commit it, so the whole team shares the rules.
```sh
git commit -m "Add .gitignore"
```

Ask Git which rule (file and line) ignores a file.
```sh
git check-ignore -v notes.txt
```

Stop tracking a file that was committed earlier, but keep it on disk.
```sh
git rm --cached server.log
```

The file is still in the folder.
```sh
ls
```

Commit the change.
```sh
git commit -m "Stop tracking server.log"
```

## Chapter 7: Branches and HEAD

List the branches; `*` marks the one you are on.
```sh
git branch
```

Create a new branch and switch to it, in one step.
```sh
git switch -c about-page
```

Stage the new page.
```sh
git add about.html
```

Commit it on the branch.
```sh
git commit -m "Add about page"
```

HEAD points to the new branch, two commits ahead of main.
```sh
git log --oneline -n 3
```

Switch back to main: the working directory changes to match it.
```sh
git switch main
```

The about page is not in the folder: it lives in the branch's commits.
```sh
ls
```

What older tutorials use for switching branches. It still works; `git switch` is newer and clearer.
```sh
git checkout main
```

Merge the branch into the one you stand on. Here: a fast-forward.
```sh
git merge about-page
```

Delete a merged branch label. `-d` refuses unmerged work; `-D` forces it.
```sh
git branch -d about-page
```

A second branch, while main also gets a new commit.
```sh
git switch -c footer
```

Draw every branch as a graph.
```sh
git log --oneline --graph --all -n 4
```

A three-way merge: Git creates a merge commit and opens the editor with a ready-made message.
```sh
git merge footer
```

The graph now shows the merge commit with two parents.
```sh
git log --oneline --graph --all -n 5
```

Delete the merged branch.
```sh
git branch -d footer
```

Look at an old commit: detached HEAD. Use your own hash.
```sh
git switch --detach 90e8d93
```

Status says `HEAD detached at` the commit.
```sh
git status
```

## Chapter 8: A Shared Repository

Create a shared bare repository (history only, no working files) that the whole group can write to.
```sh
git init --bare --shared=group /srv/git/coffee-shop.git
```

Inside a bare repository: what you would find in a `.git` folder.
```sh
ls /srv/git/coffee-shop.git
```

A shared repository refuses force pushes by default; this setting allows them (chapter 12 needs it).
```sh
git -C /srv/git/coffee-shop.git config receive.denyNonFastForwards false
```

Add the shared repository as a remote, with the nickname `origin`.
```sh
git remote add origin /srv/git/coffee-shop.git
```

List the remotes and their addresses.
```sh
git remote -v
```

Send main to origin, and remember origin/main as its upstream (`-u`), so plain `git push` and `git pull` work later.
```sh
git push -u origin main
```

List local and remote-tracking branches.
```sh
git branch -a
```

Copy the whole repository, full history included, into a new folder.
```sh
git clone /srv/git/coffee-shop.git
```

Max's clone has Sara's commits.
```sh
git log --oneline -n 3
```

Status now compares the branch with origin/main.
```sh
git status
```

On your own: create one bare repository in a folder of your choice.
```sh
git init --bare ~/shared/coffee-shop.git
```

Add it as origin in your project from act one...
```sh
git remote add origin ~/shared/coffee-shop.git
```

Clone it once for Max...
```sh
git clone ~/shared/coffee-shop.git max
```

...and once for Lina.
```sh
git clone ~/shared/coffee-shop.git lina
```

In each clone, set a different name without `--global`, so it applies to that folder only (on screen: `(no --global)`).
```sh
git config user.name "Max"
```

If Git stops with "dubious ownership" (the repository belongs to another user), the administrator runs this once.
```sh
sudo git config --system --add safe.directory /srv/git/coffee-shop.git
```

## Chapter 9: Push, Pull and Fetch

Sara commits a change.
```sh
git commit -am "Close later on weekends"
```

Send your new commits to origin.
```sh
git push
```

Max commits too, without pulling Sara's commit first.
```sh
git commit -am "Add green tea to the menu"
```

Status: ahead of origin/main by 1 commit (diverged after the fetch).
```sh
git status
```

Download new commits from origin. Your files and branches stay as they are.
```sh
git fetch
```

List the commits on origin/main that you do not have yet.
```sh
git log --oneline main..origin/main
```

Refused: the branches have diverged and Git needs to know how to reconcile them.
```sh
git pull
```

Make `git pull` merge by default. (In the lab Sara and Lina set it too.)
```sh
git config --global pull.rebase false
```

The merge commit joins both lines of work.
```sh
git log --oneline --graph -n 3
```

Sara commits while someone else has pushed.
```sh
git commit -am "Explain how to view the site"
```

Fetch, then replay your local commits on top: a straight history, no merge commit.
```sh
git pull --rebase
```

Check the straight line.
```sh
git log --oneline --graph -n 4
```

## Chapter 10: Working on Feature Branches

Start a feature branch.
```sh
git switch -c feature/contact-page
```

Two commits on the branch.
```sh
git log --oneline -n 3
```

Push the branch to origin and set its upstream.
```sh
git push -u origin feature/contact-page
```

Get the new branch from origin.
```sh
git fetch
```

To try the branch out: Git creates a local branch that follows origin's branch of that name.
```sh
git switch feature/contact-page
```

Which commits would this branch add? (two dots)
```sh
git log --oneline main..origin/feature/contact-page
```

What do they change? Three dots: the changes since the branch started.
```sh
git diff --stat main...origin/feature/contact-page
```

Read the real changes, here for one file.
```sh
git diff main...origin/feature/contact-page -- index.html
```

Merge with `--no-ff`: always a merge commit, so the feature stays visible as one unit.
```sh
git merge --no-ff origin/feature/contact-page
```

The graph shows the merged feature.
```sh
git log --oneline --graph -n 4
```

Push main.
```sh
git push
```

Delete the merged branch on origin.
```sh
git push origin --delete feature/contact-page
```

Back to main.
```sh
git switch main
```

Get the merged work.
```sh
git pull
```

Remove the bookmarks of branches that no longer exist on origin.
```sh
git fetch --prune
```

Delete your local copy of the merged branch.
```sh
git branch -d feature/contact-page
```

## Chapter 11: Merge Conflicts, Solved Slowly

Sara changes the same line that Max changed.
```sh
git commit -am "Lower cappuccino to 3.60"
```

Get the latest main.
```sh
git fetch
```

Merge it into your branch: CONFLICT in menu.txt.
```sh
git merge origin/main
```

Status lists the file under unmerged paths.
```sh
git status
```

The conflict markers: your side, `=======`, their side.
```sh
cat menu.txt
```

Cancel the merge: everything goes back to how it was before.
```sh
git merge --abort
```

After editing the file (markers removed), mark it as solved.
```sh
git add menu.txt
```

Finish the merge. The editor opens with the ready-made merge message.
```sh
git commit
```

A modify/delete conflict: accept the deletion.
```sh
git rm opening-hours.txt
```

## Chapter 12: Rebase, and When Not To

Before: the branch starts from an older main.
```sh
git log --oneline --graph --all -n 3
```

Replay the branch's commits on top of main. They get new hashes.
```sh
git rebase main
```

Push the branch.
```sh
git push -u origin feature/specials
```

Get the latest main from origin.
```sh
git fetch
```

Rebase onto origin/main: it stops on a conflict.
```sh
git rebase origin/main
```

Look at the markers. During a rebase, HEAD is the other side.
```sh
cat menu.txt
```

Mark the file as solved.
```sh
git add menu.txt
```

Continue the rebase (the editor opens with the commit message).
```sh
git rebase --continue
```

Your commits that are not on origin/main yet.
```sh
git log --oneline origin/main..HEAD
```

Interactive rebase: reorder, squash, reword and drop commits in the editor's to-do list.
```sh
git rebase -i origin/main
```

Rejected: the rewritten commits no longer match the pushed ones.
```sh
git push
```

Force push, but only if origin still has what your last fetch saw. Never on a shared branch like main.
```sh
git push --force-with-lease
```

## Chapter 13: Stash, Cherry-pick and Tags

Unfinished work, and an urgent fix needed on main.
```sh
git status
```

Put the uncommitted changes aside, new files included (`-u`).
```sh
git stash -u
```

List the stashes.
```sh
git stash list
```

Switch to main.
```sh
git switch main
```

Get Max's branch.
```sh
git fetch
```

The fix is one commit on Max's branch.
```sh
git log --oneline -n 2 origin/feature/contact-form
```

Copy that one commit onto the current branch. Use the hash from your own log.
```sh
git cherry-pick e0b4dfd
```

Push the fix.
```sh
git push
```

Back to the feature branch.
```sh
git switch feature/loyalty-card
```

Bring the stashed changes back and drop the stash.
```sh
git stash pop
```

Lina gets the latest main.
```sh
git pull
```

Create an annotated tag: a name for a release, with a message, a date and who made it.
```sh
git tag -a v1.0 -m "First public release"
```

List the tags.
```sh
git tag
```

Show the tag and its commit (`-s`: without the diff).
```sh
git show -s v1.0
```

Only a name, no options: a lightweight tag, a plain name for a commit.
```sh
git tag v1.0
```

Tags are not pushed by default: push this one.
```sh
git push origin v1.0
```

Send all your tags at once (on screen: `git push --tags`).
```sh
git push --tags
```

## Chapter 14: Rescue Kit

Rescue 1 and 2: a commit on the wrong branch, with a typo in its message.
```sh
git commit -am "Add gift crads"
```

Check where the commit went.
```sh
git log --oneline -n 2
```

Create a branch label here, without switching to it.
```sh
git branch feature/gift-cards
```

Move main back to where origin has it. The commit stays on the new branch.
```sh
git reset --hard origin/main
```

Switch to the new branch.
```sh
git switch feature/gift-cards
```

Fix the message of the last commit.
```sh
git commit --amend -m "Add gift cards to the menu"
```

Rescue 3: a commit with a secret inside (a fake token).
```sh
git commit -m "Add deploy script"
```

The token is in the file.
```sh
cat deploy.sh
```

After moving the token out of the script, stage the fixed file.
```sh
git add deploy.sh
```

Replace the last commit, keeping its message. Only because it was never pushed: a pushed secret must be rotated.
```sh
git commit --amend --no-edit
```

Find commits that add or remove a text. Nothing: the secret is gone from history.
```sh
git log --oneline -S demo-token-12345
```

Rescue 4: an accident that throws away two commits.
```sh
git reset --hard HEAD~2
```

...but the reflog remembers where HEAD has been.
```sh
git reflog -n 4
```

Go back to the lost commit. Use the hash from your own reflog.
```sh
git reset --hard 8d9490a
```

Rescue 5: get the team's latest commits.
```sh
git pull
```

Espresso is missing from the menu. Which commit removed it?
```sh
cat menu.txt
```

A test script: exit 0 = good, exit 1 = bad. The file is in `files/check.sh`.
```sh
cat ~/check.sh
```

Start a binary search through history.
```sh
git bisect start
```

The current commit is bad.
```sh
git bisect bad
```

The release tag was good.
```sh
git bisect good v1.0
```

Let Git run the test on each step and name the first bad commit.
```sh
git bisect run sh ~/check.sh
```

End the search and go back to where you were.
```sh
git bisect reset
```

Undo the bad commit. Use the hash from your own bisect.
```sh
git revert ed82892
```

Push the fix.
```sh
git push
```

To undo a whole merged feature: revert its merge commit with `-m 1` (keep main's side).
```sh
git revert -m 1 <merge commit>
```

## Chapter 15: How Git Works Inside

The type of an object: HEAD is a commit.
```sh
git cat-file -t HEAD
```

Print a commit object: its tree, parent, author, committer and message.
```sh
git cat-file -p HEAD
```

A tree: the file names, and the blob of each. Use the tree hash from your own commit.
```sh
git cat-file -p 7382737
```

A blob: the file's content. Use the blob hash from your own tree.
```sh
git cat-file -p c218c9e
```

The hash depends only on the content: this prints the same hash on every machine.
```sh
echo "hello" | git hash-object --stdin
```

HEAD is a small text file that names the current branch.
```sh
cat .git/HEAD
```

A branch is a file that holds one commit hash.
```sh
cat .git/refs/heads/main
```

41 bytes: a 40-character hash and a newline.
```sh
wc -c .git/refs/heads/main
```

An annotated tag is an object of its own: type `tag`.
```sh
git cat-file -t v1.0
```
