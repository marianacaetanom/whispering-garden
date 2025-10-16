import pygame

vetor = pygame.math.Vector2

class Camera: # Código extraído de https://youtu.be/XmSv2V69Y7A?si=vd3xk9CGbFfp98oy (com modificações feitas pela Judite)
    def __init__(self, player):
        self.player = player
        self.offset = vetor(0, 0)
        self.offset_float = vetor(0, 0)
        self.DISPLAY_W, self.DISPLAY_H = 480, 270
        self.CONST = vetor(-self.DISPLAY_W / 2 + player.altura_player / 2, -self.DISPLAY_H / 2 + player.largura_player / 2)

    def scroll(self):
        # faz a camera seguir o jogador
        self.offset_float.x += (self.player.rect.x - self.offset_float.x + self.CONST.x)
        self.offset_float.y += (self.player.rect.y - self.offset_float.y + self.CONST.y)
        self.offset.x, self.offset.y = int(self.offset_float.x), int(self.offset_float.y)