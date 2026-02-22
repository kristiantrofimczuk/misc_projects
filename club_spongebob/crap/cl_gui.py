import pygame

import sh_events


mouse_went_down = False
mouse_went_up = False

def cb_mousebuttondown(e):
    global mouse_went_down
    mouse_went_down = True
    mouse_went_up = False

def cb_mousebuttonup(e):
    global mouse_went_up
    mouse_went_down = False
    mouse_went_up = True

sh_events.add_listener(pygame.MOUSEBUTTONDOWN, cb_mousebuttondown)
sh_events.add_listener(pygame.MOUSEBUTTONUP, cb_mousebuttonup)


HOT = None
ACTIVE = None

def button(id_


