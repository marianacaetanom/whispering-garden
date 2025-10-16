import pygame
from player import *

class Espinho():
    def __init__(self,canvas):
        self.img = pygame.transform.scale(pygame.image.load('img/espinho.png'), (10, 10))
        self.x = 0
        self.y = 0

    def desenha(self, canvas):
        canvas.blit(self.img, (self.x, self.y))

    def colisao(self, pos_player_x, pos_player_y):
        if pos_player_x == self.x and pos_player_y == self.y:
            Player.vida -= 1
        