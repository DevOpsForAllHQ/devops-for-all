import socket
s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("0.0.0.0", 9090))
s.listen()
kept = []
while True:
    conn, addr = s.accept()
    kept.append(conn)          # bug: never conn.close()
