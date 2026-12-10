# Networking for DevOps: Advanced: cheat sheet

Every command shown in the video, chapter by chapter, exactly as typed on screen. Run them on spare Ubuntu 24.04 machines, never on a production server.

## Going Deeper

Install the tools used in the video on each lab machine (plus dnsmasq on dns-01, postgresql on db-01, docker.io on its own machine).
```sh
sudo apt update && sudo apt install -y iproute2 iputils-ping tcpdump \
  dnsutils curl openssl nginx nftables conntrack netcat-openbsd \
  openssh-client openssh-server postgresql-client
```

## Chapter 1: Watching Packets: tcpdump

On web-01: capture every packet to or from port 80 on all interfaces, with no name lookups (-nn). Stop with Ctrl+C.
```sh
sudo tcpdump -i any -nn port 80
```

On the client: make one quiet HTTP request, to see it in the capture.
```sh
curl -s -o /dev/null http://10.0.1.20/
```

Capture only packets with the SYN or RST flag set (quote filters with spaces or brackets).
```sh
sudo tcpdump -i any -nn 'tcp[tcpflags] & (tcp-syn|tcp-rst) != 0'
```

Save 10 packets to a pcap file (-w) and stop (-c 10), to open later in Wireshark.
```sh
sudo tcpdump -i any -nn -c 10 -w /tmp/web.pcap port 80
```

Read the saved pcap back (-r) and show its first 3 packets.
```sh
sudo tcpdump -nn -r /tmp/web.pcap | head -3
```

## Chapter 2: TCP in Depth

On the client: make 20 HTTP requests in a row.
```sh
for i in $(seq 20); do curl -s -o /dev/null http://10.0.1.20/; done
```

List TCP connections in TIME-WAIT (-t TCP, -a all, -n numeric).
```sh
ss -tan state time-wait | head -5
```

Count them (-H hides the header line).
```sh
ss -Htan state time-wait | wc -l
```

Open 3 connections to the leaky app (/opt/leaky.py) on web-01, which never closes them.
```sh
for i in 1 2 3; do nc -z 10.0.1.20 9090; done
```

On web-01: the connections stay in CLOSE-WAIT, an application bug.
```sh
ss -tan state close-wait
```

A quick summary of all sockets.
```sh
ss -s
```

Filter by state, here the established connections.
```sh
ss -tan state established
```

List listening TCP sockets; Send-Q is the backlog size.
```sh
ss -tln
```

On web-01: watch port 81, where nothing listens.
```sh
sudo tcpdump -i any -nn port 81
```

On the client: "Connection refused" at once (the capture shows S, then R.).
```sh
nc -zv -w 5 10.0.1.20 81
```

On web-01: watch port 5432, where a demo firewall rule drops packets.
```sh
sudo tcpdump -i any -nn port 5432
```

On the client: "timed out" (the capture shows the SYN resent with no answer).
```sh
nc -zv -w 5 10.0.1.20 5432
```

Show the interface and its MTU (on a VM the name is often ens3 or enp1s0).
```sh
ip link show eth0
```

Ping with 1472 bytes of data and "don't fragment" (-M do): fits in a 1500-byte MTU.
```sh
ping -M do -s 1472 -c 1 10.0.1.20
```

One byte more: "message too long", the packet does not fit.
```sh
ping -M do -s 1473 -c 1 10.0.1.20
```

## Chapter 3: DNS in Depth

Follow the resolution yourself: root servers, then .com, then the domain's own servers.
```sh
dig +trace example.com
```

A normal dig answer: status, flags, answer section, TTL and the server that answered.
```sh
dig example.com
```

Ask twice, 10 seconds apart: the cached TTL counts down.
```sh
dig +noall +answer example.com; sleep 10; dig +noall +answer example.com
```

A name that does not exist: status NXDOMAIN.
```sh
dig @1.1.1.1 shop.invalid
```

A test domain with broken DNSSEC: status SERVFAIL.
```sh
dig @1.1.1.1 dnssec-failed.org
```

Show which DNS servers systemd-resolved uses.
```sh
resolvectl status
```

