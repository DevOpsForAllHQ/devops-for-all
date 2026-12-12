# Did AI Just Break the Internet's Lock? HTTPS, RSA & Bitcoin vs the Quantum Deadline

Video: https://youtu.be/zTQpK_N7lnU
Watch the video, then come back here.

## What you'll learn
- **Opening**
- **Chapter 1: The News: Rumor vs Fact**
- **Chapter 2: HTTP: Postcards on the Internet**
- **Chapter 3: Locks and Keys: Secret-Key Encryption**
- **Chapter 4: RSA: The One-Way Door**
- **Chapter 5: Elliptic Curves & Key Exchange**
- **Chapter 6: The TLS Handshake, Step by Step**
- **Chapter 7: Why Quantum Breaks RSA & ECC (but Not AES)**
- **Chapter 8: Bitcoin: Is Your Wallet Safe?**
- **Chapter 9: The New Locks: Post-Quantum Cryptography**
- **Chapter 10: What To Do Now**

## The lab

The video runs on two small Ubuntu 26.04 containers on their own Docker network: `devbox` (Sara's machine, with nginx serving the
test shop `shop.example` over HTTP and HTTPS) and `laptop` (another machine that logs in to the shop every few seconds, over HTTP and
over HTTPS, with the FAKE password `Sunflower-42`). The network uses `192.0.2.0/24`, a range reserved for documentation, and
`shop.example` is a name reserved for examples. From this folder:

```sh
docker build -t devops-lab-12 lab/
docker network create --subnet 192.0.2.0/24 devops-net-12
docker run -d --init --name devops-lab-12 --hostname devbox --network devops-net-12 --ip 192.0.2.10 \
    --add-host shop.example:127.0.0.1 devops-lab-12
docker run -d --init --name devops-laptop-12 --hostname laptop --network devops-net-12 --ip 192.0.2.20 \
    --add-host shop.example:192.0.2.10 devops-lab-12
docker exec -it -u sara -w /home/sara devops-lab-12 bash
```

`sara` may use sudo without a password (lab only: recording network traffic with tcpdump or tshark needs admin rights). The build
needs internet (it downloads the Ubuntu packages). One command in chapter 9 contacts a public site (cloudflare.com). When you are
done: `docker rm -f devops-lab-12 devops-laptop-12 && docker network rm devops-net-12`.

No Docker? Most commands also run on any Linux with OpenSSL 3.5 or newer (Ubuntu 26.04 has it): `openssl version`. The capture
commands need a second machine that logs in over plain HTTP, which is what the lab's `laptop` does.

Versions used in the video: Ubuntu 26.04.1 LTS, OpenSSL 3.5.5, nginx 1.28.3, curl 8.18.0, tcpdump 4.99.6, TShark 4.6.4,
Python 3.14, OpenSSH 10.2p1. Every output in the video comes from one real run of these commands. Salts, random keys, shared secrets,
port numbers and timestamps change on every run; the toy RSA numbers, the hashes and the sizes do not. Never use the toy RSA numbers,
the demo keys or the fake password for anything real.

## Commands, by chapter

### Chapter 2: HTTP: Postcards on the Internet

```sh
curl -sv http://shop.example/
```
```sh
sudo tcpdump -n -A -c 1 'dst port 80 and greater 200'
```
```sh
sudo tshark -n -c 1 -f 'dst port 80 and greater 200' \
  -T fields -e http.host \
  -e urlencoded-form.key -e urlencoded-form.value
```

### Chapter 3: Locks and Keys: Secret-Key Encryption

