import socket

HOST = ''          # empty = listen on all available interfaces
PORT = 8080        # default HTTP port (can change)

# Create a TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)  # number of connections to queue
print(f"✅ Server running on http://localhost:{PORT}")

while True:
    client, addr = server.accept()
    print(f"📩 Connection from {addr}")

    request = client.recv(1024).decode('utf-8')
    print(request)  # show the HTTP request in console

    # Prepare an HTTP response
    response = """\
HTTP/1.1 200 OK
Content-Type: text/html

<h1>Hello, world! This is my HTTP server</h1>
"""
    client.sendall(response.encode('utf-8'))
    client.close()