Resolve a name through systemd-resolved, here a private lab name.
```sh
resolvectl query shop.internal
```

Empty the local DNS cache.
```sh
resolvectl flush-caches
```

## Chapter 4: TLS and Certificates

Connect with TLS and print a short summary: protocol, cipher, certificate, verification.
```sh
openssl s_client -brief -connect example.com:443 \
  -servername example.com </dev/null
```

Show the certificate chain the server sends (leaf, then intermediates).
```sh
openssl s_client -connect example.com:443 -servername example.com \
  </dev/null 2>/dev/null | sed -n '/Certificate chain/,/^---/p'
```

Show the subject, issuer and validity dates of the server's certificate.
```sh
openssl s_client -connect example.com:443 -servername example.com \
  </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates
```

On web-01: create a self-signed certificate and key for shop.internal, valid 365 days.
```sh
sudo openssl req -x509 -newkey rsa:2048 -nodes -days 365 \
  -subj "/CN=shop.internal" -addext "subjectAltName=DNS:shop.internal" \
  -keyout /etc/ssl/private/shop.key -out /etc/ssl/certs/shop.crt
```

Enable the nginx site (files/nginx-shop-tls.conf), test the config and reload nginx.
```sh
sudo ln -sf /etc/nginx/sites-available/shop \
  /etc/nginx/sites-enabled/shop
sudo nginx -t && sudo systemctl reload nginx
```

On the client: curl refuses the self-signed certificate.
```sh
curl https://shop.internal/
```

Trust the certificate on the client by adding it to the system CA store.
```sh
sudo cp shop.crt /usr/local/share/ca-certificates/
sudo update-ca-certificates
```

Try again and keep only the TLS lines: "SSL certificate verify ok".
```sh
curl -sv -o /dev/null https://shop.internal/ 2>&1 \
  | grep -E 'SSL connection|subject:|issuer:|verify ok'
```

On a real public server: get a Let's Encrypt certificate for nginx.
```sh
sudo certbot --nginx -d example.com
```

Test that automatic renewal works.
```sh
sudo certbot renew --dry-run
```

Will the certificate expire in the next 30 days (2592000 seconds)?
```sh
openssl x509 -checkend 2592000 -noout -in shop.crt
```

## Chapter 5: Reverse Proxies & Load Balancing

On web-01, after installing files/nginx-shop-proxy.conf: test the config and reload nginx.
```sh
sudo nginx -t && sudo systemctl reload nginx
```

On the client: 4 requests, answered in turn by app1 and app2 (round robin). Run it again after the next command: only app1 answers.
```sh
for i in 1 2 3 4; do curl -s https://shop.internal/; done
```

On app2: stop the backend to see failover.
```sh
sudo systemctl stop shopapp
```

On web-01: read the nginx error log ("Connection refused while connecting to upstream").
```sh
sudo tail -n 5 /var/log/nginx/error.log
```

Ask a backend what it sees: the proxy's IP as the peer, the real client in X-Forwarded-For.
```sh
curl -s https://shop.internal/whoami
```

Print only the status code: 502 when no backend is up.
```sh
curl -s -o /dev/null -w '%{http_code}\n' https://shop.internal/
```

Status code and total time of a slow page: 504 when the backend is too slow.
```sh
curl -s -o /dev/null -w '%{http_code} after %{time_total}s\n' \
  https://shop.internal/slow
```

## Chapter 6: Inside the Linux Firewall

Show the iptables version: "(nf_tables)" means it is a front end to nftables.
```sh
sudo iptables -V
```

Allow SSH and HTTPS, enable ufw, then see the rules it wrote in nftables.
```sh
sudo ufw allow OpenSSH && sudo ufw allow 443/tcp && \
  sudo ufw --force enable
sudo nft list chain ip filter ufw-user-input
```

Turn ufw off again, so it does not clash with the hand-written rules below.
```sh
sudo ufw disable
```

