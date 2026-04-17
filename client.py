#!/usr/bin/env python3
import socket
s = socket.socket()
port = 1111
try:
	s.connect(('172.29.72.158', port))
	while True:
		try:
			out = s.recv(4096).decode()
			if out == "":
				s.close()
				print("Connection Closed!")
				break
			else:
				print("Received>>", out)
				usr = input("Message>>")
				s.send(usr.encode())
		except:
			print("Connection Closed!")
			break
except Exception as e:
	s.close()
	print("Server down!")