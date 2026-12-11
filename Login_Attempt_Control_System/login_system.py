
"""Login Attempt Control System.
Passwords are stored as salted PBKDF2 hashes.
"""

import hashlib
import hmac
import os
import time
from datetime import datetime
from getpass import getpass

ITERATIONS = 600_000
MAX_ATTEMPTS = 3
LOCK_SECONDS = 5 * 60
SAME_MESSAGE = "Wrong username or password."

now = time.time  # Replaceable clock for testing


def hash_password(password, salt=None):
    """Return a random salt and PBKDF2 password hash."""
    salt = salt or os.urandom(16)

    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        ITERATIONS
    )

    return salt, digest


def password_matches(password, salt, stored_hash):
    """Compare password hashes safely."""
    return hmac.compare_digest(
        hash_password(password, salt)[1],
        stored_hash
    )


# Username -> password salt/hash and login status
users = {}


def add_user(username, password):
    """Register a user without storing the plain-text password."""
    salt, digest = hash_password(password)

    users[username] = {
        "salt": salt,
        "hash": digest,
        "failed": 0,
        "locked_until": 0.0
    }


def log_attempt(username, success):
    """Append a safe login record to the log file."""

    if username in users:
        safe_username = username
    else:
        safe_username = "unknown-user"

    result = "SUCCESS" if success else "FAILURE"

    timestamp = datetime.now().isoformat(timespec="seconds")

    with open("login_attempts.log", "a", encoding="utf-8") as log_file:
        log_file.write(
            f"{timestamp} username={safe_username} result={result}\n"
        )


def login(username, password):
    """Authenticate a user and control repeated failed attempts."""

    # 1. Unknown username
    if username not in users:
        log_attempt(username, False)
        return SAME_MESSAGE

    user = users[username]

    # 2. Check account lock
    remaining = user["locked_until"] - now()

    if remaining > 0:
        log_attempt(username, False)
        seconds = int(remaining) + 1

        return f"Account locked. Try again in {seconds} seconds."

    # 3. Check password
    if not password_matches(
        password,
        user["salt"],
        user["hash"]
    ):
        user["failed"] += 1
        log_attempt(username, False)

        if user["failed"] >= MAX_ATTEMPTS:
            user["locked_until"] = now() + LOCK_SECONDS

            return (
                f"{SAME_MESSAGE} "
                "Account locked for 300 seconds (5 minutes)."
            )

        return SAME_MESSAGE

    # 4. Successful login
    user["failed"] = 0
    user["locked_until"] = 0.0

    log_attempt(username, True)

    return "Login successful! Welcome."


if __name__ == "__main__":

    add_user("demo", "Practice-Only-Pass-1")

    print(
        "Practice user: demo. Started",
        datetime.now().isoformat(timespec="seconds")
    )

    while True:
        name = input("Username (blank to quit): ").strip()

        if not name:
            break

        password = getpass("Password: ")

        print(login(name, password))
