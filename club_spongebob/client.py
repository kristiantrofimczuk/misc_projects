import threading
import socket

import pygame
import pygame_gui

import sh_net
import cl_menu
import cl_events

WIDTH = 1600
HEIGHT = 900

pygame.init()

screen = pygame.display.set_mode( (WIDTH, HEIGHT) )
ui_manager = pygame_gui.UIManager( (WIDTH, HEIGHT) )





cl_menu.show_server_list(ui_manager, WIDTH, HEIGHT)

clock = pygame.time.Clock()
while True:
    dt = clock.tick(60) / 1000

    if cl_events.EventListener.process_events(ui_manager): break
    ui_manager.update(dt)

    match cl_menu.current_menu:
        case cl_menu.ServerList():
            screen.fill( (0, 0, 0) )
        case cl_menu.ConnectionFailed():
            screen.fill( (0, 0, 0) )
        case cl_menu.EditServer():
            screen.fill( (0, 0, 0) )
        case cl_menu.Credentials(_):
            screen.fill( (0, 0, 0) )
        case cl_menu.Gameplay(net):
            pass


    ui_manager.draw_ui(screen)

    pygame.display.flip()
