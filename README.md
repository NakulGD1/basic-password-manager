# Basic Password Manager (Python + AES-256)
A simple command-line password manager built with Python that allows you to securely store and retrieve passwords using AES-256 encryption. Designed for learning purposes and beginners.

## Features
- Encrypts passwords with AES-256 (CBC mode)
- Stores entries in a JSON file (`vault_basic.json`)
- Master password protects your vault
- Simple command-line interface
- Basic error handling

## Requirements
- Python 3.8+
- Libraries:
  - `pycryptodome`

Install dependencies with:

```sh
pip install pycryptodome
```

How to Use
Clone this repository:
git clone https://github.com/your-username/basic-password-manager.git
cd basic-password-manager

Run the program:
```sh
python password_manager.py
```

Follow the menu:
```sh
=== BASIC PASSWORD MANAGER ===
1. Add password
2. Get password
3. Exit
=============================
```

Add password: Store a new password with a name.

Get password: Retrieve a password by its entry name.

Exit: Quit the program.


## How It Works

Master password is hashed with SHA-256 to generate an encryption key.

Passwords are encrypted using AES-256 in CBC mode.

Vault is stored in vault_basic.json in a human-readable format but encrypted.


## Security Notes

This is a basic implementation for learning purposes.

## For real-world usage:

Use a stronger key derivation function (e.g., PBKDF2, scrypt).

Consider using a database or secure storage.

Add multi-factor authentication.


## Project Structure

basic-password-manager/

│

├── password_manager.py  # Main Python script

├── vault_basic.json     # Encrypted vault file (created automatically)

├── README.md            # This file

License
MIT License
