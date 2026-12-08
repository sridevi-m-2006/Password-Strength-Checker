
"""Password-based File Protection Utility."""

import argparse
import hashlib
import sys
import os
import base64

from getpass import getpass
from pathlib import Path

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

SALT_SIZE = 16
ITERATIONS = 600_000


def sha256_of(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def derive_key(password, salt):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=ITERATIONS
    )

    key = kdf.derive(password.encode("utf-8"))
    return base64.urlsafe_b64encode(key)


def encrypt_file(path):
    path = Path(path)

    salt = os.urandom(SALT_SIZE)
    password = getpass("Enter password for encryption: ")

    if not password:
        sys.exit("Error: Password cannot be empty.")

    key = derive_key(password, salt)

    data = path.read_bytes()
    encrypted_data = Fernet(key).encrypt(data)

    output_path = Path(str(path) + ".enc")

    if output_path.exists():
        sys.exit(f"Error: Output already exists: {output_path}")

    output_path.write_bytes(salt + encrypted_data)

    print("Encryption successful!")
    print("Encrypted file:", output_path)


def decrypt_file(path):
    path = Path(path)

    encrypted_data = path.read_bytes()

    if len(encrypted_data) <= SALT_SIZE:
        sys.exit("Error: Invalid encrypted file.")

    salt = encrypted_data[:SALT_SIZE]
    token = encrypted_data[SALT_SIZE:]

    password = getpass("Enter password for decryption: ")

    if not password:
        sys.exit("Error: Password cannot be empty.")

    key = derive_key(password, salt)

    try:
        decrypted_data = Fernet(key).decrypt(token)
    except InvalidToken:
        sys.exit("Decryption failed: Wrong password or corrupted file.")

    # Write the output only after successful decryption.
    if path.suffix == ".enc":
        output_path = path.with_suffix("")
    else:
        output_path = Path(str(path) + ".dec")

    if output_path.exists():
        sys.exit(f"Error: Output already exists: {output_path}")

    output_path.write_bytes(decrypted_data)

    print("Decryption successful!")
    print("Decrypted file:", output_path)


def main():
    parser = argparse.ArgumentParser(
        description="Encrypt or decrypt a file with a password."
    )

    parser.add_argument(
        "command",
        choices=["encrypt", "decrypt", "hash"]
    )

    parser.add_argument("file")

    args = parser.parse_args()

    if not Path(args.file).is_file():
        sys.exit(f"File not found: {args.file}")

    if args.command == "hash":
        print(sha256_of(args.file), args.file)

    elif args.command == "encrypt":
        encrypt_file(args.file)

    else:
        decrypt_file(args.file)


if __name__ == "__main__":
    main()
