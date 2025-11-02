# no changes required for this script

import os
from pathlib import Path
from cryptography.fernet import Fernet

DATA_DIR = Path(__file__).resolve().parents[1] / "victim_data"
KEY_FILE = Path(__file__).resolve().parents[1] / "Encryption" / "key.key"
ENCRYPTED_EXT = ".enc"

def load_key():
    return open(KEY_FILE, "rb").read()

def decrypt_file(file_path, fernet):
    with open(file_path, "rb") as file:
        encrypted_data = file.read()
    decrypted = fernet.decrypt(encrypted_data)
    original_path = Path(str(file_path).replace(ENCRYPTED_EXT, ""))
    with open(original_path, "wb") as file:
        file.write(decrypted)
    os.remove(file_path)

def main():
    key = load_key()
    fernet = Fernet(key)

    for root, _, files in os.walk(DATA_DIR):
        for file in files:
            if file.endswith(ENCRYPTED_EXT):
                full_path = Path(root) / file
                decrypt_file(full_path, fernet)
                print(f"[+] Decrypted: {full_path}")

if __name__ == "__main__":
    main()
