# Networking for DevOps: Advanced

Video: https://youtu.be/210z_DheGD4
Watch the video, then come back here.

This is part 2 of 2. Watch [Networking for DevOps: The Essentials](../04-networking-essentials/) first.

## What you'll learn
- **0:00 Going Deeper**: why proving beats guessing when production breaks, the roadmap, and the lab of Ubuntu 24.04 machines.
- **3:09 Chapter 1: Watching Packets: tcpdump**: capture filters, reading a line, the real 3-way handshake (S, S., .), data and close, and saving a pcap for Wireshark.
- **6:20 Chapter 2: TCP in Depth**: LISTEN, ESTABLISHED, TIME-WAIT and CLOSE-WAIT with `ss`, "refused" (RST) vs "timed out" (dropped) proven with tcpdump, and the MTU.
- **10:00 Chapter 3: DNS in Depth**: `dig +trace` from the root, reading the dig answer, NOERROR vs NXDOMAIN vs SERVFAIL, TTL and why "propagation" is caching, `resolvectl`, and private DNS.
- **13:55 Chapter 4: TLS and Certificates**: the handshake in plain words, the chain of trust, SNI, `openssl s_client` and `x509`, a self-signed certificate, Let's Encrypt, and expired certificates as outages.
- **17:35 Chapter 5: Reverse Proxies & Load Balancing**: nginx `proxy_pass` and `upstream` with two backends, failover, L4 vs L7, X-Forwarded-For, TLS termination, and 502 vs 504.
- **21:15 Chapter 6: Inside the Linux Firewall**: netfilter hooks and chains, `nft list ruleset`, ufw as a front end, DROP vs REJECT, DNAT and masquerade, and conntrack.
- **25:14 Chapter 7: Namespaces & Container Networking**: build two "containers" by hand with `ip netns`, a veth pair and a bridge, then see how Docker does exactly this.
- **28:37 Chapter 8: Cloud Networking: VPCs**: VPCs, public and private subnets, route tables, internet and NAT gateways, security groups vs network ACLs, and peering without overlaps.
- **31:45 Chapter 9: SSH Tunnels & VPNs**: `ssh -L` to reach a private database, `ssh -R`, ProxyJump through a bastion, a SOCKS proxy with `-D`, and the WireGuard idea.
- **34:58 Chapter 10: Mini Project: The Site Is Down**: four planted faults (DNS, firewall, TLS and a backend) found and fixed bottom-up with the right tool, plus a reusable checklist.
- **38:37 Wrapping Up**: what you can do now, and what comes next on the roadmap.

## The lab
The video runs a small lab of Ubuntu 24.04 machines. `lab/Dockerfile` builds one image used for every machine. It boots systemd, so services like nginx and dnsmasq run for real; that is why the containers need `--privileged --cgroupns=host`. The build needs internet (it downloads packages).

```sh
docker build -t devops-lab-05 lab/
```

### One machine, quick start
Enough for the tcpdump, `ss`, DNS, TLS and nftables commands on a single box:

```sh
docker run -d --name devops-lab-05 --hostname web-01 --privileged --cgroupns=host devops-lab-05
docker exec -it -u ubuntu -w /home/ubuntu devops-lab-05 bash
```

Every service starts disabled: turn on what you need, for example `sudo systemctl enable --now nginx`. Stop the lab with `docker rm -f devops-lab-05`.

### The full lab, as in the video

| Machine | IP(s) | Role |
|---|---|---|
| client | 10.0.1.10 | your machine |
| dns-01 | 10.0.1.53 | DNS server (dnsmasq) |
| web-01 | 10.0.1.20 + 10.0.2.20 | nginx reverse proxy, firewall demos |
| bastion | 10.0.1.30 + 10.0.2.30 | SSH bastion |
| app1, app2 | 10.0.2.11, 10.0.2.12 | Python backends on port 8000 |
| db-01 | 10.0.2.50 | PostgreSQL |
| netns | 10.0.9.20 | chapter 7: namespaces by hand |
| docker-01 | 10.0.9.21 | chapter 7: Docker, on its own machine |

10.0.1.0/24 plays the public subnet and 10.0.2.0/24 the private one. Docker gets its own machine because it sets the FORWARD policy to drop, which breaks the chapter 6 and 7 NAT and namespace demos on the same machine.

Create the networks and the machines:

