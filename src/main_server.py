import socket
import threading
from bank_engine import BankEngine

HOST = '0.0.0.0'
PORT = 65525


def handle_client(client_socket, client_address, engine):
    print(f"[NOVÉ PŘIPOJENÍ] {client_address} se připojil.")

    try:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break

            request = data.decode('utf-8').strip()
            print(f"[{client_address}] Příkaz: {request}")

            response = engine.process_command(request)
            print(f"[{client_address}] Odpověď: {response}")

            client_socket.sendall(response.encode('utf-8'))

    except ConnectionResetError:
        print(f"[{client_address}] Spojení násilně ukončeno klientem.")
    finally:
        client_socket.close()
        print(f"[ODPOJENÍ] {client_address} ukončil spojení.")


def start_server():
    engine = BankEngine()
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"--- BANK P2P NODE BĚŽÍ ---")
    print(f"IP Adresa: {engine.get_my_ip()}")
    print(f"Port: {PORT}")
    print(f"Čekám na příkazy z Putty...")

    while True:
        client_sock, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(client_sock, addr, engine))
        thread.start()
        print(f"[AKTIVNÍ SPOJENÍ] {threading.active_count() - 1}")


if __name__ == "__main__":
    start_server()