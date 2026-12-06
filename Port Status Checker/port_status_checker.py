
import socket

def check_port(target, port):

    print("\nChecking port status...")
    print("-" * 40)

    try:
        # Create a TCP socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # Set timeout
        sock.settimeout(3)

        # Try connecting to the target port
        target = input("Enter target IP address or hostname: ")

        if result == 0:
            print(f"Port {port}: OPEN")
            print("A connection was successfully established.")
        else:
            print(f"Port {port}: CLOSED or NOT ACCESSIBLE")
            print("The connection could not be established.")

        sock.close()

    except socket.gaierror:
        print("Error: Invalid hostname or IP address.")

    except ValueError:
        print("Error: Invalid port number.")

    except socket.error as error:
        print("Network Error:", error)

    print("-" * 40)


# Main program
print("=" * 40)
print("       PORT STATUS CHECKER")
print("=" * 40)

target = input("Enter target IP address or hostname: ").strip()

try:
    port = int(input("Enter port number (1-65535): "))

    if 1 <= port <= 65535:
        check_port(target, port)
    else:
        print("Invalid port! Enter a number between 1 and 65535.")

except ValueError:
    print("Invalid input! Please enter a valid port number.")

print("\nPort checking completed!")
