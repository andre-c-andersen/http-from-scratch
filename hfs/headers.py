from _socket import SocketType

from hfs.utils.collections import CaseInsensitiveDict


def read_header_bytes(conn: SocketType) -> bytes:
    header = b""
    while True:
        byte = conn.recv(1)
        if not byte:
            break  # Connection closed
        header += byte
        if header.endswith(b"\r\n\r\n"):
            break
    return header

def read_headers(conn: SocketType) -> CaseInsensitiveDict:
    header_bytes = read_header_bytes(conn)
    header_text = header_bytes.decode('iso-8859-1')  # HTTP headers are ISO-8859-1 encoded
    header_lines = header_text.split("\r\n")

    headers = CaseInsensitiveDict()
    for line in header_lines[1:]:  # Skip the request line
        if not line:
            continue
        key, _, value = line.partition(":")
        headers[key.strip()] = value.strip()

    return headers
