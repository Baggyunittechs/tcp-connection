#logic
#socket()
#bind(("0.0.0.0", 4444))
#listen
#client, addr = accept()
#recv().decode()
#send().encode()
#close
import socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("0.0.0.0", 4444))
server.listen(5)
print(f"listenting on port 4444........")
client, addr = server.accept()
print(f"connection from {addr}")
while True:
    data = client.recv(1024).decode()
    print("client: ", data)
    message = input("server: ")
    client.send(message.encode())