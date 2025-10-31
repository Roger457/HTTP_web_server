import socket
HOST, PORT = '', 8080
server = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
server.bind((HOST,PORT))
server.listen(1)
print("servering on port",PORT)

while True:
    client, addr = server.accept()
    request = client.recv(1024).decode('utf-8')
    print(request)
    response = b"HTTP/1.1 200 OK\nContent-Type: text/html\n<h1>Hello, world! This is my HTTP server</h1>"
    client.sendall(response)
    client.close()