```sh
docker network create --subnet 10.0.1.0/24 lab-pub
docker network create --subnet 10.0.2.0/24 lab-priv
docker network create --subnet 10.0.9.0/24 lab-x
docker run -d --name client  --hostname client  --privileged --cgroupns=host --network lab-pub  --ip 10.0.1.10 devops-lab-05
docker run -d --name dns-01  --hostname dns-01  --privileged --cgroupns=host --network lab-pub  --ip 10.0.1.53 devops-lab-05
docker run -d --name web-01  --hostname web-01  --privileged --cgroupns=host --network lab-pub  --ip 10.0.1.20 devops-lab-05
docker run -d --name bastion --hostname bastion --privileged --cgroupns=host --network lab-pub  --ip 10.0.1.30 devops-lab-05
docker run -d --name app1    --hostname app1    --privileged --cgroupns=host --network lab-priv --ip 10.0.2.11 devops-lab-05
docker run -d --name app2    --hostname app2    --privileged --cgroupns=host --network lab-priv --ip 10.0.2.12 devops-lab-05
docker run -d --name db-01   --hostname db-01   --privileged --cgroupns=host --network lab-priv --ip 10.0.2.50 devops-lab-05
docker run -d --name netns   --hostname web-01  --privileged --cgroupns=host --network lab-x    --ip 10.0.9.20 devops-lab-05
docker run -d --name docker-01 --hostname docker-01 --privileged --cgroupns=host --network lab-x   --ip 10.0.9.21 -v docker-01-data:/var/lib/docker devops-lab-05
docker network connect --ip 10.0.2.20 lab-priv web-01
docker network connect --ip 10.0.2.30 lab-priv bastion
```

Copy the files from `files/` into place (from this folder):

```sh
docker cp files/dnsmasq-lab.conf dns-01:/etc/dnsmasq.d/lab.conf
docker cp files/leaky.py web-01:/opt/leaky.py
for a in app1 app2; do
  docker exec $a mkdir -p /opt/shopapp
  docker cp files/app.py $a:/opt/shopapp/app.py
  docker cp files/shopapp.service $a:/etc/systemd/system/shopapp.service
done
```

Start the services (as root inside each machine):

```sh
# dns-01: the lab DNS server
docker exec dns-01 systemctl enable --now dnsmasq
# client and web-01: use dns-01 through systemd-resolved
for m in client web-01; do
  docker exec $m bash -c 'umount /etc/resolv.conf; ln -sf ../run/systemd/resolve/stub-resolv.conf /etc/resolv.conf; mkdir -p /etc/systemd/resolved.conf.d; printf "[Resolve]\nDNS=10.0.1.53\n" > /etc/systemd/resolved.conf.d/lab.conf; systemctl enable systemd-resolved; systemctl restart systemd-resolved'
done
# web-01: nginx
docker exec web-01 bash -c 'nft flush ruleset; systemctl enable --now nginx'
# app1 and app2: the shop backend
for a in app1 app2; do
  docker exec $a bash -c 'echo BIND=0.0.0.0 > /etc/default/shopapp; systemctl daemon-reload; systemctl enable --now shopapp'
done
# bastion: SSH
docker exec bastion systemctl enable --now ssh
# db-01: PostgreSQL listening on the network, and SSH
docker exec db-01 bash -c "sed -i \"s/^#listen_addresses.*/listen_addresses = '*'/\" /etc/postgresql/16/main/postgresql.conf && systemctl enable postgresql && systemctl restart postgresql && systemctl enable --now ssh"
# docker-01: Docker
docker exec docker-01 bash -c 'systemctl enable --now docker.socket docker; usermod -aG docker ubuntu'
```

SSH keys for chapter 9: create a key for `ubuntu` on the client and put its public key in `~/.ssh/authorized_keys` on bastion and db-01:

```sh
docker exec client su - ubuntu -c "ssh-keygen -q -t ed25519 -N '' -f ~/.ssh/id_ed25519"
PUB=$(docker exec client cat /home/ubuntu/.ssh/id_ed25519.pub)
for x in bastion db-01; do
  docker exec $x bash -c "mkdir -p /home/ubuntu/.ssh && echo '$PUB' > /home/ubuntu/.ssh/authorized_keys && chown -R ubuntu: /home/ubuntu/.ssh && chmod 700 /home/ubuntu/.ssh && chmod 600 /home/ubuntu/.ssh/authorized_keys"
done
```

