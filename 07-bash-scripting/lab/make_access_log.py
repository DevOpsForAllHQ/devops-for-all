# -*- coding: utf-8 -*-
"""Writes the FIXED, fictional web access log used by the Bash and Python videos.

    python make_access_log.py        -> access.log (50 lines, next to this file)

Documentation IP ranges only (RFC 5737): 192.0.2.0/24, 198.51.100.0/24, 203.0.113.0/24.
The distribution is deliberate, so the on-screen pipelines give clean numbers:
  requests per IP : 14, 9, 7, 5, 4, 3, 2, 2, 1, 1, 1, 1   (top five are all different)
  status codes    : 200 x38, 404 x6, 500 x3, 301 x2, 304 x1
  404 paths       : /favicon.ico x3, /specials x2, /wp-login.php x1
Do not edit access.log by hand: change the table below and re-run.
"""
import io, os, collections

A, B, C, D, E = "203.0.113.7", "198.51.100.23", "192.0.2.10", "203.0.113.42", "192.0.2.77"
F, G, H = "198.51.100.5", "192.0.2.15", "203.0.113.99"
I, J, K, L = "198.51.100.61", "192.0.2.200", "203.0.113.150", "198.51.100.88"

SIZE = {"/": 1043, "/menu": 2310, "/about": 876, "/contact": 654, "/style.css": 412,
        "/img/logo.png": 5120, "/order": 128}
ERR = {404: 153, 500: 170, 301: 178, 304: 0}

# (ip, method, path, status) in time order
ROWS = [
 (C, "GET", "/", 200), (A, "GET", "/menu", 200), (A, "GET", "/style.css", 200),
 (B, "GET", "/", 200), (A, "GET", "/img/logo.png", 200), (B, "GET", "/menu", 200),
 (D, "GET", "/", 200), (A, "GET", "/favicon.ico", 404), (E, "GET", "/old-menu", 301),
 (E, "GET", "/menu", 200), (C, "GET", "/menu", 200), (A, "POST", "/order", 200),
 (F, "GET", "/", 200), (F, "GET", "/favicon.ico", 404), (B, "GET", "/about", 200),
 (H, "GET", "/wp-login.php", 404), (H, "GET", "/", 200), (A, "GET", "/about", 200),
 (D, "GET", "/menu", 200), (B, "POST", "/order", 500), (C, "POST", "/order", 500),
 (A, "POST", "/order", 500), (G, "GET", "/", 200), (B, "POST", "/order", 200),
 (A, "GET", "/contact", 200), (C, "POST", "/order", 200), (I, "GET", "/old-menu", 301),
 (D, "GET", "/specials", 404), (A, "GET", "/", 200), (B, "GET", "/specials", 404),
 (E, "GET", "/", 200), (J, "GET", "/", 200), (A, "GET", "/menu", 200),
 (C, "GET", "/about", 200), (B, "GET", "/contact", 200), (K, "GET", "/menu", 200),
 (A, "GET", "/style.css", 304), (D, "GET", "/about", 200), (F, "GET", "/menu", 200),
 (B, "GET", "/img/logo.png", 200), (C, "GET", "/contact", 200), (A, "POST", "/order", 200),
 (G, "GET", "/menu", 200), (E, "GET", "/favicon.ico", 404), (L, "GET", "/", 200),
 (B, "GET", "/menu", 200), (A, "GET", "/img/logo.png", 200), (D, "POST", "/order", 200),
 (C, "GET", "/", 200), (A, "GET", "/menu", 200),
]


def build():
    out, t = [], 8 * 3600 + 5
    for n, (ip, m, p, st) in enumerate(ROWS):
        size = SIZE[p] if st == 200 else ERR[st]
        out.append('%s - - [14/Mar/2026:%02d:%02d:%02d +0000] "%s %s HTTP/1.1" %d %d'
                   % (ip, t // 3600, t % 3600 // 60, t % 60, m, p, st, size))
        t += 37 + (n * 29) % 61
    return out


if __name__ == "__main__":
    lines = build()
    here = os.path.dirname(os.path.abspath(__file__))
    io.open(os.path.join(here, "access.log"), "w", encoding="ascii", newline="\n").write("\n".join(lines) + "\n")
    ips = collections.Counter(l.split()[0] for l in lines)
    st = collections.Counter(l.split()[8] for l in lines)
    p404 = collections.Counter(l.split()[6] for l in lines if l.split()[8] == "404")
    print(len(lines), "lines, longest", max(map(len, lines)))
    print(ips.most_common()); print(st.most_common()); print(p404.most_common())
    print("bytes:", sum(int(l.split()[9]) for l in lines), "last:", lines[-1])
