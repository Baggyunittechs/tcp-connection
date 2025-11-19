# Step 1: Create socket
#socket()
# Step 2: Connect to server
#connect(("server_ip", 4444))
# Step 3: Send data
#send()
# Step 4: Receive response
#recv()
# Step 5: Close
#close()

import socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_address = input("Enter server's address: ")
client.connect((server_address, 4444))
print("connected to server ..")
while True:
    message = input("client: ")
    client.send(message.encode())
    data = client.recv(1024).decode()
    print("server: ", data)