import sh_player

import pygame

class Player(sh_player.Player):
    spongebob = pygame.image.load("spongebob.png")
    spongebob = pygame.transform.scale_by(spongebob, 0.1)


    def __init__(self, username, _uuid, pos, is_localplayer):
        super().__init__(username, _uuid, pos)

        self.is_localplayer = is_localplayer
        self.chatbubble = None

    def draw(self, surf, pos):
        x, y = pos

        if self.is_localplayer:
            pygame.draw.circle(surf, (0, 165, 255), (x, y+25), 25, width=5)


        ox = Player.spongebob.get_width() // 2
        oy = Player.spongebob.get_height() // 2

        surf.blit(Player.spongebob, (x - ox, y - oy))


        _, _, username_width, _ = Player.username_font.get_rect(self.username)
        username_x = x - username_width // 2
        username_y = y + oy

        pygame.draw.rect(surf, (127, 127, 127), pygame.Rect(username_x, username_y, username_width, Player.username_font.size))
        Player.username_font.render_to(surf, (username_x, username_y), self.username, (255, 255, 255))

    @staticmethod
    def post_init_screen():
        Player.spongebob = Player.spongebob.convert_alpha()

        Player.username_font = pygame.freetype.Font("Spongeboy Me Bob.ttf", 14)

