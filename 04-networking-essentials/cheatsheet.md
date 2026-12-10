# Networking for DevOps: The Essentials: cheat sheet

Every command shown in the video, chapter by chapter, exactly as typed on screen. Run them on spare Ubuntu 24.04 machines, never on a production server.

## Welcome

Install every tool used in the video (nginx, ufw and openssh-server are for the server, the rest for the client).
```sh
sudo apt update
sudo apt install -y iproute2 iputils-ping traceroute \
  bind9-dnsutils curl netcat-openbsd ipcalc nginx ufw \
  openssh-server
```

## Chapter 1: What Happens When You Open a Website

Open a website verbosely: you see DNS, the TCP connection on port 443, TLS, the request and the 200 response.
```sh
curl -v https://example.com
```

## Chapter 2: Layers: the OSI and TCP/IP Models

No commands in this chapter: it explains the ideas with diagrams.

## Chapter 3: IP Addresses

Show every network interface with its MAC and IP addresses.
```sh
ip a
```

Same, brief: one line per interface with its state and addresses.
```sh
ip -br a
```

## Chapter 4: Subnets and CIDR

Show the network, broadcast, netmask and number of hosts of a /24.
```sh
ipcalc 10.10.1.0/24
```

Same for a /26 (62 hosts); -b leaves out the binary columns.
```sh
ipcalc -b 10.10.1.0/26
```

## Chapter 5: Routing and Gateways

Show the routing table: your own subnet, the router route and the default gateway.
```sh
ip route
```

Ask the kernel which route, gateway and source address it really uses for this address.
```sh
ip route get 10.10.1.10
```

Same for an internet address: it goes through the default gateway.
```sh
ip route get 1.1.1.1
```

Send 3 pings and stop; ttl=63 means one router in between.
```sh
ping -c 3 10.10.1.10
```

List every router hop on the way, as numbers (-n, no name lookups).
```sh
traceroute -n 10.10.1.10
```

## Chapter 6: Ports, TCP and UDP

List listening TCP and UDP sockets with their ports and programs (-t TCP, -u UDP, -l listening, -p process, -n numeric).
```sh
sudo ss -tulpn
```

Check whether TCP port 80 is open (-z just check, -v tell me): "succeeded".
```sh
nc -zv 10.10.1.10 80
```

A port where nothing listens: "Connection refused".
```sh
nc -zv 10.10.1.10 81
```

## Chapter 7: DNS

Ask DNS for the A record of a name, with the full answer (status, flags, TTL, server).
```sh
dig example.com
```

Only the answer: the IP addresses.
```sh
dig +short example.com
```

Ask for another record type: the mail servers (MX) of a domain.
```sh
dig +short MX gmail.com
```

A CNAME: www.github.com is an alias of github.com.
```sh
dig +short www.github.com
```

Ask a specific DNS server (@1.1.1.1) instead of your own resolver.
```sh
dig +short @1.1.1.1 example.com
```

See which DNS server this machine uses.
```sh
grep nameserver /etc/resolv.conf
```

On an Ubuntu server with systemd-resolved: see the real upstream DNS servers.
```sh
resolvectl status
```

## Chapter 8: HTTP and HTTPS

Make an HTTP request and show the response headers and the body (-i).
```sh
curl -i http://10.10.1.10
```

Headers only (-I sends a HEAD request): a page that does not exist gives 404.
```sh
curl -I http://10.10.1.10/nope
```

Follow redirects (-L): a 301 to HTTPS, then the final 200.
```sh
curl -IL http://github.com
```

Verbose: lines starting with > are sent, lines starting with < are received.
```sh
curl -v http://10.10.1.10
```

Headers of an HTTPS site: HTTP over TLS on port 443.
```sh
curl -I https://example.com
```

## Chapter 9: Firewalls and Basic Security

Show whether the ufw firewall is active.
```sh
sudo ufw status
```

Block all incoming connections by default.
```sh
sudo ufw default deny incoming
```

Allow all outgoing connections by default.
```sh
sudo ufw default allow outgoing
```

Allow SSH BEFORE you enable the firewall, so you do not lock yourself out.
```sh
sudo ufw allow 22/tcp
```

Turn the firewall on (over SSH it asks you to confirm with y).
```sh
sudo ufw enable
```

Show the rules and the default policies.
```sh
sudo ufw status verbose
```

From the client: port 80 is now silently dropped, so nc times out after 3 seconds (-w 3). Run it again after the next command: it succeeds.
```sh
nc -zv -w 3 10.10.1.10 80
```

Open port 80 for the web server.
```sh
sudo ufw allow 80/tcp
```

## Chapter 10: Mini Project: Follow a Request End to End

On web-01: check the server address.
```sh
ip -br a
```

Start nginx.
```sh
sudo systemctl start nginx
```

Check that nginx is running.
```sh
systemctl is-active nginx
```

Check that nginx listens on TCP port 80.
```sh
sudo ss -tlnp
```

On the client: give the server a name by adding a line to /etc/hosts.
```sh
echo "10.10.1.10 web-01" | sudo tee -a /etc/hosts
```

See what applications really get for the name (dig ignores /etc/hosts).
```sh
getent hosts web-01
```

Layer 3: is the machine reachable?
```sh
ping -c 2 web-01
```

Layer 4: is port 80 open?
```sh
nc -zv web-01 80
```

Layer 7: does the web server answer? (run again after the fix below)
```sh
curl -I http://web-01
```

Break it: on web-01, remove the rule that opens port 80.
```sh
sudo ufw delete allow 80/tcp
```

On the client: the request now times out after 3 seconds: a firewall drop.
```sh
curl -I --connect-timeout 3 http://web-01
```

Fix it: open port 80 again.
```sh
sudo ufw allow 80/tcp
```

On web-01: read the last 2 lines of the nginx access log: the client IP, time, request and status.
```sh
sudo tail -n 2 /var/log/nginx/access.log
```
