import pygame

import sh_events

class Panel:
    def __init__(self, _id, x, y, w, h, color):
        self.id = _id

        self.x = x
        self.y = y
        self.w = w
        self.h = h

        self.color = color

        self.children = []

    def draw(self, surf):
        pygame.draw.rect(surf, self.color, pygame.Rect(self.x, self.y, self.w, self.h))

        for c in self.children:
            c.draw(surf)

    def add(self, el):
        self.children.append(el)
        return el

    def point_in(self, point):
        x = self.x
        y = self.y
        x2 = self.x + self.w
        y2 = self.y + self.h

        return (point[0] >= x and point[0] <= x2) and (point[1] >= y and point[1] <= y2)

class Button:
    buttons = {}

    def __init__(self, _id, font, text, color, text_color, cb_click):
        x, y, w, h = font.get_rect(text)

        super().__init__(_id, x, y, w, h, color)

        self.font = font
        self.text = text

        self.text_color = text_color

        self.cb_click = cb_click

        buttons[_id] = self

    def __del__(self):
        del buttons[self.id]

    def draw(self, surf):
        super().draw(surf)

        self.font.render_to(surf, (self.x, self.y), self.text, self.text_color)


sh_events.add_listener(pygame.MOUSEBUTTONDOWN)
