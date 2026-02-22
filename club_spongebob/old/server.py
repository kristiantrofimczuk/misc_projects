import socket
import threading

from time import sleep

from shared import packets
from shared import player


#IP = "192.168.1.55"
PORT = 25576


class ServerPlayer(player.Player):
    def __init__(self, username, pos, socket):
        super().__init__(username, pos)
        self.socket = socket

players = []

def broadcast(msg):
    for ply in players: ply.socket.sendall(msg)

def handle_login(clientsock, msg):
    username_bytes_len = msg[1]
    username_bytes = msg[2:2+username_bytes_len]
    username = username_bytes.decode("utf-8")

    ply = ServerPlayer(username, (0, 0), clientsock)
    players.append(ply)

    broadcast(packets.STC_PACKET_PLAYERJOIN.to_bytes() + username_bytes_len.to_bytes() + username_bytes + player.pos_to_bytes( (0, 0) ))


def connection(clientsock, address):
    print(f"Connection from address {address}")
    while True:
        msg = clientsock.recv(1024)
        
        if len(msg) == 0: continue

        if msg[0] == packets.CTS_PACKET_LOGIN:
            handle_login(clientsock, msg)

        print(msg)



sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

#sock.bind( (IP, PORT) )
sock.bind( (socket.gethostname(), PORT) )
sock.listen(5)

while True:
    clientsock, address = sock.accept()

    connection_thread = threading.Thread(target=connection, args=(clientsock, address))
    #threads.append(connection_thread)

    connection_thread.daemon = True

    connection_thread.start()

