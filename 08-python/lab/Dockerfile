# Lab image for "Python for DevOps: Zero to Real Automation".
#
# What is inside:
#   - Ubuntu 24.04 with python3 (3.12), python3-venv, python3-pip, nano, curl, cron and procps
#   - three users: sara, max and lina
#   - the coffee shop's web logs in /var/log/coffee (access.log, error.log)
#   - a small website folder in /home/sara/site (used by backup.py)
#   - the small local demo web API used in chapters 11 and 13: /opt/coffee/demo_api.py
#
# Build (from the folder that contains this lab/ folder; needs internet for apt):
#   docker build -t devops-lab-08 lab/
# Run (cron is the main process, so the container runs in the background):
#   docker run -d --name devops-lab-08 --hostname devbox devops-lab-08
#   docker exec -d -u nobody devops-lab-08 python3 /opt/coffee/demo_api.py
#   docker exec -it -u sara -w /home/sara devops-lab-08 bash
#
# Ubuntu 24.04 has python3 but no `python` command, and pip refuses system-wide installs (PEP 668).
# pyyaml, requests and pytest are NOT in the image: you install them in your own venv, as in the video
# (that needs internet).
FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      python3 python3-venv python3-pip nano curl cron procps faketime ca-certificates command-not-found \
    && apt-get update
# The package lists are kept on purpose: command-not-found needs them, so `python --version`
# answers "Command 'python' not found, did you mean: ..." in an interactive shell, as on a normal Ubuntu.
ENV LANG=C.UTF-8 LC_ALL=C.UTF-8 TZ=UTC
RUN for u in sara max lina; do useradd -m -s /bin/bash $u; done
COPY access.log error.log /var/log/coffee/
COPY site/ /home/sara/site/
COPY demo_api.py /opt/coffee/demo_api.py
RUN chmod 755 /var/log/coffee /opt/coffee && chmod 644 /var/log/coffee/*.log /opt/coffee/demo_api.py \
    && chown -R sara:sara /home/sara/site
# cron runs in the foreground as the main process (chapter 13 checks that a process named cron is running,
# and uses crontab).
CMD ["cron", "-f"]
