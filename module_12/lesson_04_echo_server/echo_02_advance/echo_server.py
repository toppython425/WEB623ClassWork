import socket

HOST = "127.0.0.1"
PORT = 50431

if __name__ == '__main__':
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as serv_socket:
        serv_socket.bind((HOST, PORT))
        serv_socket.listen()
        while True:
            print('Ожидаю соединения...')
            sock, addr = serv_socket.accept()
            with sock:
                print(f'Подключение по адресу: {addr}')
                while True:
                    try:
                        data = sock.recv(1024)
                    except ConnectionError:
                        print(f'Клиент внезапно отключился в процессе отправки данных на сервер')
                        break
                    print(f'Получено: {data}, от {addr}')
                    data = data.upper()

                    try:
                        sock.sendall(data)
                        print(f'Отправлено: {data}, по адресу: {addr}')
                    except ConnectionError:
                        print('Клиент внезапно отключился не могу отправить данные')
                        break
            print(f'Отключение по: {addr}')
