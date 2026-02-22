import sh_init

import sh_util

import cl_net
import sh_net

import sh_player
import cl_player


import socket
import time

import pygame


SERVER_IP = "192.168.1.55"
SERVER_PORT = 25576


def ask_for_username():
    while True:
        username = input("Enter username: ")
        if len(username) > 12:
            print("Username must be 12 characters or less")
            continue

        return username


username = ask_for_username()

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

sock.connect( (SERVER_IP, SERVER_PORT) )


net = cl_net.Net(sock, sh_net.Net.CLIENT)


def handle_net_ready(net):
    net.write_string_utf8(username)
    net.send("login")

net.add_channel_listener("net_ready", handle_net_ready)

def handle_login(net):
    success = net.read_bool()
    if not success:
        # TODO: Fix
        print("Username is already taken")

        username = ask_for_username()

        net.write_string_utf8(username)
        net.send("login")
        return



net.add_channel_listener("login", handle_login)


players = []

def handle_add_player(net):
    global LOCALPLAYER

    new_ply_username = net.read_string_utf8()
    pos = net.read_point()
    
    new_ply = cl_player.Player(new_ply_username, pos)

    if new_ply_username == username:
        LOCALPLAYER = new_ply

    players.append(new_ply)


net.add_channel_listener("add_player", handle_add_player)

def handle_player_move(net):
    username = net.read_string_utf8()
    time_moved = net.read_double()
    from_pos = net.read_point()
    to_pos = net.read_point()

    sh_player.Player.find_by_username(username).state = sh_player.PlayerMoving(time_moved, from_pos, to_pos)

net.add_channel_listener("player_move", handle_player_move)

WIDTH = 1600
HEIGHT = 900

pygame.init()
screen = pygame.display.set_mode( (WIDTH, HEIGHT) )


spongebob = pygame.image.load("spongebob.png")
spongebob = pygame.transform.scale_by(spongebob, 0.1)

background = pygame.image.load("bikini_bottom_16_9.png")


i = 0
quit_game = False
while True:
    i += 1
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            quit_game = True

        if e.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            posx = pos[0] / WIDTH * 2 - 1
            posy = (1 - pos[1] / HEIGHT) * 2 - 1

            net.write_string_utf8(username)
            net.write_double(time.time())
            net.write_point(LOCALPLAYER.pos)
            net.write_point( (posx, posy) )
            net.send("player_move")




    if quit_game: break


    screen.blit(background, (0, 0))

    for ply in players:

        match ply.state:
            case sh_player.PlayerStationary(): pass
            case sh_player.PlayerMoving(time_moved, from_pos, to_pos):
                elapsed = time.time() - time_moved

                if elapsed >= 1:
                    ply.pos = to_pos
                    ply.state = sh_player.PlayerStationary()
                else:
                    ply.pos = sh_util.lerp_point(from_pos, to_pos, elapsed)


        posx = int( (ply.pos[0] + 1)/2 * WIDTH )
        posy = HEIGHT - int( (ply.pos[1] + 1)/2 * HEIGHT )

        screen.blit(spongebob, (posx, posy))

    pygame.display.flip()