Write your own nftables rules: drop port 8080, reject port 8081 with a TCP reset.
```sh
sudo nft add table inet lab
sudo nft add chain inet lab input \
  '{ type filter hook input priority 0; policy accept; }'
sudo nft add rule inet lab input tcp dport 8080 counter drop
sudo nft add rule inet lab input tcp dport 8081 counter \
  reject with tcp reset
```

On the client: DROP gives a timeout.
```sh
nc -zv -w 5 10.0.1.20 8080
```

REJECT gives "Connection refused" at once.
```sh
nc -zv -w 5 10.0.1.20 8081
```

On web-01: list the table with its packet counters.
```sh
sudo nft list table inet lab
```

Turn on IP forwarding, then DNAT port 9000 to app1:8000 and masquerade the traffic to the private subnet.
```sh
sudo sysctl -w net.ipv4.ip_forward=1
sudo nft add table ip natlab
sudo nft add chain ip natlab pre \
  '{ type nat hook prerouting priority dstnat; }'
sudo nft add rule ip natlab pre tcp dport 9000 dnat to 10.0.2.11:8000
sudo nft add chain ip natlab post \
  '{ type nat hook postrouting priority srcnat; }'
sudo nft add rule ip natlab post ip daddr 10.0.2.0/24 masquerade
```

On the client: port 9000 on web-01 now answers from app1.
```sh
curl -s http://10.0.1.20:9000/
```

On web-01: see the connection tracking entry, original and reply direction.
```sh
sudo conntrack -L -p tcp --dport 9000
```

## Chapter 7: Namespaces & Container Networking

Create two network namespaces and look inside one: only a loopback, down.
```sh
sudo ip netns add red
sudo ip netns add blue
sudo ip netns exec red ip -br link
```

Create a veth pair (a virtual cable) and move one end into the red namespace.
```sh
sudo ip link add veth-red type veth peer name veth-red-br
sudo ip link set veth-red netns red
```

Create a bridge (a virtual switch) with an address, and bring it up.
```sh
sudo ip link add br0 type bridge
sudo ip addr add 10.200.0.1/24 dev br0
sudo ip link set br0 up
```

Plug the other end of the cable into the bridge.
```sh
sudo ip link set veth-red-br master br0 up
```

Inside red: set the address, bring the interfaces up and add a default route via the bridge. Then repeat the 7 veth lines above for blue (veth-blue, 10.200.0.3).
```sh
sudo ip -n red addr add 10.200.0.2/24 dev veth-red
sudo ip -n red link set veth-red up
sudo ip -n red link set lo up
sudo ip -n red route add default via 10.200.0.1
```

Show red's addresses.
```sh
sudo ip -n red -br addr
```

From red, ping blue through the bridge.
```sh
sudo ip netns exec red ping -c 2 10.200.0.3
```

Give the namespaces internet access: IP forwarding plus masquerade out of eth0 (use your own uplink name).
```sh
sudo sysctl -w net.ipv4.ip_forward=1
sudo nft add table ip nsnat
sudo nft add chain ip nsnat post \
  '{ type nat hook postrouting priority srcnat; }'
sudo nft add rule ip nsnat post ip saddr 10.200.0.0/24 \
  oifname "eth0" masquerade
```

From red, ping the internet.
```sh
sudo ip netns exec red ping -c 2 1.1.1.1
```

On the Docker machine: run nginx and publish container port 80 on host port 8080.
```sh
docker run -d --name web -p 8080:80 nginx:alpine
```

See what Docker built: the docker0 bridge and a veth interface.
```sh
ip -br link show type bridge; ip -br link show type veth
```

Show the container's IP address.
```sh
docker inspect -f \
  '{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}' web
```

See the DNAT rule Docker wrote for -p 8080:80.
```sh
sudo iptables -t nat -S DOCKER
```

Create a user-defined network and run a container on it.
```sh
docker network create shopnet
docker run -d --name api --network shopnet nginx:alpine
```

Containers on it use Docker's embedded DNS at 127.0.0.11.
```sh
docker run --rm --network shopnet alpine \
  grep nameserver /etc/resolv.conf
```

Which resolves other containers by name.
```sh
docker run --rm --network shopnet alpine getent hosts api
```

## Chapter 8: Cloud Networking: VPCs

