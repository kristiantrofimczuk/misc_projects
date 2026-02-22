import threading
import socket
import pathlib
import time

import uuid
import bcrypt

import sh_net
import sv_net
import sh_storage
import sh_player
import sv_player


PORT = 25576



sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

sock.bind( (socket.gethostname(), PORT) )
sock.listen(5)


def wait_for_connections():
    while True:
        clientsock, address = sock.accept()

        net = sv_net.Net(clientsock)

        net.send("net_ready")


connection_waiter = threading.Thread(target=wait_for_connections)
connection_waiter.daemon = True
connection_waiter.start()


storage_uuids     = sh_storage.Storage(pathlib.Path("serverdata/uuids.json"), {})
storage_passwords = sh_storage.Storage(pathlib.Path("serverdata/password_hashes.json"), {})

def cb_login(net):
    username = net.read_string_utf8()
    password = net.read_bytestr()

    player_already_online = False
    if sh_player.Player.find_by_username(username):
        player_already_online = True

    _uuid = storage_uuids.data.get(username)
    if _uuid is None:
        del password

        net.write_bool(player_already_online)
        net.write_u8(1)
        net.send("login")
        return

    password_hash = storage_passwords.data[_uuid]
    password_hash = bytes.fromhex(password_hash)


    correct = bcrypt.checkpw(password, password_hash)
    del password


    def ackcb_login(_):
        add_player(username, _uuid, net)

    net.write_bool(player_already_online)
    net.write_u8(0 if correct else 2)
    net.send("login", ackcb_login)







def cb_signup(net):
    username = net.read_string_utf8()
    password = net.read_bytestr()

    # user already exists
    if username in storage_uuids.data:
        del password

        net.write_bool(False)
        net.send("signup")
        return

    _uuid = str(uuid.uuid4())
    password_hash = bcrypt.hashpw(password, bcrypt.gensalt())
    del password

    storage_uuids.data[username] = _uuid
    storage_passwords.data[_uuid] = password_hash.hex()
    
    storage_uuids.save()
    storage_passwords.save()


    def ackcb_signup(_):
        add_player(username, _uuid, net)

    net.write_bool(True)
    net.send("signup", ackcb_signup)



def add_player(username, _uuid, net):
    pos = (0, 0)
    player = sv_player.Player(username, _uuid, pos, net)

    sv_net.Net.b_write_string_utf8(username)
    sv_net.Net.b_write_string_utf8(_uuid)

    sv_net.Net.b_write_u8(0)
    sv_net.Net.b_write_point(pos)

    sv_net.Net.broadcast("add_player")


    for ply in sh_player.Player.players:
        if ply == player: continue

        net.write_string_utf8(ply.username)
        net.write_string_utf8(ply.uuid)

        match ply.state:
            case sh_player.Still():
                net.write_u8(0)
                net.write_point(ply.pos)

            case sh_player.Moving(start_time, from_pos, to_pos):
                net.write_u8(1)
                net.write_double(ply.state.start_time)
                net.write_point(from_pos)
                net.write_point(to_pos)

        net.send("add_player")




sv_net.Net.add_listener("login", cb_login)
sv_net.Net.add_listener("signup", cb_signup)



def cb_player_move(net):
    username = net.read_string_utf8()
    to_pos = net.read_point()


    ply = sh_player.Player.find_by_username(username)
    ply.state = sh_player.Moving(time.time(), ply.pos, to_pos)


    sv_net.Net.b_write_string_utf8(username)
    sv_net.Net.b_write_point(to_pos)

    # Broadcast to everyone except the original sender.
    # The original sender predicts their own movement
    sv_net.Net.broadcast("player_move", net)

sv_net.Net.add_listener("player_move", cb_player_move)

def cb_chat_message(net):
    username = net.read_string_utf8()
    text = net.read_string_utf8()
    
    #print(f"received message \"{text}\" from <{username}>")

    sv_net.Net.b_write_string_utf8(username)
    sv_net.Net.b_write_string_utf8(text)

    sv_net.Net.broadcast("chat_message")

sv_net.Net.add_listener("chat_message", cb_chat_message)


while True:
    sh_net.Net.lock.acquire()

    for ply in sh_player.Player.players:
        ply.update_pos()

    sh_net.Net.lock.release()
