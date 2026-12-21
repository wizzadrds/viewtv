import socket
infos=socket.getaddrinfo("host.docker.internal",45957,socket.AF_INET,socket.SOCK_STREAM)
if not infos:
    raise RuntimeError("no ipv4")
addr=infos[0][4]
s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.settimeout(3)
s.connect(addr)
s.sendall(b"VIEWTV-0055-REACH")
ack=s.recv(64)
print("ADDR="+addr[0])
print(ack.decode("ascii"))
s.close()
