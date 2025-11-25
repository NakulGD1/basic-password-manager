import json
import os
import hashlib
import base64
from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes

VAULT_FILE = "vault_basic.json"
def get_key(master_password):
    return hashlib.sha256(master_password.encode()).digest()

# ------- AES CBC ENCRYPT ----------
def encrypt_text(key, plaintext):
    plaintext = plaintext.encode()
    # pad to 16 bytes
    while len(plaintext) % 16 != 0:
        plaintext += b' '

    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    ciphertext = cipher.encrypt(plaintext)

    return base64.b64encode(iv + ciphertext).decode()

# ------- AES CBC DECRYPT ----------
def decrypt_text(key, ciphertext_b64):
    raw = base64.b64decode(ciphertext_b64)
    iv = raw[:16]
    ciphertext = raw[16:]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = cipher.decrypt(ciphertext)
    return plaintext.decode().strip()

# ------- LOAD / SAVE VAULT ----------
def load_vault():
    if not os.path.exists(VAULT_FILE):
        return {}
    with open(VAULT_FILE, "r") as f:
        return json.load(f)

def save_vault(v):
    with open(VAULT_FILE, "w") as f:
        json.dump(v, f, indent=2)

# ------- MAIN FUNCTIONS ----------
def add_password():
    master = input("Master password: ")
    key = get_key(master)
    name = input("Entry name: ")
    pwd = input("Password to store: ")
    enc = encrypt_text(key, pwd)
    vault = load_vault()
    vault[name] = enc
    save_vault(vault)
    print("Password saved!")

def get_password():
    master = input("Master password: ")
    key = get_key(master)
    name = input("Entry name to retrieve: ")
    vault = load_vault()
    if name not in vault:
        print("Entry not found!")
        return
    enc = vault[name]
    try:
        pwd = decrypt_text(key, enc)
        print("Password:", pwd)
    except:
        print("Wrong master password!")

def show_menu():
    print("\n=== BASIC PASSWORD MANAGER ===")
    print("1. Add password")
    print("2. Get password")
    print("3. Exit")
    print("=============================\n")

while True:
    show_menu()
    choice = input("Choice: ")
    if choice == "1":
        add_password()
    elif choice == "2":
        get_password()
    elif choice == "3":
        break
    else:
        print("Invalid choice!")