Then open a shell on any machine as `ubuntu`, for example `docker exec -it -u ubuntu -w /home/ubuntu client bash`, and follow the video (`cheatsheet.md` says which machine runs what).

Steps the video does between chapters:
- Chapter 2: start the leaky app on web-01 before the CLOSE-WAIT demo: `python3 /opt/leaky.py &` (stop it afterwards). The timeout demo on port 5432 uses a temporary nftables rule on web-01 that drops that port.
- Chapter 4: `files/nginx-shop-tls.conf` goes to web-01 as `/etc/nginx/sites-available/shop`, then the `ln -sf` line of the cheat sheet enables it. Copy `/etc/ssl/certs/shop.crt` from web-01 to the client's home folder before the "trust" step.
- Chapter 5: `files/nginx-shop-proxy.conf` replaces `/etc/nginx/sites-available/shop` on web-01.
- Chapter 6: if you enabled ufw, run `sudo ufw disable` before the hand-written nft rules.
- Chapter 9: copy `files/ssh_config` to the client as `~/.ssh/config` (`chmod 600`). For the `-R` demo, run a small site on the client: `mkdir -p ~/site && echo "hello from the client's dev server" > ~/site/index.html && python3 -m http.server 3000 --bind 127.0.0.1 --directory ~/site &`
- Chapter 10: the four faults are planted as root before the chapter: on dns-01, `sed -i 's/shop.internal,10.0.1.20/shop.internal,10.0.1.99/' /etc/dnsmasq.d/lab.conf && systemctl restart dnsmasq`; on web-01, a table `inet maint` with an input chain that drops TCP port 443, and the site switched to the snakeoil certificate (`make-ssl-cert generate-default-snakeoil --force-overwrite`, then `ssl-cert-snakeoil.pem` / `ssl-cert-snakeoil.key` in `/etc/nginx/sites-available/shop`); on app1 and app2, `sed -i 's/^BIND=.*/BIND=127.0.0.1/' /etc/default/shopapp && systemctl restart shopapp`.

On real VMs instead of containers: the interface is usually `ens3`, `enp0s3` or `enp1s0` instead of `eth0` (`ip route` shows it after `dev`). Use your name in `ip link show ...` and in the `oifname "..."` masquerade rule.

Versions seen in the video: Ubuntu 24.04 LTS with nginx 1.24, dig from BIND 9.18, iptables 1.8.10 (nf_tables), conntrack-tools 1.4.8, PostgreSQL 16 and Docker 29 (the `docker.io` package). The machines, the shop and `shop.internal` are made up for the lab, and all lab addresses are private. Commands to `example.com`, `1.1.1.1` and `dnssec-failed.org` reach real public services, so your output can differ.

## Files in this folder
- `cheatsheet.md`: every command from the video, by chapter
- `lab/Dockerfile`: the lab machine image (Ubuntu 24.04 with systemd and every tool of the video)
- `files/dnsmasq-lab.conf`: the lab DNS server config (dns-01, `/etc/dnsmasq.d/lab.conf`): `shop.internal` and `db.internal`
- `files/nginx-shop-tls.conf`: the nginx site for `shop.internal` with TLS (chapter 4, web-01 `/etc/nginx/sites-available/shop`)
- `files/nginx-shop-proxy.conf`: the same site as a reverse proxy and load balancer to app1 and app2 (chapter 5 on, same path)
- `files/app.py`: the Python backend on port 8000 (app1 and app2, `/opt/shopapp/app.py`), with `/slow` and `/whoami`
- `files/shopapp.service`: its systemd unit (`/etc/systemd/system/shopapp.service`); it reads `BIND` from `/etc/default/shopapp`
- `files/leaky.py`: the CLOSE-WAIT demo (chapter 2, web-01 `/opt/leaky.py`): it never closes connections, on purpose
- `files/ssh_config`: the bastion and ProxyJump setup (chapter 9, client `~/.ssh/config`)

## Sources
- The IETF RFCs: 9293, 1034 and 1035, 2308, 8446, 5280, 6066, 9110
- The tcpdump, iproute2 and ss man pages
- The BIND 9 dig manual
- The OpenSSL, curl and nginx documentation
- The netfilter/nftables wiki
- The Docker networking docs
- The OpenSSH manual

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
