# Password Strength Checker 🔐

## 📌 Project Description
The Password Strength Checker is a beginner-friendly Python cybersecurity project that evaluates the strength of a password based on different security criteria.

It checks password length, uppercase letters, lowercase letters, numbers, and special characters. Based on these checks, it classifies passwords as WEAK, MEDIUM, or STRONG and provides suggestions to improve password security.

## 🎯 Objectives
- Understand basic password security.
- Learn Python programming concepts.
- Identify weak and strong passwords.
- Encourage users to create stronger passwords.

## ✨ Features
- Checks password length.
- Detects uppercase letters (A-Z).
- Detects lowercase letters (a-z).
- Checks for numbers (0-9).
- Identifies special characters.
- Calculates a security score out of 6.
- Classifies passwords as WEAK, MEDIUM, or STRONG.
- Provides suggestions to improve password security.

## 🛠️ Technologies Used
- Python 3.14.7
- Regular Expressions (re module)
- VS Code

## 📂 Project Structure

```text
Password_Strength_Checker/
│
├── password_strength_checker.py
├── README.md
└── screenshots/
    ├── strong_password.png
    └── weak_password.png
```

## ▶️ How to Run the Project

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Run the following command:

```bash
py password_strength_checker.py
```

6. Enter a password to check its strength.

## 📊 Password Strength Classification

| Score | Strength |
|---|---|
| 0–3 | WEAK |
| 4–5 | MEDIUM |
| 6 | STRONG |

## 🧪 Sample Testing

### Test 1: Strong Password
Input: `Cyber@2026Secure`

Output:
- Password Length: 16
- Security Score: 6/6
- Password Strength: STRONG

### Test 2: Weak Password
Input: `hello`

Output:
- Password Length: 5
- Security Score: 1/6
- Password Strength: WEAK

## 📸 Screenshots

Screenshots of the program execution are available in the screenshots folder.

## 📚 Learning Outcomes
- Learned Python conditional statements.
- Practiced functions and loops.
- Understood regular expressions.
- Learned basic password security concepts.
- Developed a simple cybersecurity tool.

## ⚠️ Disclaimer
This project is created for educational purposes only. It is a basic password strength checker and does not guarantee complete password security. Do not enter real or sensitive passwords into this demonstration program.

## 👩‍💻 Author
Created as a beginner-level Python Cybersecurity Project.