```sh
openssl version
```
```sh
echo 'Meet at noon' > note.txt
```
```sh
openssl enc -aes-256-cbc -pbkdf2 -pass pass:lab-only \
  -in note.txt -out note.enc
```
```sh
xxd note.enc
```
```sh
openssl enc -d -aes-256-cbc -pbkdf2 -pass pass:lab-only \
  -in note.enc
```
```sh
openssl enc -d -aes-256-cbc -pbkdf2 -pass pass:wrong \
  -in note.enc
```
```sh
openssl rand -hex 32
```
```sh
# not on screen (a check, or a setup step the next commands need)
openssl enc -aes-256-gcm -pbkdf2 -in note.txt -pass pass:x
```
```sh
# not on screen (a check, or a setup step the next commands need)
python3 -c 'print(len(str(2**256)))'
```

### Chapter 4: RSA: The One-Way Door

Write `toy_rsa.py` (it is in `files/`; copy it in with `docker cp files/toy_rsa.py devops-lab-12:/home/sara/` and `chown sara:sara`).

```sh
python3 toy_rsa.py
```
Write `crack.py` (it is in `files/`; copy it in with `docker cp files/crack.py devops-lab-12:/home/sara/` and `chown sara:sara`).

```sh
python3 crack.py
```
```sh
openssl genpkey -quiet -algorithm RSA \
  -pkeyopt rsa_keygen_bits:2048 -out rsa.key
```
```sh
openssl pkey -in rsa.key -text -noout | grep '^[a-zA-Z]'
```
```sh
openssl pkey -in rsa.key -pubout -text -noout | head -n 6
```
```sh
# not on screen (a check, or a setup step the next commands need)
openssl pkey -in rsa.key -pubout -out rsa.pub
```
```sh
# not on screen (a check, or a setup step the next commands need)
python3 -c 'print(len(str(2**2047)), len(str(2**2048 - 1)))'
```

### Chapter 5: Elliptic Curves & Key Exchange

```sh
openssl genpkey -quiet -algorithm X25519 -out sara.key
```
```sh
openssl pkey -in sara.key -pubout -out sara.pub
```
```sh
cat sara.pub
```
```sh
openssl genpkey -quiet -algorithm X25519 -out max.key
```
```sh
openssl pkey -in max.key -pubout -out max.pub
```
```sh
openssl pkeyutl -derive -inkey sara.key \
  -peerkey max.pub | xxd -p -c 32
```
```sh
openssl pkeyutl -derive -inkey max.key \
  -peerkey sara.pub | xxd -p -c 32
```
```sh
openssl ecparam -list_curves | grep -E '256v1|256k1'
```

### Chapter 6: The TLS Handshake, Step by Step

```sh
curl -sv -o /dev/null https://shop.example/ 2>&1 \
  | grep -E 'TLSv1.3 \(|SSL conn'
```
```sh
openssl s_client -brief -connect shop.example:443 \
  </dev/null
```
```sh
openssl s_client -connect shop.example:443 \
  </dev/null 2>/dev/null | grep -A8 chain
```
```sh
openssl x509 -in /etc/ssl/lab/shop.crt -noout \
  -subject -issuer -dates
```
```sh
sudo tshark -n -c 4 -f 'port 443 and greater 100' \
  -T fields -e ip.src -e _ws.col.info
```
```sh
grep ssl_protocols /etc/nginx/sites-enabled/shop
```
```sh
# not on screen (a check, or a setup step the next commands need)
openssl s_client -brief -tls1_1 -connect shop.example:443 </dev/null
```

### Chapter 7: Why Quantum Breaks RSA & ECC (but Not AES)

```sh
python3 -c 'print([pow(7, x, 15) for x in range(1, 9)])'
```
```sh
python3 -c 'from math import gcd; \
  print(gcd(7**2 - 1, 15), gcd(7**2 + 1, 15))'
```

### Chapter 8: Bitcoin: Is Your Wallet Safe?

```sh
openssl ecparam -name secp256k1 -genkey -noout \
  -out demo.key
```
```sh
openssl ec -in demo.key -text -noout \
  -conv_form compressed
```
```sh
echo -n 'hello' | sha256sum
```
```sh
echo -n 'Hello' | sha256sum
```

