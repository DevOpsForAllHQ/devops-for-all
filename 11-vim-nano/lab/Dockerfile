# Lab image for "Vim & nano for DevOps: Never Get Stuck Again" (DevOps for All).
#
# Build (from the folder 11-vim-nano; the build context is this lab/ folder):
#   docker build -t devops-lab-11 lab/
# Run (the container just waits), then open a shell as sara:
#   docker run -d --init --name devops-lab-11 --hostname devbox devops-lab-11
#   docker exec -it -u sara -w /home/sara devops-lab-11 bash
#
# Ubuntu 24.04 with the users sara, max and lina. Everything the video uses is in the image; nothing is
# installed on screen. The build downloads the Ubuntu packages, so it needs internet.
#   apt: vim (vim.basic) + vim-tiny, nano, tmux, cron (crontab -e), git, sudo (visudo, sudoedit), less,
#        faketime (as in the other labs; no step needs it)
# The Ubuntu base image drops man pages; this image keeps them (for the packages below), so you can read
# crontab(1), visudo(8), sudoedit, nano(1) and vim(1) for the very versions in the lab.
FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN sed -i '\#/usr/share/man#d' /etc/dpkg/dpkg.cfg.d/excludes 2>/dev/null || true; \
    apt-get update && apt-get install -y --no-install-recommends \
      vim vim-tiny nano tmux cron git sudo less faketime procps ca-certificates \
    && rm -rf /var/lib/apt/lists/*
ENV LANG=C.UTF-8 LC_ALL=C.UTF-8 TZ=UTC
RUN for u in sara max lina; do useradd -m -s /bin/bash $u; done
# Sara may use sudo without a password (lab only: no password is ever typed on screen).
COPY sara.sudoers /etc/sudoers.d/sara
RUN chmod 440 /etc/sudoers.d/sara && visudo -c
# The team made Vim the system's default editor on devbox (a fresh Ubuntu points `editor` to nano).
RUN update-alternatives --set editor /usr/bin/vim.basic
# A root-owned config for the sudo / permission scenes (fictional app).
COPY site.conf /etc/webapp/site.conf
RUN chmod 644 /etc/webapp/site.conf
CMD ["sleep", "infinity"]
