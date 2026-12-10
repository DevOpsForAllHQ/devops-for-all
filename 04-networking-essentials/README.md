# Networking for DevOps: The Essentials

Video: https://youtu.be/IA38ov_DmCI
Watch the video, then come back here.

This is part 1 of 2. Part 2: [Networking for DevOps: Advanced](../05-networking-advanced/).

## What you'll learn
- **0:00 Welcome**: why every DevOps tool depends on the network, where networking sits on the roadmap, and the lab setup.
- **2:50 Chapter 1: What Happens When You Open a Website**: the big picture, from the name to DNS, the IP address, the TCP connection, TLS and the HTTP request.
- **5:25 Chapter 2: Layers: the OSI and TCP/IP Models**: the OSI and TCP/IP models, encapsulation, and what layer 4 and layer 7 really mean for load balancers.
- **8:05 Chapter 3: IP Addresses**: IPv4 and octets, `ip a` and `ip -br a`, loopback, private ranges (RFC 1918) vs public, NAT, MAC vs IP, DHCP, and IPv6 in brief.
- **11:52 Chapter 4: Subnets and CIDR**: /24, /16, /8, /32 and 0.0.0.0/0, counting addresses, network and broadcast, `ipcalc`, and splitting a cloud VPC into subnets.
- **15:27 Chapter 5: Routing and Gateways**: the routing table, `ip route` and `ip route get`, the default gateway, `ping`, TTL and `traceroute` through a real router hop.
- **18:49 Chapter 6: Ports, TCP and UDP**: well-known and ephemeral ports, the 3-way handshake, `ss -tulpn`, `nc`, and "connection refused" vs "timed out".
- **22:52 Chapter 7: DNS**: the resolution chain, A, AAAA, CNAME, MX, TXT and NS records, TTL and caching, `dig`, `/etc/hosts`, `/etc/resolv.conf` and systemd-resolved.
- **26:50 Chapter 8: HTTP and HTTPS**: requests and responses, methods, status codes (200, 301, 404, 500, 502, 503), `curl -i`, `-I`, `-v` and `-L`, TLS and certificates.
- **30:26 Chapter 9: Firewalls and Basic Security**: allow and deny rules, stateful filtering, ufw with default deny incoming, cloud security groups, and never locking yourself out of SSH.
- **33:10 Chapter 10: Mini Project: Follow a Request End to End**: follow one request from a client to a server's nginx access log, then block it with the firewall and open it again.
- **35:57 Wrapping Up**: a one-screen cheat sheet of the tools, and what comes next in part 2.

## The lab
There is no Dockerfile for this video. Same as the video: Ubuntu 24.04. Use spare virtual machines, never a production server.

Install the tools the video uses:

```sh
sudo apt update
sudo apt install -y iproute2 iputils-ping traceroute \
  bind9-dnsutils curl netcat-openbsd ipcalc nginx ufw \
  openssh-server
```

The video uses three Ubuntu 24.04 machines on two private networks, so that a real router sits in between:

| Machine | Address | Role |
|---|---|---|
| client | 10.10.2.20/24 (network 10.10.2.0/24, default gateway 10.10.2.1) | runs dig, ping, nc, curl |
| router | 10.10.2.254 and 10.10.1.254 | forwards packets between the two networks (IP forwarding on, no NAT) |
| web-01 | 10.10.1.10/24 (network 10.10.1.0/24) | server: nginx, OpenSSH, ufw |

The client has a route to 10.10.1.0/24 via 10.10.2.254, and web-01 has the return route to 10.10.2.0/24 via 10.10.1.254. Because there is no NAT, the nginx access log on web-01 shows the client's real address.

With just two machines on one network everything still works: you only see `ttl=64` instead of `ttl=63` and one traceroute hop instead of two. Interface names differ on a VM (`ens3`, `enp0s3`, `ens5`... instead of `eth0`), and on a normal Ubuntu server `/etc/resolv.conf` shows `nameserver 127.0.0.53` (systemd-resolved) instead of the lab's `127.0.0.11`.

Versions seen in the video: Ubuntu 24.04 LTS with nginx 1.24.0, curl 8.5.0 and dig from BIND 9.18. The machine names (client, router, web-01) are made up for the lab, and the lab addresses come from private ranges. The commands to `example.com`, `github.com`, `gmail.com` and `1.1.1.1` reach real public services, so your output can differ from the video.

## Files in this folder
- `cheatsheet.md`: every command from the video, by chapter, with a one-line explanation each

## Sources
- The IETF RFCs: 791, 768, 1918, 4632, 1034 and 1035, 9293, 9110
- The IANA port registry
- The iproute2 man pages
- The BIND 9 dig manual
- The curl and nginx documentation
- The Ubuntu Server docs (UFW)

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who is starting out.
