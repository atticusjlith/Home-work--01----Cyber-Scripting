import socket

def connect():
    Mysocket = socket.socket()
    Mysocket.bind(("192.168.195.132", 8080))
    Mysocket.listen(1)
    connection, addres = Mysocket.accept()
    print("Connection established successfully", addres)

    while True:
        command = input("Shell> : ")
        if "terminate" in command:
            connection.send("terminate".encode())
            connection.close()
            break
        else:
            connection.send(command.encode())  # Send exactly what you type
            response = connection.recv(4096).decode()
            print(response)

def main():
    connect()

main()