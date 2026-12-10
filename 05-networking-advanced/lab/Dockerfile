# Networking for DevOps: Advanced (DevOps for All): lab machine image.
#
# One Ubuntu 24.04 image for every machine of the lab (client, dns-01, web-01,
# bastion, app1, app2, db-01, and the namespace and Docker machines of chapter 7).
# It boots systemd, so nginx, dnsmasq, ssh, postgresql, docker and the shop app
# run as real services. All services start disabled: the README shows which
# ones each machine turns on.
#
# Build (needs internet, it downloads packages):
#   docker build -t devops-lab-05 lab/
# Run (systemd needs --privileged and --cgroupns=host; see the README):
#   docker run -d --name devops-lab-05 --hostname web-01 --privileged --cgroupns=host devops-lab-05
#   docker exec -it -u ubuntu -w /home/ubuntu devops-lab-05 bash

FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive

# systemd as PID 1, plus every networking tool used in the video
RUN apt-get update && apt-get install -y --no-install-recommends \
      systemd systemd-sysv systemd-resolved dbus sudo ca-certificates \
      iproute2 iputils-ping tcpdump dnsutils curl openssl nginx nftables \
      iptables conntrack ufw netcat-openbsd openssh-client openssh-server \
      postgresql-client python3 less vim-tiny \
 && rm -rf /var/lib/apt/lists/*

# the ubuntu user (already in the base image) gets passwordless sudo
RUN echo 'ubuntu ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/ubuntu && chmod 440 /etc/sudoers.d/ubuntu

# services stay off until a machine needs them
RUN systemctl disable nginx ssh.socket ssh.service systemd-resolved || true

# copies of a few tools in /usr/local/bin: on some Docker hosts an AppArmor
# profile blocks the originals (dig, tcpdump...) inside containers
RUN for b in dig tcpdump hostname nslookup host delv locale nc ssh-keyscan lsblk who; do p=$(command -v $b) && cp -L $p /usr/local/bin/$b; done; true

# server software for dns-01 (dnsmasq), db-01 (postgresql), the chapter 7
# Docker machine (docker.io), and ssl-cert for the snakeoil certificate of chapter 10
RUN apt-get update && apt-get install -y --no-install-recommends ssl-cert postgresql dnsmasq docker.io && rm -rf /var/lib/apt/lists/* \n && systemctl disable postgresql dnsmasq docker docker.socket containerd || true

# Docker inside a container: use the simple vfs storage driver
RUN mkdir -p /etc/docker && echo '{"storage-driver":"vfs"}' > /etc/docker/daemon.json

# stop systemd cleanly on docker stop, and boot it
STOPSIGNAL SIGRTMIN+3
CMD ["/sbin/init"]
