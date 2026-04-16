import socket
import sys
s = socket.socket()
port = 1111
# to reuse the port immediately
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(('172.29.72.158', port))
s.listen(5)
print("Listening on port 1111")
try:
	while True:
		conn,addr = s.accept()
		print("connect from",addr[0],"address")
		while True:
			try:
				usr = input("Command>>")
				conn.send(usr.encode())
			except (BrokenPipeError, ConnectionResetError):
				conn.close()
				print("Client connection lost.")
				sys.exit(1)
			except:
				conn.close()
				print("Connection closed!")
				sys.exit(1)
except:
	sys.exit(1)