### Chapter 9: The New Locks: Post-Quantum Cryptography

```sh
openssl list -kem-algorithms | grep -i mlkem
```
```sh
openssl genpkey -quiet -algorithm ML-KEM-768 \
  -out mlkem.key
```
```sh
openssl pkey -in mlkem.key -pubout -out mlkem.pub
```
```sh
wc -c sara.pub rsa.pub mlkem.pub
```
```sh
openssl genpkey -quiet -algorithm ML-DSA-65 \
  -out mldsa.key
```
```sh
openssl pkeyutl -sign -rawin -inkey mldsa.key \
  -in note.txt -out mldsa.sig
```
```sh
# not on screen (a check, or a setup step the next commands need)
openssl genpkey -quiet -algorithm ED25519 -out ed.key && openssl pkeyutl -sign -rawin -inkey ed.key -in note.txt -out ed25519.sig
```
```sh
wc -c ed25519.sig mldsa.sig
```
```sh
openssl s_client -brief -connect shop.example:443 \
  </dev/null 2>&1 | grep group
```
```sh
openssl s_client -brief -groups X25519 \
  -connect shop.example:443 </dev/null 2>&1 | grep Temp
```
```sh
openssl s_client -brief -connect cloudflare.com:443 \
  </dev/null
```
```sh
# not on screen (a check, or a setup step the next commands need)
openssl pkeyutl -verify -rawin -pubin -inkey <(openssl pkey -in mldsa.key -pubout) -in note.txt -sigfile mldsa.sig
```

### Chapter 10: What To Do Now

```sh
ssh -V
```
```sh
ssh -G shop.example 2>/dev/null | grep '^kexalgorithms' \
  | tr ',' '\n' | head -n 3
```

## Files in this folder
- `files/toy_rsa.py`: toy RSA with the textbook primes 61 and 53 (chapter 4). Never use numbers this small.
- `files/crack.py`: un-multiplies 3233 by trying every number (chapter 4)
- `lab/Dockerfile`: the lab image (Ubuntu 26.04 with OpenSSL 3.5, nginx, curl, tcpdump, tshark, Python and the OpenSSH client)
- `lab/mkcerts.sh`: makes the lab PKI at build time (Lab Root CA, Lab Intermediate CA, the `shop.example` certificate)
- `lab/shop.conf`: the nginx site for `shop.example` (HTTP on 80, HTTPS on 443, `ssl_protocols TLSv1.2 TLSv1.3`)
- `lab/index.html`: the shop's page with its login form
- `lab/laptop.sh`: the "laptop" that logs in every 3 seconds with the fake password
- `lab/start.sh`: starts nginx on devbox, or the login loop on the laptop
- `lab/sara.sudoers`: lets `sara` use sudo without a password (lab only)

## Sources

Every source of the video (63 links), checked on 11 December 2026. Official and primary sources first.

