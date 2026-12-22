
import hashlib
import hmac
import os
import time
import getpass
from datetime import datetime

# Login security settings
MAX_ATTEMPTS = 3
LOCK_TIME = 300  # 5 minutes

# Store user information
users = {}

# Store failed login attempts
failed_attempts = {}

# Store locked accounts
locked_accounts = {}


# Generate secure password hash
def hash_password(password):

    salt = os.urandom(16)

    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        200000
    )

    return salt, password_hash


# Verify entered password
def verify_password(password, salt, stored_hash):

    new_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode(),
        salt,
        200000
    )

    return hmac.compare_digest(new_hash, stored_hash)


# Register a new user
def register_user(username, password):

    if username in users:
        print("Username already exists!")
        return

    salt, password_hash = hash_password(password)

    users[username] = {
        "salt": salt,
        "password_hash": password_hash
    }

    failed_attempts[username] = 0

    print("User registered successfully!")


# Record login attempts
def log_attempt(username, status):

    current_time = datetime.now().strftime(
        "%Y-%m-%d %H:%M:%S"
    )

    with open("login_logs.txt", "a") as file:

        file.write(
            f"Time: {current_time} | "
            f"Username: {username} | "
            f"Status: {status}\n"
        )


# Login function with account locking
def login_user(username, password):

    # Check account lock
    if username in locked_accounts:

        remaining = locked_accounts[username] - time.time()

        if remaining > 0:

            print(
                f"Account locked! Try again in "
                f"{int(remaining) + 1} seconds."
            )

            log_attempt(username, "Failure")
            return False

        else:

            del locked_accounts[username]
            failed_attempts[username] = 0

    # Verify username and password
    if username in users:

        user = users[username]

        if verify_password(
            password,
            user["salt"],
            user["password_hash"]
        ):

            print("Login successful!")

            failed_attempts[username] = 0

            log_attempt(username, "Success")

            return True

    # Invalid username or password
    print("Invalid username or password!")

    log_attempt(username, "Failure")

    if username in users:

        failed_attempts[username] += 1

        print(
            "Failed attempts:",
            failed_attempts[username]
        )

        # Lock account after 3 wrong attempts
        if failed_attempts[username] >= MAX_ATTEMPTS:

            locked_accounts[username] = (
                time.time() + LOCK_TIME
            )

            print("Account locked for 5 minutes!")

    return False


# Main program
def main():

    print("\n===================================")
    print("    LOGIN ATTEMPT CONTROL SYSTEM")
    print("===================================")

    print("\nSecurity system initialized successfully!")

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            print("\n--- USER REGISTRATION ---")

            username = input("Enter username: ")

            password = getpass.getpass(
                "Create password: "
            )

            register_user(username, password)

        elif choice == "2":

            print("\n--- USER LOGIN ---")

            username = input("Enter username: ")

            password = getpass.getpass(
                "Enter password: "
            )

            login_user(username, password)

        elif choice == "3":

            print("\nThank you for using our system!")
            print("Application closed successfully.")

            break

        else:

            print("Invalid choice! Please try again.")


# Start the application
if __name__ == "__main__":

    main()
