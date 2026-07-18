# SecureCrypt-Python
A Python-based encryption and decryption tool for securing messages using Fernet symmetric encryption.
# SecureCrypt 🔐

SecureCrypt is a Python-based encryption and decryption tool designed to protect messages using secure symmetric encryption.

## Features
- Generate a secure encryption key automatically
- Encrypt messages using Fernet encryption
- Decrypt encrypted messages with the correct key
- Simple command-line interface
- Error handling for invalid encrypted data

## Technologies Used
- Python
- Cryptography Library (Fernet)

## How It Works
The program creates a unique encryption key and uses it to transform readable messages into encrypted text. The same key is required to decrypt the message and recover the original content.

## Installation

Install the required library:

```bash
pip install cryptography
