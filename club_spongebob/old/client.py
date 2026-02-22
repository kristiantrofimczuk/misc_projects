import socket

import pygame

from shared import packets
from shared import player



WIDTH = 1600
HEIGHT = 900

SERVER_IP = "192.168.1.55"
SERVER_PORT = 25576

def login(sock, username):
    username_bytes = username.encode("utf-8")
    username_bytes_len = len(username_bytes)
    sock.sendall(packets.CTS_PACKET_LOGIN.to_bytes() + username_bytes_len.to_bytes() + username_bytes)

while True:
    username = input("Enter username: ")
    if len(username) > 12:
        print("Username must be 12 characters or less")
        continue
    break


sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#sock.setblocking(False)

sock.connect((SERVER_IP, SERVER_PORT))


login(sock, username)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))

spongebob = pygame.image.load("spongebob.png")
spongebob = pygame.transform.scale_by(spongebob, 0.1)

bikini_bottom = pygame.image.load("bikini_bottom_16_9.png")

class ClientPlayer(player.Player):
    def __init__(self, username, pos):
        super().__init__(username, pos)

players = []
def handle_playerjoin(msg):
    username_bytes_len = msg[1]
    username_bytes = msg[2:2+username_bytes_len]
    username = username_bytes.decode("utf-8")

    pos_bytes = msg[2+username_bytes_len:2+username_bytes_len+2]
    pos = player.bytes_to_pos(pos_bytes)

    players.append( ClientPlayer(username, pos) )


quit_game = False
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            quit_game = True

        if e.type == pygame.KEYDOWN and e.key == pygame.K_q:
            quit_game = True

    if quit_game: break


    msg = sock.recv(1024)
    if len(msg) > 0:
        if msg[0] == packets.STC_PACKET_PLAYERJOIN:
            handle_playerjoin(msg)

    screen.blit(bikini_bottom, (0, 0))

    for ply in players:
        pos = ply.pos
        posx = (128 + pos[0]) / (128 + 127)
        posy = (128 + pos[1]) / (128 + 127)

        posx *= WIDTH
        posy *= HEIGHT

        screen.blit(spongebob, (posx, posy))

    pygame.display.flip()

