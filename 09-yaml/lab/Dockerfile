# Lab image for "YAML for DevOps: The Easy Way".
#
# What is inside (everything the video types; nothing is installed on screen):
#   - Ubuntu 24.04 with python3 + PyYAML (python3-yaml), yamllint, jq, ansible-core, nano, curl
#   - yq (the Go yq by Mike Farah) v4.54.3, kubeconform v0.8.0,
#     the docker CLI 29.10.1 with the compose plugin v5.8.1
#     (`docker compose config` only reads files: there is NO Docker daemon in this image)
#   - three users: sara, max and lina
#   - shop-deploy: the shop's fictional deploy script from the opening story
#     (about 20 lines of Python that read shop.yaml with PyYAML)
#
# Build (from the folder that contains this lab/ folder; needs internet for apt and the downloads):
#   docker build -t devops-lab-09 lab/
# Run (the main process just sleeps, so the container runs in the background):
#   docker run -d --name devops-lab-09 --hostname devbox devops-lab-09
#   docker exec -it -u sara -w /home/sara devops-lab-09 bash
#
# kubeconform needs no cluster, but it downloads the Kubernetes JSON schemas from the internet on each run.
FROM ubuntu:24.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      python3 python3-yaml yamllint jq ansible-core nano curl ca-certificates procps faketime \
    && rm -rf /var/lib/apt/lists/*
ARG YQ=v4.54.3
ARG KUBECONFORM=v0.8.0
ARG DOCKER=29.10.1
ARG COMPOSE=v5.8.1
RUN set -e; cd /tmp; \
    curl -fsSL -o /usr/local/bin/yq https://github.com/mikefarah/yq/releases/download/$YQ/yq_linux_amd64; \
    curl -fsSL https://github.com/yannh/kubeconform/releases/download/$KUBECONFORM/kubeconform-linux-amd64.tar.gz \
      | tar xz -C /usr/local/bin kubeconform; \
    curl -fsSL https://download.docker.com/linux/static/stable/x86_64/docker-$DOCKER.tgz \
      | tar xz --strip-components=1 -C /usr/local/bin docker/docker; \
    mkdir -p /usr/local/lib/docker/cli-plugins; \
    curl -fsSL -o /usr/local/lib/docker/cli-plugins/docker-compose \
      https://github.com/docker/compose/releases/download/$COMPOSE/docker-compose-linux-x86_64; \
    chmod 755 /usr/local/bin/yq /usr/local/bin/kubeconform /usr/local/bin/docker \
      /usr/local/lib/docker/cli-plugins/docker-compose
ENV LANG=C.UTF-8 LC_ALL=C.UTF-8 TZ=UTC
RUN for u in sara max lina; do useradd -m -s /bin/bash $u; done
# The shop's deploy script of the opening story: reads shop.yaml with PyYAML (yaml.safe_load).
COPY shop-deploy /usr/local/bin/shop-deploy
RUN chmod 755 /usr/local/bin/shop-deploy
CMD ["sleep", "infinity"]
