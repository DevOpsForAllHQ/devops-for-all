# Lab for "Git for DevOps: Zero to Team Pro" (DevOps for All).
# One Ubuntu 24.04 machine with Git 2.43, three users (sara, max, lina) in the group devteam,
# and /srv/git, a folder the whole group can write to, for the shared repository of chapter 8.
# Every user gets passwordless sudo, an SSH key pair generated at build time, and an SSH server
# runs as the main process (the video itself shares the repository through the folder, not SSH).
#
# Build (from the 06-git folder; needs internet for apt-get):
#   docker build -t devops-lab-06 lab/
# Run, then open a shell as Sara (other terminals: su - max, su - lina):
#   docker run -d --name devops-lab-06 --hostname devbox devops-lab-06
#   docker exec -it devops-lab-06 su - sara
FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends git openssh-server openssh-client sudo nano vim-tiny less man-db tree ca-certificates locales && rm -rf /var/lib/apt/lists/* && locale-gen en_US.UTF-8
ENV LANG=en_US.UTF-8 LC_ALL=en_US.UTF-8 TZ=UTC
RUN groupadd devteam && for u in sara max lina; do useradd -m -s /bin/bash -G devteam,sudo $u && echo "$u ALL=(ALL) NOPASSWD:ALL" > /etc/sudoers.d/$u; done && mkdir -p /run/sshd /srv/git && chgrp devteam /srv/git && chmod 2775 /srv/git
RUN for u in sara max lina; do su - $u -c "mkdir -p ~/.ssh && ssh-keygen -q -t ed25519 -N \"\" -f ~/.ssh/id_ed25519"; done && for u in sara max lina; do cat /home/sara/.ssh/id_ed25519.pub /home/max/.ssh/id_ed25519.pub /home/lina/.ssh/id_ed25519.pub > /home/$u/.ssh/authorized_keys && printf "Host devbox\n  StrictHostKeyChecking accept-new\n  LogLevel ERROR\n" > /home/$u/.ssh/config && chown -R $u:$u /home/$u/.ssh && chmod 600 /home/$u/.ssh/authorized_keys /home/$u/.ssh/config; done
CMD ["/usr/sbin/sshd","-D","-e"]
