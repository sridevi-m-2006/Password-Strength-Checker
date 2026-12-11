\# Login Attempt Control System



\## Project Overview



The Login Attempt Control System is a beginner-friendly cybersecurity project developed using Python. It demonstrates secure password storage, login attempt monitoring, and account locking to protect against repeated incorrect login attempts.



\## Features



\- \*\*Password Hashing:\*\* Uses PBKDF2-HMAC with SHA-256 and a random 16-byte salt.

\- \*\*Secure Comparison:\*\* Uses `hmac.compare\_digest()` to compare password hashes.

\- \*\*Login Attempt Limit:\*\* Allows a maximum of 3 incorrect login attempts.

\- \*\*Account Locking:\*\* Locks an account for 5 minutes after 3 consecutive incorrect attempts.

\- \*\*Lock Duration:\*\* Displays the remaining lock time.

\- \*\*Counter Reset:\*\* Resets the failed attempt counter after a successful login.

\- \*\*Generic Error Message:\*\* Displays the same error message for unknown usernames and incorrect passwords.

\- \*\*Login Logging:\*\* Records timestamps, usernames, and login success or failure without storing passwords.

\- \*\*Multiple Users:\*\* Maintains separate login attempt counters for different users.



\## Technologies Used



\- Python 3

\- hashlib

\- hmac

\- os

\- time

\- datetime

\- getpass



\## Project Files



```text

Login\_Attempt\_Control\_System/

│

├── login\_skeleton.py

├── test\_login.py

├── README.md

├── README.txt

├── logging\_notes.md

├── test\_plan.md

└── login\_attempts.log

```



Note: `login\_attempts.log` is generated when login attempts are recorded.



\## How to Run



\### 1. Requirements



\- Python 3 installed.

\- Windows PowerShell or a terminal.



\### 2. Run the Login System



Open PowerShell in the project folder and execute:



```powershell

py .\\login\_skeleton.py

```



\### 3. Practice Login Credentials



Username:



```text

demo

```



Practice password:



```text

Practice-Only-Pass-1

```



These credentials are for local demonstration only. Do not use them for real accounts.



\### 4. Run the Tests



Execute:



```powershell

py .\\test\_login.py

```



\## Test Results



All 10 test cases passed successfully.



| Test | Description | Result |

|---|---|---|

| 1 | Correct login | PASSED |

| 2 | Two incorrect attempts | PASSED |

| 3 | Successful login resets counter | PASSED |

| 4 | Account locks after three failures | PASSED |

| 5 | Correct password refused during lock | PASSED |

| 6 | Login succeeds after lock expires | PASSED |

| 7 | Same error for unknown username and wrong password | PASSED |

| 8 | Salted password hash storage | PASSED |

| 9 | Login logging without passwords | PASSED |

| 10 | Other users can log in independently | PASSED |



\*\*Final Result: ALL 10 TESTS PASSED SUCCESSFULLY!\*\*



\## Security Concepts Learned



\- Password hashing and salting

\- PBKDF2 key derivation

\- Secure password comparison

\- Brute-force attack prevention

\- Account lockout mechanisms

\- Authentication monitoring

\- Security event logging

\- Basic Python security programming



\## Disclaimer



This project is created for educational and cybersecurity learning purposes. It is a local practice implementation and is not intended for production authentication systems.



\## Author



Developed as part of a cybersecurity internship project.



