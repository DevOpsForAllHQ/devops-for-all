# Git for DevOps: Zero to Team Pro

Video: https://youtu.be/ESNHaPYrkeM
Watch the video, then come back here.

## What you'll learn
- **0:00 Opening**: why Git exists, told through the "project final real final" folder and the lost afternoon of work
- **3:28 Chapter 1: Why Git Exists**: version control, snapshots, and why every clone holds the full history
- **7:00 Chapter 2: Install and First Setup**: `git --version`, `git config` (name, e-mail, default branch, editor) and the built-in help
- **10:34 Chapter 3: Your First Repository**: `git init`, `git status`, `git add`, `git commit` and the three areas
- **15:26 Chapter 4: Reading History**: `git log`, `git show`, `git diff` and `git blame`
- **20:03 Chapter 5: Undoing Things Safely**: `git restore`, `git commit --amend`, `git revert` and `git reset` (`--soft`, `--mixed`, `--hard`)
- **25:17 Chapter 6: Ignoring Files**: `.gitignore`, `git rm --cached`, and never committing secrets
- **28:33 Chapter 7: Branches and HEAD**: `git switch`, fast-forward and three-way merges, detached HEAD
- **33:25 Chapter 8: A Shared Repository**: `git init --bare`, `git clone`, `origin`, and `git push -u origin main`
- **38:04 Chapter 9: Push, Pull and Fetch**: a rejected push, what `git pull` really does, and `git pull --rebase`
- **42:45 Chapter 10: Working on Feature Branches**: push a branch, review it with `git log` and `git diff`, merge with `--no-ff`
- **46:56 Chapter 11: Merge Conflicts, Solved Slowly**: the conflict markers, `git merge --abort`, and a modify/delete conflict
- **51:56 Chapter 12: Rebase, and When Not To**: the golden rule, `git push --force-with-lease`, and interactive rebase
- **58:57 Chapter 13: Stash, Cherry-pick and Tags**: `git stash`, `git cherry-pick`, and annotated release tags
- **1:03:11 Chapter 14: Rescue Kit**: the wrong branch, a committed secret (rotate it), lost commits and `git reflog`, `git bisect`
- **1:08:59 Chapter 15: How Git Works Inside**: blobs, trees, commits and tags with `git cat-file`
- **1:12:47 Wrapping Up**: the commands of the whole course on one page

Every command in the video was run for real on Ubuntu 24.04 LTS with Git 2.43, and the video shows its real output.
Any computer with Git 2.43 or newer (Linux, Mac or Windows) works for following along.
Sara, Max, Lina and the Corner Coffee shop are fictional, and so are the e-mail addresses in the video.

## The lab
The video runs in one Ubuntu 24.04 container named `devbox`, with three Linux users (`sara`, `max`, `lina`) in one
group and the folder `/srv/git` for the shared repository. The image is in `lab/`:

```sh
docker build -t devops-lab-06 lab/
docker run -d --name devops-lab-06 --hostname devbox devops-lab-06
docker exec -it devops-lab-06 su - sara
```

The image's main process is an SSH server, so the container keeps running in the background. Open one terminal per
person: `docker exec -it devops-lab-06 su - max` and `docker exec -it devops-lab-06 su - lina`.
The build needs internet (it installs packages with apt-get); nothing in the lessons needs the network.

Things that happen off-screen in the video, so your run matches it:
- **Chapter 2**: Max and Lina do the same setup as Sara in their own terminals (their own `user.name`, an e-mail,
  `init.defaultBranch main`, `core.editor nano`), before chapter 8.
- **Chapter 8**: run the `safe.directory` command from the video once (all three users have passwordless sudo), so the
  other users may read the repository Lina creates. Lina also runs the `receive.denyNonFastForwards false` line
  right after `git init --bare`; chapter 12 needs it.
- **Chapter 9**: after Max sets `git config --global pull.rebase false`, Sara and Lina set it too.
- Hashes, dates and times are different on every run.

When you are done: `docker rm -f devops-lab-06`.

No Docker? Chapter 8 shows how to play all three roles on one computer: one bare repository in a folder, and one clone
per person.

## Files in this folder
- `cheatsheet.md`: every command from the video, by chapter
- `files/.gitignore`: the ignore rules from chapter 6 (private notes, `.env`, `*.log`, `build/`)
- `files/check.sh`: the test script for `git bisect run` in chapter 14 (exit 0 = good, exit 1 = bad)
- `files/deploy.sh`: the deploy script from chapter 14, final version: it reads the token from the ignored `.env`
  file. The first version had a fake token written inside it; that is the mistake the chapter fixes, so it is not
  repeated here.
- `lab/Dockerfile`: the lab machine (Ubuntu 24.04, Git, users sara, max and lina)

## Sources
- The official Git documentation: https://git-scm.com/docs
- The Pro Git book: https://git-scm.com/book

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
