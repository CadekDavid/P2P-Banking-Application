import mysql.connector
from mysql.connector import Error
import json
import os


class Database:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._instance._connection = None
            cls._instance._config = {}
            cls._instance.load_config()
        return cls._instance

    def load_config(self):
        try:
            base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            config_path = os.path.join(base_dir, 'config.json')

            if not os.path.exists(config_path):
                config_path = 'config.json'

            with open(config_path, 'r') as f:
                self._config = json.load(f)
                print(f"[DATABASE] Konfigurace načtena z: {config_path}")

        except FileNotFoundError:
            print("[CHYBA] Soubor config.json nenalezen! Ujistěte se, že je v kořenové složce.")
            self._config = {}
        except Exception as e:
            print(f"[CHYBA] Chyba při načítání configu: {e}")

    def get_connection(self):
        try:
            if self._connection is None or not self._connection.is_connected():
                print("[DATABASE] Připojuji se k MySQL...")
                self._connection = mysql.connector.connect(
                    host=self._config.get('host', 'localhost'),
                    user=self._config.get('user', 'root'),
                    password=self._config.get('password', ''),
                    database=self._config.get('database', 'bank_system_db')
                )

            return self._connection

        except Error as e:
            print(f"[CHYBA DB] Nepodařilo se připojit k databázi: {e}")
            return None

    def close_connection(self):
        if self._connection and self._connection.is_connected():
            self._connection.close()
            print("[DATABASE] Připojení ukončeno.")


if __name__ == "__main__":
    db = Database()
    conn = db.get_connection()
    if conn and conn.is_connected():
        print("Test připojení ÚSPĚŠNÝ!")
    else:
        print("Test připojení SELHAL.")