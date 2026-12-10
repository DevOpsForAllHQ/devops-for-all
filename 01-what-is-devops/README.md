# What Is DevOps?

Video: https://youtu.be/0mkKgshHOuE
Watch the video, then come back here.

This first video has no commands and no lab: it is the big picture. Below are the key ideas, chapter by chapter, so you can review them any time.

## What you'll learn
- **0:00 Why DevOps, Why Now**: why AI makes DevOps engineers more needed, not less, and what the role pays
- **2:16 Chapter 1: The Wall Between Dev and Ops**: Waterfall, Agile, the wall between two teams, and the Knight Capital story
- **5:49 Chapter 2: So What Is DevOps, Really?**: culture, practices and tools, and the CALMS model
- **7:15 Chapter 3: The Infinite Loop**: the eight stages of the DevOps loop and the tools used at each one
- **8:14 Chapter 4: Five Habits of DevOps Teams**: CI, CD, containers, infrastructure as code and monitoring
- **9:42 Chapter 5: Measuring What Matters: DORA**: the DORA metrics and the gap between elite and low performers
- **11:23 Chapter 6: Your Learning Path**: the roadmap in four steps, from Linux to Kubernetes
- **12:35 Chapter 7: Three Roles, One Foundation**: DevOps engineer, SRE and platform engineer
- **13:24 Wrapping Up**: DevOps is a way of working, not a tool

## Key ideas, chapter by chapter

### Why DevOps, Why Now
- In the DORA 2025 survey, around 90% of tech professionals say they use AI at work. More code means more releases, more servers and more things breaking in production.
- Someone has to make sure it works, ship it safely and fix it at 3 a.m.: that is the DevOps engineer, a role in strong demand.
- Pay: Glassdoor puts the US average at about $144,000 a year; depending on the source, US estimates land between roughly $123,000 and $165,000. In the UAE, the Michael Page salary guide gives 25,000 to 45,000 dirhams a month, allowances included.
- Fortune Business Insights valued the DevOps market at nearly $20 billion in 2025, and projects about $125 billion by 2034.
- Will AI replace DevOps engineers? AI changes the work (it already writes many scripts and config files), but every new piece of code needs infrastructure and brings risk. Someone still has to own production: its security, its cost and its outages.

### Chapter 1: The Wall Between Dev and Ops
- **Waterfall**: requirements, design, coding, testing, release, each stage only after the previous one. Big, rare releases; a new server could take weeks. Fun fact: the 1970 paper usually credited with this method warned against following it so rigidly.
- **Agile Manifesto** (February 2001, Snowbird, Utah, 17 practitioners): working software, frequent delivery, close collaboration with the customer. Development sped up, but deployment and operations often stayed slow and manual.
- **The wall**: developers want change, operations want stability. Code gets "thrown over the wall", it crashes on the server ("but it works on my machine!"), releases become rare, huge and risky, and outages turn into a blame game.
- **Knight Capital, August 1, 2012**: new code reached 7 of 8 servers; one kept the old code. A flag in new orders woke up retired code on that server, and the firm lost more than $460 million in about 45 minutes. The causes: a manual deployment by one person, no second review, no written procedures for deploying or for emergencies.
- **The shift**: AWS S3 and EC2 (2006) made a server a matter of minutes. Flickr's "10+ Deploys Per Day" talk (2009) showed dev and ops working together, and the DevOps movement was born that year. In 2011 Amazon reported a deployment every 11.6 seconds on average across weekdays. Docker arrived in 2013, Kubernetes in 2014.
- Today: around 82% of container users run Kubernetes in production (CNCF survey), and about 71% of Stack Overflow survey respondents who answered the tools question use Docker.

### Chapter 2: So What Is DevOps, Really?
- DevOps = **Development + Operations**. The term first appeared in 2009, with the first DevOpsDays conference in Belgium.
- It is a way of working that brings together **culture, practices and tools**, to deliver software faster, with higher quality and stability. Culture comes first.
- DevOps is not just a job title, and not a single tool you can buy.
- **CALMS**: **C**ulture (collaboration, trust, shared ownership), **A**utomation (machines do the repetitive work), **L**ean (small batches, steady flow, less waste), **M**easurement (decide with real data), **S**haring (knowledge, tools and lessons).
- In one sentence: one team, automated work, constant improvement.

