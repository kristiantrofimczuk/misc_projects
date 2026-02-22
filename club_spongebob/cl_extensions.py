import pygame_gui

import cl_events


# For some reason the bind method is only defined on UIButton
# even though it's useful for other elements
# https://github.com/MyreMylar/pygame_gui/blob/main/pygame_gui/elements/ui_button.py#L362
def bind(self, event_type, callback):
    try:
        self.event_listeners
    except AttributeError:
        self.event_listeners = []
    
    def wrapper(e):
        if e.ui_element != self: return
        callback(e)

    listener = cl_events.EventListener(event_type, wrapper)
    self.event_listeners.append(listener)

def kill(self):

    try:
        # NOTE: maybe clear the list as well
        for listener in self.event_listeners:
            listener.disable()
    except AttributeError: pass

    original_kill(self)

pygame_gui.core.UIElement.bind = bind

original_kill = pygame_gui.core.UIElement.kill
pygame_gui.core.UIElement.kill = kill
 
