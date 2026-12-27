import socket

HOST = "127.0.0.1"
PORT = 50431

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
    sock.connect((HOST, PORT))
    while True:
        data_to_send = input('Ваше сообщение: ')
        data_bytes = data_to_send.encode()
        sock.sendall(data_bytes)
        data_bytes_received = sock.recv(1024)
        data_received = data_bytes_received.decode()
        print(f"Получено: {data_received}")