### Official and primary
- https://members.loria.fr/PZimmermann/records/factor.html
- https://cognition.com/blog/factoring-rsa-260
- https://caramba.loria.fr/rsa250.txt
- https://github.com/anthropics/formal-math/tree/main/lattices
- https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research
- https://www.anthropic.com/news/joint-statement-cryptography
- https://www.whitehouse.gov/wp-content/uploads/2026/12/Encryption-Statement.pdf
- https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities
- https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662453/joint-statement-from-oncd-nsa-and-cisa-on-recent-advances-in-cryptographic-and/
- https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
- https://media.defense.gov/2026/Dec/01/2004039413/-1/-1/0/CSA_Immediate_Actions_Push_Toward_PQC.PDF
- https://www.anthropic.com/news/joint-statement-post-quantum-cryptography
- https://words.filippo.io/nsa-advisory/
- https://www.deloitte.com/nl/en/services/consulting-risk/perspectives/quantum-computers-and-the-bitcoin-blockchain.html
- https://nvlpubs.nist.gov/nistpubs/ir/2016/NIST.IR.8105.pdf
- https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf
- https://arxiv.org/abs/1905.09749
- https://arxiv.org/abs/2505.15917
- https://arxiv.org/abs/2610.37839
- https://eprint.iacr.org/2026/2665
- https://www.ibm.com/quantum/blog/quantum-roadmap-2033
- https://www.ibm.com/quantum/roadmap
- https://csrc.nist.gov/pubs/ir/8547/final
- https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved
- https://csrc.nist.gov/pubs/ir/8545/final
- https://www.chromium.org/Home/chromium-security/quarterly-updates/
- https://support.apple.com/en-us/122756
- https://www.firefox.com/en-US/firefox/132.0/releasenotes/
- https://blog.cloudflare.com/post-quantum-visibility/
- https://openssl-library.org/news/openssl-3.5-notes/
- https://www.openssh.org/releasenotes.html
- https://www.rfc-editor.org/info/rfc8446
- https://www.rfc-editor.org/info/rfc9846
- https://www.rfc-editor.org/info/rfc6176
- https://www.rfc-editor.org/info/rfc7568
- https://www.rfc-editor.org/info/rfc8996
- https://www.rfc-editor.org/info/rfc9110
- https://www.rfc-editor.org/info/rfc8017
- https://www.rfc-editor.org/info/rfc2606
- https://github.com/bitcoin/bips/blob/master/bip-0340.mediawiki
- https://github.com/bitcoin/bips/blob/master/bip-0341.mediawiki
- https://developer.bitcoin.org/devguide/transactions.html
- https://developer.bitcoin.org/reference/transactions.html
- https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki
- https://github.com/bitcoin/bips/blob/master/bip-0361.mediawiki
- https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/
- https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks
- https://newsroom.ibm.com/2026-11-11-ibm-quantum-nighthawk-demonstrates-new-levels-of-speed-and-quality,-with-plans-to-scale-beyond-1,000-qubits-in-2027

### Reporting and analysis
- https://hackernoon.com/did-ai-break-rsa-2048-heres-what-the-evidence-actually-says
- https://www.sciencetimes.com/articles/62984/20261201/ai-encryption-scare-fades-after-rsa-rumors-new-quantum-security-risks-emerge.htm
- https://gadgetreview.com/elon-musk-claims-hes-heard-a-frontier-ai-lab-may-have-broken-rsa-2048-security
- https://www.ibtimes.co.uk/elon-musk-ai-lab-rsa-2048-encryption-rumours-1835610
- https://yourstory.com/ai-story/elon-musk-fuels-rumours-that-ai-has-cracked-rsa-encryption
- https://postquantum.com/security-pqc/sa-260-factored-gpu-devin/
- https://postquantum.com/security-pqc/rsa-896-factored-claude-gpus/
- https://www.csoonline.com/article/4256210/nsa-urges-immediate-post-quantum-shift-after-ai-labs-report-cryptography-breakthroughs.html
- https://www.cs.columbia.edu/~smb/blog/2026-12/2026-12-03.html
- https://ny1.com/nyc/all-boroughs/ap-top-news/2026/12/03/tech-companies-back-us-call-to-upgrade-encryption-systems-as-cybersecurity-fears-mount
- https://www.schneier.com/blog/archives/2026/12/
- https://thenextweb.com/news/nsa-encryption-guidance-elliptic-curves-rsa-bitcoin
- https://bitcoinmagazine.com/news/adam-back-bitcoin-quantum-under-control
- https://coinmarketcap.com/academy/article/bitcoin-nsa-quantum-advisory-adam-back
- https://en.wikipedia.org/wiki/General_number_field_sieve

Educational only, not financial advice.

---
Like this? Subscribe to DevOps for All: https://www.youtube.com/@DevOpsForAllHQ?sub_confirmation=1, star the repo, and share the video with someone who wonders what the padlock really means.
