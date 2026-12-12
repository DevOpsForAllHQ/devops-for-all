# Lab image for "Did AI Just Break the Internet's Lock? HTTPS, RSA & Bitcoin vs the Quantum Deadline" (DevOps for All).
#
# Build (from the folder 12-crypto-tls; the build context is this lab/ folder):
#   docker build -t devops-lab-12 lab/
# Then start the two machines on their own network (see README.md): devbox runs nginx for shop.example (HTTP :80, HTTPS :443)
# with a lab PKI (Lab Root CA -> Lab Intermediate CA -> shop.example, made at build time); the "laptop" logs in to the shop
# every 3 seconds, over HTTP and over HTTPS, with a FAKE password.
# Ubuntu 26.04 LTS: OpenSSL 3.5 (ML-KEM, ML-DSA, SLH-DSA; X25519MLKEM768 in the default TLS groups).
FROM ubuntu:26.04
ENV DEBIAN_FRONTEND=noninteractive
RUN apt-get update && apt-get install -y --no-install-recommends \
      openssl ca-certificates nginx curl tcpdump tshark python3 openssh-client xxd sudo faketime procps less \
    && rm -rf /var/lib/apt/lists/*
ENV LANG=C.UTF-8 LC_ALL=C.UTF-8 TZ=UTC
RUN for u in sara max lina; do useradd -m -s /bin/bash $u; done
# Sara may use sudo without a password (lab only: packet capture needs root; no password is ever typed).
COPY sara.sudoers /etc/sudoers.d/sara
RUN chmod 440 /etc/sudoers.d/sara
COPY mkcerts.sh /usr/local/sbin/mkcerts.sh
RUN sh /usr/local/sbin/mkcerts.sh && rm /usr/local/sbin/mkcerts.sh
COPY shop.conf /etc/nginx/sites-available/shop
COPY index.html /var/www/shop/index.html
RUN rm -f /etc/nginx/sites-enabled/default && ln -s /etc/nginx/sites-available/shop /etc/nginx/sites-enabled/shop \
    && nginx -t
COPY laptop.sh /usr/local/bin/laptop.sh
COPY start.sh /usr/local/bin/start.sh
RUN chmod 755 /usr/local/bin/laptop.sh /usr/local/bin/start.sh
CMD ["/usr/local/bin/start.sh"]
