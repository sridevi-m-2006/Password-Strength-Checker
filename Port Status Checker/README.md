# Port Status Checker 🔍

## 📌 Project Description

The Port Status Checker is a beginner-friendly Python cybersecurity project that checks whether a specific TCP port on a target system is open or closed.

The program accepts an IP address or hostname and a port number as input. It uses Python's socket programming to attempt a connection and displays the port status.

## 🎯 Objectives

- Understand network ports and their functions.
- Learn basic TCP communication.
- Understand open and closed ports.
- Practice Python socket programming.
- Learn basic network troubleshooting.

## ✨ Features

- Accepts an IP address or hostname.
- Accepts a port number between 1 and 65535.
- Checks TCP port availability.
- Identifies open ports.
- Identifies closed or inaccessible ports.
- Provides clear status messages.
- Handles invalid hostnames and port inputs.
- Uses a connection timeout.

## 🛠️ Technologies Used

- Python 3.14.7
- Socket Module
- VS Code
- Windows PowerShell

## 📂 Project Structure

```text
Port_Status_Checker/
│
├── port_status_checker.py
├── README.md
│
└── screenshots/
    ├── open_port.png
    └── closed_port.png
```

## ▶️ How to Run the Project

1. Install Python 3.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Open the terminal.
5. Execute the following command:

```powershell
py port_status_checker.py
```

6. Enter the target IP address or hostname.
7. Enter the port number.
8. View the port status.

## 🧪 Testing

### Test 1: Open Port

Target IP: `127.0.0.1`

Port: `8000`

Output:

```text
Port 8000: OPEN
A connection was successfully established.
```

### Test 2: Closed Port

Target IP: `127.0.0.1`

Port: `9999`

Expected output, provided no service is listening:

```text
Port 9999: CLOSED or NOT ACCESSIBLE
The connection could not be established.
```

## 📚 Learning Outcomes

- Learned Python socket programming.
- Understood TCP connections.
- Learned about IP addresses and port numbers.
- Practiced checking network port availability.
- Understood basic network communication.

## ⚠️ Disclaimer

This project is developed for educational purposes only. Test only systems and ports that you own or have explicit permission to assess.

A failed connection does not always mean a port is closed; firewalls and network restrictions can also prevent connections.

## 👩‍💻 Author

Created as a beginner-level Python Cybersecurity Project.
