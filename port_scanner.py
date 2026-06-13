import socket

def scan_ports():

    target = "127.0.0.1"

    ports = [21,22,23,25,53,80,443,3306]

    open_ports = []

    for port in ports:

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(1)

        result = sock.connect_ex(
            (target, port)
        )

        if result == 0:
            open_ports.append(port)

        sock.close()

    return open_ports


if __name__ == "__main__":

    print(scan_ports())
