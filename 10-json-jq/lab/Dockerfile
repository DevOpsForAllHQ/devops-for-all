# Lab image for "JSON & jq for DevOps: Tame Any JSON" (DevOps for All).
#
# Build (from the folder 10-json-jq; the build context is this lab/ folder, it holds status-api):
#   docker build -t devops-lab-10 lab/
# Run (the container starts the status API and then just waits), then open a shell as sara:
#   docker run -d --name devops-lab-10 --hostname devbox devops-lab-10
#   docker exec -it -u sara -w /home/sara devops-lab-10 bash
#
# Ubuntu 24.04 with the users sara, max and lina. Everything the video types is in the image;
# nothing is installed on screen. The build downloads packages and tools, so it needs internet.
#
# Part 1: the base of the YAML video's lab (same instructions):
#   apt:     python3 + PyYAML (python3-yaml), yamllint, jq (Ubuntu package 1.7.1), ansible-core, nano, curl, faketime
#   pinned:  yq (mikefarah, Go) v4.54.3 · kubeconform v0.8.0 · docker CLI 29.10.1 + compose plugin v5.8.1
#            (`docker compose config` needs no Docker daemon; there is NO daemon in this image)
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
# (The YAML lab also copies its "shop-deploy" script and ends with CMD ["sleep", "infinity"].
#  That script belongs to the YAML video and is not used here, so both are left out.)
#
# Part 2: what this video adds:
#   apt:     iproute2 (ip -j)
#   pinned:  kubectl v1.37.4 (only used with --dry-run=client: no cluster) · terraform 1.17.3 (no providers)
#   status-api: the lab's fictional status API, a small Python script on 127.0.0.1:8080 inside the
#               container, started with the container (GET /servers, GET /health)
USER root
RUN apt-get update && apt-get install -y --no-install-recommends iproute2 \
    && rm -rf /var/lib/apt/lists/*
ARG KUBECTL=v1.37.4
ARG TERRAFORM=1.17.3
RUN set -e; cd /tmp; \
    curl -fsSL -o /usr/local/bin/kubectl https://dl.k8s.io/release/$KUBECTL/bin/linux/amd64/kubectl; \
    curl -fsSL -o tf.zip https://releases.hashicorp.com/terraform/$TERRAFORM/terraform_${TERRAFORM}_linux_amd64.zip; \
    python3 -c 'import zipfile; zipfile.ZipFile("tf.zip").extract("terraform", "/usr/local/bin")'; \
    rm tf.zip; chmod 755 /usr/local/bin/kubectl /usr/local/bin/terraform
COPY status-api /usr/local/bin/status-api
RUN chmod 755 /usr/local/bin/status-api
CMD ["sh", "-c", "status-api & exec sleep infinity"]
