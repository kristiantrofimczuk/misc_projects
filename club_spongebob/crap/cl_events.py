import pygame

event_listeners = {}

def process_events(ui_manager):
    for e in pygame.event.get():
        if e.type == pygame.QUIT: return True

        ui_manager.process_events(e)

        if e.type not in event_listeners: continue

        for callback in event_listeners[e.type]:
            callback(e)

        return False

def add_listener(event_type, callback):
    if event_type not in event_listeners:
        event_listeners[event_type] = []

    event_listeners[event_type].append(callback)
