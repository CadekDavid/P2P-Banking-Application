import socket


class BankEngine:
    def __init__(self):
        pass

    def get_my_ip(self):
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(('8.8.8.8', 1))
            IP = s.getsockname()[0]
        except Exception:
            IP = '127.0.0.1'
        finally:
            s.close()
        return IP

    def process_command(self, command_str):
        try:
            parts = command_str.strip().split()
            if not parts:
                return "ER Empty command"

            cmd = parts[0].upper()
            if cmd == "BC":
                my_ip = self.get_my_ip()
                return f"BC {my_ip}"

            else:
                return "ER Unknown command"

        except Exception as e:
            return f"ER System error: {str(e)}"