import pygame

class EventListener:
    listeners = {}

    def __init__(self, event_type, callback):
        self.event_type = event_type
        self.callback = callback

        if event_type not in EventListener.listeners:
            EventListener.listeners[event_type] = set()

        self.enable()

    def enable(self):
        EventListener.listeners[self.event_type].add(self)

    def disable(self):
        EventListener.listeners[self.event_type].remove(self)

    @staticmethod
    def process_events(ui_manager):
        for e in pygame.event.get():
            if e.type == pygame.QUIT: return True

            ui_manager.process_events(e)

            if e.type not in EventListener.listeners: continue

            # Copy to prevent an error where the set gets modified during the loop
            listeners = EventListener.listeners[e.type].copy()
            for listener in listeners:
                listener.callback(e)

            return False

def add_listener(event_type, callback):
    if event_type not in event_listeners:
        event_listeners[event_type] = []

    event_listeners[event_type].append(callback)
