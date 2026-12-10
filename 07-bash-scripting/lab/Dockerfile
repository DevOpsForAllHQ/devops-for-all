# Lab for "Bash Scripting for DevOps: Zero to Real Automation" (DevOps for All).
# Ubuntu 24.04 with Bash 5.2 and the tools of the video (curl, jq, shellcheck, cron, systemd-analyze),
# three users (sara, max, lina), Sara's copy of the coffee-shop site in /home/sara/site,
# the fictional web log /var/log/coffee/access.log, and a tiny practice JSON API in /opt/coffee.
# systemd is installed only for `systemd-analyze` (it does not run in the container);
# cron is installed for `crontab` (the cron daemon is not started).
# setup.sh also keeps a copy of the prepared home folders in /opt/home.skel.
#
# Build (from the 07-bash-scripting folder; needs internet for apt-get):
#   docker build -t devops-lab-07 lab/
# Run, start the practice API, and open a shell as Sara:
#   docker run -d --name devops-lab-07 --hostname devbox devops-lab-07
#   docker exec -d -u www-data devops-lab-07 python3 /opt/coffee/coffee_api.py
#   docker exec -it devops-lab-07 su - sara
FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      bash nano curl jq shellcheck cron python3 faketime procps util-linux ncurses-bin \
      systemd sudo less ca-certificates locales \
    && rm -rf /var/lib/apt/lists/* && locale-gen en_US.UTF-8
ENV LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 TZ=UTC
RUN for u in sara max lina; do useradd -m -s /bin/bash -G sudo $u \
      && echo "$u ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/$u       && install -o $u -g $u -m 644 /dev/null /home/$u/.sudo_as_admin_successful; done
COPY . /opt/lab_setup
RUN bash /opt/lab_setup/setup.sh
CMD ["sleep", "infinity"]
