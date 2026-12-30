import socket

target = "127.0.0.1"
ports = [22, 80, 443, 445, 3389, 8000]

print(f"=== Vulnerability / Port Check for {target} ===")
for port in ports:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(0.5)
        is_open = sock.connect_ex((target, port)) == 0
        state = "OPEN" if is_open else "CLOSED"
        note = "Review exposure" if is_open and port in (445, 3389) else "OK"
        print(f"Port {port}: {state} [{note}]")