No commands in this chapter: it explains the ideas with diagrams.

## Chapter 9: SSH Tunnels & VPNs

On the client: the database in the private subnet is not reachable.
```sh
pg_isready -h 10.0.2.50 -p 5432 -t 3
```

Local forward: local port 15432 goes through the bastion to the database (-f background, -N no shell).
```sh
ssh -fN -L 15432:10.0.2.50:5432 ubuntu@10.0.1.30
```

The database now answers on 127.0.0.1:15432.
```sh
pg_isready -h 127.0.0.1 -p 15432
```

The tunnel listens on localhost only.
```sh
ss -tlnp | grep 15432
```

Remote forward: port 8080 on the bastion leads back to your local port 3000.
```sh
ssh -fN -R 8080:localhost:3000 ubuntu@10.0.1.30
```

On the bastion: reach the client's dev server through the tunnel.
```sh
curl -s localhost:8080
```

Jump through the bastion to a private machine in one command.
```sh
ssh -J ubuntu@10.0.1.30 ubuntu@10.0.2.50 hostname
```

The same with ProxyJump in ~/.ssh/config (files/ssh_config).
```sh
ssh db-01 hostname
```

Dynamic forward: a SOCKS proxy on port 1080, then use it with curl.
```sh
ssh -fN -D 1080 ubuntu@10.0.1.30
curl -s --socks5-hostname localhost:1080 http://10.0.2.11:8000/
```

## Chapter 10: Mini Project: The Site Is Down

On the client: the site does not answer.
```sh
curl -sS https://shop.internal/
```

Rung 1, the name: DNS gives 10.0.1.99.
```sh
dig +short shop.internal
```

On web-01: but the server is 10.0.1.20, the record is stale.
```sh
ip -br a
```

Fault 1 fix, on dns-01: correct the record and restart dnsmasq.
```sh
sudo sed -i 's/10.0.1.99/10.0.1.20/' /etc/dnsmasq.d/lab.conf
sudo systemctl restart dnsmasq
```

On the client, dig still shows the cached old IP: flush the cache and ask again.
```sh
sudo resolvectl flush-caches; dig +short shop.internal
```

Try again: now it times out.
```sh
curl -sS --connect-timeout 5 https://shop.internal/
```

Rung 2, the path: ping works.
```sh
ping -c 2 shop.internal
```

Rung 3, the port: 443 times out (run it again after the fix: it succeeds).
```sh
nc -zv -w 5 shop.internal 443
```

On web-01: SYNs come in, nothing goes out.
```sh
sudo tcpdump -i any -nn port 443
```

List every rule with its handle (-a): a rule drops port 443.
```sh
sudo nft -a list ruleset
```

Fault 2 fix: delete that rule by its handle.
```sh
sudo nft delete rule inet maint input handle 2
```

On the client: now a certificate error.
```sh
curl -sS https://shop.internal/
```

Rung 4, TLS: the server sends the wrong certificate (CN = web-01).
```sh
openssl s_client -connect shop.internal:443 \
  -servername shop.internal </dev/null 2>/dev/null \
  | openssl x509 -noout -subject -issuer
```

Fault 3 fix, on web-01: point the site back to shop.crt and shop.key, test and reload.
```sh
sudo nano /etc/nginx/sites-available/shop    # back to shop.crt/.key
sudo nginx -t && sudo systemctl reload nginx
```

On the client: now a 502.
```sh
curl -s -o /dev/null -w '%{http_code}\n' https://shop.internal/
```

Rung 5, on web-01: the error log shows "Connection refused" from the backends.
```sh
sudo tail -n 4 /var/log/nginx/error.log
```

On app1: the app listens on 127.0.0.1 only.
```sh
sudo ss -tlnp
```

Fault 4 fix, on app1 and app2: bind to 0.0.0.0 and restart the app.
```sh
sudo sed -i 's/^BIND=.*/BIND=0.0.0.0/' /etc/default/shopapp
sudo systemctl restart shopapp
```

On the client: the site is back, load balanced.
```sh
for i in 1 2; do curl -s https://shop.internal/; done
```
