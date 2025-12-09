import socket

# Create a TCP socket (AF_INET = IPv4, SOCK_STREAM = TCP)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(('0.0.0.0', 8080))
server.listen(1)

print("Listening on :8080")

while True:
    conn, addr = server.accept()  # Blocks until connection
    print(f"Connection from {addr}")

    # Read raw bytes from the TCP stream
    raw_data = conn.recv(4096)
    print("--- RAW BYTES ---")
    print(raw_data)
    print("--- DECODED ---")
    print(raw_data.decode('utf-8', errors='replace'))

    conn.close()
