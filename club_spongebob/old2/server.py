import sh_init

import sh_util

import sh_net
import sv_net

import sh_player
import sv_player

import socket
import threading
import time


PORT = 25576


players = []


def handle_player_move(net):
    username = net.read_string_utf8()
    time_moved = net.read_double()
    from_pos = net.read_point()
    to_pos = net.read_point()

    sh_player.Player.find_by_username(username).state = sh_player.PlayerMoving(time_moved, from_pos, to_pos)

    broadcast_msg = sh_net.NetData()

    broadcast_msg.write_string_utf8(username)
    broadcast_msg.write_double(time_moved)
    broadcast_msg.write_point(from_pos)
    broadcast_msg.write_point(to_pos)

    sv_net.Net.broadcast("player_move", broadcast_msg)

def handle_login(net):
    username = net.read_string_utf8()
    for ply in players:
        if username != ply.username: continue

        net.write_bool(False)
        net.send("login")
    
    net.write_bool(True)
    net.send("login")
    

    new_player = sv_player.Player(username, (0, 0), net)
    players.append( new_player )


    broadcast_msg = sh_net.NetData()
    broadcast_msg.write_string_utf8(new_player.username)
    broadcast_msg.write_point(new_player.pos)
    sv_net.Net.broadcast("add_player", broadcast_msg)


    net.add_channel_listener("player_move", handle_player_move)

    #for ply in players:
    #    ply.net.write_string_utf8(new_player.username)
    #    ply.net.write_point(new_player.pos)

    #    ply.net.send("add_player")


sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)


sock.bind( (socket.gethostname(), PORT) )
sock.listen(5)

def wait_for_connections():
    while True:
        clientsock, address = sock.accept()

        net = sv_net.Net(clientsock, sh_net.Net.SERVER)

        net.add_channel_listener("login", handle_login)


        net.send("net_ready")

connection_waiter = threading.Thread(target=wait_for_connections)
connection_waiter.daemon = True
connection_waiter.start()

while True:
    for ply in players:
        match ply.state:
            case sh_player.PlayerStationary(): pass
            case sh_player.PlayerMoving(time_moved, from_pos, to_pos):
                elapsed = time.time() - ply.state.time_moved

                if elapsed >= 1:
                    ply.pos = to_pos
                    ply.state = sh_player.PlayerStationary()
                    continue

                ply.pos = sh_util.lerp_point(from_pos, to_pos, elapsed)