### Chapter 3: The Infinite Loop
- The DevOps loop is drawn as an infinity sign, because the work never stops once a release goes out.
- Dev half: **Plan** (Jira, GitHub Issues), **Code** (Git, GitHub), **Build** (Docker, Maven, npm), **Test** (pytest, Jest, Selenium).
- Ops half: **Release** (GitHub Releases, Artifact Registry), **Deploy** (Argo CD, Kubernetes), **Operate** (Kubernetes, Terraform), **Monitor** (Prometheus, Grafana).
- What you learn from monitoring feeds back into planning, and the cycle starts again, faster and better each time.

### Chapter 4: Five Habits of DevOps Teams
1. **Continuous integration (CI)**: developers merge into the main branch often, and every merge is built and tested automatically.
2. **Continuous delivery / deployment (CD)**: the code is always ready to deploy; with continuous deployment, every change that passes the tests goes to production automatically. Example: `git push`, then the pipeline runs build, test and deploy on its own.
3. **Containers**: the app is packaged with everything it needs, so it runs the same on a laptop, a server or the cloud.
4. **Infrastructure as code (IaC)**: servers and networks are described in files (like Terraform files) and created with one command, the same way every time.
5. **Monitoring**: metrics and logs from every service, with alerts the moment a metric crosses its normal limit.
- The idea behind all five: **automation**. Anything that repeats, write it once and let the machine run it.

### Chapter 5: Measuring What Matters: DORA
- DORA, a research program at Google Cloud, has studied tech teams for more than ten years.
- The four key metrics: **deployment frequency**, **change lead time** (commit to production), **change fail rate** (deployments needing a rollback or urgent fix), and **failed deployment recovery time**. In 2024 DORA added a fifth: the **deployment rework rate** (unplanned deployments caused by a production incident).
- Two groups: **throughput** (speed) and **instability** (how much trouble changes cause).
- In the 2024 report, elite teams deploy on demand, ship changes in under a day, see about 5% of changes fail and recover in under an hour. Low performers deploy between monthly and every six months, about 40% of their changes fail, and they need a week to a month to recover. Elite teams deploy 182 times more often and recover more than 2,000 times faster.
- The lesson: speed and stability are not a trade-off. The 2025 report replaced the tiers with team archetypes, but the metrics are still the foundation.

### Chapter 6: Your Learning Path
- The roadmap is a staircase, each step building on the one before:
  1. **Fundamentals**: Linux, networking (IP, DNS, HTTP), Git, and scripting in Bash or Python.
  2. **Containers & CI/CD**: Docker, and pipelines that test and deploy automatically.
  3. **Cloud & IaC**: AWS, Azure or Google Cloud, and Terraform.
  4. **At scale**: Kubernetes, and monitoring with Prometheus and Grafana.
- Don't try to learn everything at once: one step at a time, each with a small hands-on project.

### Chapter 7: Three Roles, One Foundation
- **DevOps engineer**: builds and improves the path from code to production (pipelines, infrastructure automation, bringing dev and ops together).
- **SRE (Site Reliability Engineering)**: started at Google; treats operations as a software problem, with numeric reliability targets (SLOs) and an error budget to balance speed against stability.
- **Platform engineer**: builds a ready-made internal platform so developers can deploy and run their apps on their own.
- All three share the same foundation: Linux, containers, automation and the cloud. That is why the DevOps path is the right place to start.

### Wrapping Up
- DevOps isn't just a tool or a job title: it is a way of working that delivers software quickly and reliably.
- This video is the starting point. The next videos take the roadmap one step at a time, starting with Linux.

## Files in this folder
- `README.md`: this page. This video is an overview, so there are no commands, files or lab here. The hands-on work starts with [02-linux-essentials](../02-linux-essentials/).

## Sources
- DORA 2025 report (Google Cloud) and the Accelerate State of DevOps 2024 report
- Salaries: Glassdoor 2026, ZipRecruiter 2026, Levels.fyi, Stack Overflow Developer Survey 2025
- Market size: Fortune Business Insights
- Knight Capital: US SEC order No. 34-70694
- Agile Manifesto (2001), CNCF Annual Survey 2025

The startup in chapter 1 is a made-up example; Knight Capital is a real, documented case.

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
