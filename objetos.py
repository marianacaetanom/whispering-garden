import pygame
from player import *

class Espinho():
    def __init__(self,canvas):
        self.img = pygame.transform.scale(pygame.image.load('img/espinho.png'), (10, 10))
        self.x = 0
        self.y = 0
        self.player = Player()

    def desenha(self, canvas):
        canvas.blit(self.img, (self.x, self.y))

    def colisao(self, pos_player_x, pos_player_y):
        if pos_player_x == self.x and pos_player_y == self.y:
            self.player.vida -= 1
        

class Moeda:
    def __init__(self):
        self.img_moedas = pygame.image.load('img/moeda.png').convert_alpha()
        self.img_moedas = pygame.transform.scale(self.img_moedas, (30,30))

        self.qnt_moedas_coletadas = 0

        self.pos_moedas = [
            (46 *24, 25 *24),
            (62 *24, 21 *24),
            (74 *24, 14 *24),
            (82 *24, 23 *24),
            (111 *24, 19 *24),
            (116 *24, 24 *24),
            (134 *24, 24 *24),
            (143 *24, 19 *24),
            (174 *24, 19 *24),
            (195 *24, 18 *24),
            (217 *24, 24 *24),
            (240 *24, 19 *24),
            (260 *24, 23 *24),
            (271 *24, 15 *24)
        ]

        # lista de rects das moedas (hitboxes)
        self.hitboxes = []
        w, h = self.img_moedas.get_size()
        for pos in self.pos_moedas:
            # cria rect com topleft em pos
            rect = pygame.Rect(pos[0], pos[1], w, h)
            # se quiser deixar hitbox menor que a imagem:
            hitbox = pygame.Rect(rect.x, rect.y, int(w * 0.9), int(h * 0.9))
            # centraliza a hitbox no rect da imagem (opcional)
            hitbox.center = rect.center
            self.hitboxes.append(hitbox)

    def draw(self, surface):
        # desenha apenas as moedas que ainda existem (hitbox presente)
        for hb in self.hitboxes:
            # desenhar imagem usando o centro do hitbox
            img_rect = self.img_moedas.get_rect(center=hb.center)
            surface.blit(self.img_moedas, img_rect)

    def coletar_por_indice(self, index):
        # remover moeda coletada
        if 0 <= index < len(self.hitboxes):
            self.hitboxes.pop(index)
            self.qnt_moedas_coletadas += 1

            som_moeda = pygame.mixer.Sound('sons_pygame/moeda.mp3')
            som_moeda.set_volume(0.2)
            som_moeda.play()