import threading
import socket
import time
import os
import random
import pathlib


os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "1"
import pygame
import pygame_gui


import sh_net
import sh_util
import sh_timer
import sh_player
import cl_player
import cl_chatbubble
import cl_events

login_blocker = threading.Event()


login_or_signup = sh_util.prompt_until_valid("""1. Login
2. Sign up
""", "Answer must be 1 or 2", lambda inp: inp in ("1", "2"))


def send_credentials():
    global localplayer_username

    localplayer_username = sh_util.prompt_until_valid("Enter username: ", "Username must be 12 characters or less", lambda inp: len(inp) <= 12)
    password = input("Enter password: ")

    net.write_string_utf8(localplayer_username)

    # TODO: encrypt this
    net.write_bytestr(password.encode("utf-8"))
    del password

    net.send({"1": "login", "2": "signup"}[login_or_signup])


def cb_net_ready(_): send_credentials()

def cb_login(_):
    # whether or not a player with that username is already logged in
    player_already_online = net.read_bool()
    error = net.read_u8()

    if player_already_online:
        print("That user is already logged in")

        if error == 1:
            print("No user with that name exists")
        elif error == 2:
            print("Incorrect password")

        send_credentials(net)
        return

    # OK
    if error == 0:
        login_blocker.set()


def cb_signup(_):
    success = net.read_bool()

    if success:
        login_blocker.set()
        return

    print("Username already taken")
    send_credentials(net)


sh_net.Net.add_listener("net_ready", cb_net_ready)
sh_net.Net.add_listener("login", cb_login)
sh_net.Net.add_listener("signup", cb_signup)


LOCALPLAYER = None
def cb_add_player(_):
    global localplayer_username

    new_player_username = net.read_string_utf8()
    _uuid               = net.read_string_utf8()


    state_tag = net.read_u8()

    if state_tag == 0:
        state = sh_player.Still()
        pos = net.read_point()
    elif state_tag == 1:
        start_time = net.read_double()
        from_pos = net.read_point()
        to_pos = net.read_point()
        state = sh_player.Moving(start_time, from_pos, to_pos)

        pos = None


    is_localplayer = new_player_username == localplayer_username

    sh_net.Net.lock.acquire()

    ply = cl_player.Player(new_player_username, _uuid, pos, is_localplayer)
    ply.state = state

    global LOCALPLAYER
    if is_localplayer:
        LOCALPLAYER = ply

    sh_net.Net.lock.release()

sh_net.Net.add_listener("add_player", cb_add_player)


def cb_player_move(_):
    username = net.read_string_utf8()
    to_pos   = net.read_point()

    ply = sh_player.Player.find_by_username(username)
    ply.state = sh_player.Moving(time.time(), ply.pos, to_pos)

sh_net.Net.add_listener("player_move", cb_player_move)

def cb_chat_message(_):
    username = net.read_string_utf8()
    text = net.read_string_utf8()

    ply = sh_player.Player.find_by_username(username)

    if not ply: return

    print(f"[CHAT] <{username}>: {text}")

    ply.chatbubble = cl_chatbubble.ChatBubble(text)
    def cb_chatbubble_expire():
        ply.chatbubble = None
    # TODO: Locking?
    sh_timer.Timer.simple(5, cb_chatbubble_expire)


sh_net.Net.add_listener("chat_message", cb_chat_message)


sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect( ("192.168.1.55", 25576) )

net = sh_net.Net(sock)

login_blocker.wait()


WIDTH  = 1600
HEIGHT = 900

pygame.init()
screen = pygame.display.set_mode( (WIDTH, HEIGHT) )


# resources
cl_player.Player.post_init_screen()
cl_chatbubble.ChatBubble.post_init_screen()

background = pygame.image.load("bikini_bottom_16_9.png")
background = background.convert()


# GUI
ui_manager = pygame_gui.UIManager( (WIDTH, HEIGHT) )

#button = pygame_gui.elements.UIButton(
#    relative_rect=pygame.Rect(WIDTH//2, HEIGHT//2, 200, 100),
#    text="Test Button",
#    manager=ui_manager,
#    command=lambda: print("pressed!")
#)

chatbox = pygame_gui.elements.UIForm(
    pygame.Rect(0, HEIGHT-150, WIDTH, 150),
    {"Chat": "short_text"},
    ui_manager
)

def cb_ui_form_submitted(e):
    text = e.form_values["Chat"]

    net.write_string_utf8(localplayer_username)
    net.write_string_utf8(text[:255])
    net.send("chat_message")

cl_events.add_listener(pygame_gui.UI_FORM_SUBMITTED, cb_ui_form_submitted)


def cb_mousebuttondown(e):
    if not LOCALPLAYER: return
    if e.button != 1: return

    pos = pygame.mouse.get_pos()

    x = pos[0] / WIDTH * 2 - 1
    y = (1 - pos[1] / HEIGHT) * 2 - 1

    net.write_string_utf8(LOCALPLAYER.username)
    net.write_point( (x, y) )
    net.send("player_move")

    # clientside prediction
    LOCALPLAYER.state = sh_player.Moving(time.time(), LOCALPLAYER.pos, (x, y))

cl_events.add_listener(pygame.MOUSEBUTTONDOWN, cb_mousebuttondown)

clock = pygame.time.Clock()
while True:
    dt = clock.tick(60) / 1000

    sh_net.Net.lock.acquire()

    if cl_events.process_events(ui_manager): break
    ui_manager.update(dt)

    screen.blit(background, (0, 0))

    for ply in sh_player.Player.players:
        ply.update_pos()

        x =          int( (ply.pos[0] + 1) / 2 * WIDTH  )
        y = HEIGHT - int( (ply.pos[1] + 1) / 2 * HEIGHT )

        ply.draw(screen, (x, y))

        if ply.chatbubble:
            ply.chatbubble.draw(screen, (x, y))


    ui_manager.draw_ui(screen)

    pygame.display.flip()

    sh_net.Net.lock.release()



