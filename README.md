# DevOps for All

DevOps explained visually, from zero to pro. **DevOps for All** is a free YouTube course channel that takes you from "what is DevOps?" to the everyday tools of the job: Linux, networking, Git, Bash, Python, YAML, JSON and more. Every video is a full, animated lesson with a real terminal: every command you see was typed and run for real, and the output on screen is its real output. This repository holds the files, commands and lab setup of each video, so you can follow along on your own machine.

**Like it? Help the channel grow:**
- Subscribe on YouTube: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1
- Star this repository (the button at the top right), so others can find it.
- Share a video with someone who is starting out in DevOps.

## The roadmap

Watch the videos in this order. Each one builds on the ones before it.

| # | Topic | Video | Files |
|---|---|---|---|
| 01 | What Is DevOps? | [Watch](https://youtu.be/0mkKgshHOuE) | [01-what-is-devops](01-what-is-devops/) |
| 02 | Linux for DevOps: The Essentials | [Watch](https://youtu.be/cmWOIZ7zfMM) | [02-linux-essentials](02-linux-essentials/) |
| 03 | Linux for DevOps: Advanced | [Watch](https://youtu.be/4kySwjD96mg) | [03-linux-advanced](03-linux-advanced/) |
| 04 | Networking for DevOps: The Essentials | [Watch](https://youtu.be/IA38ov_DmCI) | [04-networking-essentials](04-networking-essentials/) |
| 05 | Networking for DevOps: Advanced | [Watch](https://youtu.be/210z_DheGD4) | [05-networking-advanced](05-networking-advanced/) |
| 06 | Git for DevOps: Zero to Team Pro | [Watch](https://youtu.be/ESNHaPYrkeM) | [06-git](06-git/) |
| 07 | Bash Scripting for DevOps: Zero to Real Automation | [Watch](https://youtu.be/g65gIrPy-lA) | [07-bash-scripting](07-bash-scripting/) |
| 08 | Python for DevOps: Zero to Real Automation | [Watch](https://youtu.be/hxvL8u5UIgw) | [08-python](08-python/) |
| 09 | YAML for DevOps: The Easy Way | [Watch](https://youtu.be/5p-CsFVszfQ) | [09-yaml](09-yaml/) |
| 10 | JSON & jq for DevOps: Tame Any JSON | [Watch](https://youtu.be/LwcLCjl1--I) | [10-json-jq](10-json-jq/) |
| 11 | Vim & nano for DevOps: Never Get Stuck Again | [Watch](https://youtu.be/ysLHj5Ak1cI) | [11-vim-nano](11-vim-nano/) |
| 12 | Did AI Just Break the Internet's Lock? HTTPS, RSA & Bitcoin | [Watch](https://youtu.be/zTQpK_N7lnU) | [12-crypto-tls](12-crypto-tls/) |

## How to use this repository

Each folder is one video. Watch the video first, then open its folder:

- `README.md`: what the video teaches (chapter by chapter, with the times), how to set up the lab, and the sources.
- `cheatsheet.md`: every command shown in the video, grouped by chapter, with a one-line explanation each.
- `files/`: the real example files the video creates or edits (scripts, configs, data files), with their real names.
- `lab/`: when the video has one, the Dockerfile of the practice server used in the video, so you can rebuild it.

## How to run the labs

The labs run in Docker, so they never touch your own system. Install Docker (Docker Desktop on Windows and macOS, or Docker Engine on Linux), then, from a video's folder:

```sh
docker build -t devops-lab-NN lab/
docker run -it --rm --hostname devbox devops-lab-NN
```

Replace `NN` with the number of the video (for example `devops-lab-10`). `--rm` throws the container away when you leave it, so you can start fresh any time. Some labs need a different `docker run` line (for example a lab that runs services with systemd): the folder's `README.md` always gives the exact commands. Videos without a `lab/` folder use a plain Ubuntu 24.04 machine: their README lists the install lines the video uses.

## An honest note

- The people, companies, servers and apps in the videos (Sara, Max, Lina, the shop, the status API...) are fictional.
- IP addresses come from the ranges reserved for documentation (192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24) or from private ranges, so they never point at a real machine.
- Everything ran for real on Ubuntu 24.04 LTS: the commands and outputs in the videos and in this repository are real, not mock-ups. Versions are given in each folder.
- Found a mistake? Open an issue: it helps everyone who watches.

## License

MIT, see [LICENSE](LICENSE). Use the files freely in your own learning and work.
