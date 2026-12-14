import errno
import socket

target_ip = input("Enter the target IP address: ")
start_port = int(input("Enter the starting port number: "))
end_port = int(input("Enter the ending port number: "))

open_ports = 0
closed_ports = 0
filtered_ports = 0

if not (1 <= start_port <= end_port <= 65535):
    print("Invalid port range.")
    raise SystemExit

for port in range(start_port, end_port + 1):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1)

        try:
            result = s.connect_ex((target_ip, port))
            if result == 0:
                print(f"\nPort {port} is open.")
                open_ports += 1
            
            elif result == errno.ECONNREFUSED:
                closed_ports += 1
            
            elif result == errno.ETIMEDOUT:
                filtered_ports += 1
            
            else:
                print(f"Port {port} returned error code {result}.")

        finally:
            s.close()


print("\n----- Scan Summary -----")
print(f"Total open_ports: {open_ports}")
print(f"Total closed ports: {closed_ports}")
print(f"Total timed-out ports: {filtered_ports}")

            
