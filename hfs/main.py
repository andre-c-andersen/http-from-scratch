import logging
import os
import socket
from hfs.headers import read_headers
from hfs.utils.env import load_env

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger(__name__)

load_env()

# Create a TCP socket (AF_INET = IPv4, SOCK_STREAM = TCP)
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
if os.getenv("DEBUG", "false").lower() == "true":
    # Restart server quickly after crash during development
    logger.info("Running in DEBUG mode: enabling SO_REUSEADDR")
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind(('0.0.0.0', 8080))
server.listen(1)

logger.info("Listening on :8080")


def main():
    while True:
        conn, addr = server.accept()  # Blocks until connection
        logger.info(f"Connection from {addr}")
        headers = read_headers(conn)
        logger.info(headers)
        conn.close()

if __name__ == '__main__':
    main()
