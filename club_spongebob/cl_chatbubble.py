import pygame

import cl_player

class ChatBubble:
    def __init__(self, text, timer):
        self.text = text
        self.timer = timer
    
    def draw(self, surf, pos):
        x, y = pos

        ox = cl_player.Player.spongebob.get_width() // 2
        oy = cl_player.Player.spongebob.get_height() // 2

        x = x + ox + 25
        y = y - oy - 25
        
        _, _, text_width, text_height = ChatBubble.text_font.get_rect(self.text)

        WHITE = (255, 255, 255)
        margin = 10
        rect = pygame.Rect(x-margin, y-margin, text_width+margin*2, text_height+margin*2)
        pygame.draw.rect(surf, WHITE, rect, border_radius=5)


        ChatBubble.text_font.render_to(surf, (x, y), self.text, (0, 0, 0))


    @staticmethod
    def post_init_screen():
        ChatBubble.text_font = pygame.freetype.Font("Spongeboy Me Bob.ttf", 14)

    def __repr__(self):
        return f"ChatBubble(text={self.text})"
