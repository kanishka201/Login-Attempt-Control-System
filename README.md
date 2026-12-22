
# Login Attempt Control System

## Project Overview

The Login Attempt Control System is a Python-based security application designed to protect user accounts from repeated unauthorized login attempts.

The system allows users to register and log in securely. If a user enters an incorrect password three consecutive times, the account is automatically locked for five minutes.

## Features

- Secure password hashing using PBKDF2-HMAC SHA-256.
- Random salt generation for password protection.
- Maximum of three incorrect login attempts.
- Automatic account locking for five minutes.
- Automatic reset of failed attempts after successful login.
- Same error message for invalid usernames and passwords.
- Login activity tracking with timestamps.
- Password input hidden during registration and login.

## Technologies Used

- Python 3
- hashlib
- hmac
- os
- time
- datetime
- getpass

## Project Structure

```text
Login-Attempt-Control-System/
│
├── login_system.py
├── login_logs.txt
├── README.md
└── .gitignore
```

## How to Run

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project folder

```bash
cd Login-Attempt-Control-System
```

### Step 3: Run the Python program

```bash
python login_system.py
```

## Login Security Rules

1. Users must register before logging in.
2. Passwords are stored as salted hashes.
3. Three consecutive incorrect password attempts lock the account.
4. The account remains locked for five minutes.
5. Correct login resets the failed attempt counter.
6. Every login attempt is recorded in a log file.

## Testing Results

| Test Case | Expected Result |
|---|---|
| User registration | Successful |
| Correct password | Login successful |
| First wrong attempt | Failure recorded |
| Second wrong attempt | Failure recorded |
| Third wrong attempt | Account locked |
| Correct password during lock | Login refused |
| Login activity | Recorded in log file |

## Security Implementation

- PBKDF2-HMAC is used for secure password hashing.
- Random salts protect stored password hashes.
- hmac.compare_digest() is used for secure hash comparison.
- Account lockout helps prevent repeated password guessing.
- Generic error messages prevent username enumeration.

## Limitations

- User information is stored in memory and is reset when the application closes.
- This is an educational demonstration and is not intended as a production authentication service.

## Future Enhancements

- Database integration for persistent user storage.
- Password recovery functionality.
- Graphical user interface.
- Email notifications for suspicious login attempts.

## Author

Developed as a Python Security Project.

---

**Login Attempt Control System**
