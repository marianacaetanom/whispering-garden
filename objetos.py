import pygame
from player import *

class Espinho():
    def __init__(self, posicoes_espinhos=None):
        self.img = pygame.transform.scale(pygame.image.load('img/espinho.png'), (24, 24))
        
        # Se não forem passadas posições, usa as padrão da fase 1
        if posicoes_espinhos is None:
            posicoes_espinhos = [
                [238, 29], [239, 29], [240, 29], [241, 29], [107, 23], [148, 22]
            ]

        # lista de rects dos espinhos (hitboxes)
        self.hitboxes = []
        w, h = self.img.get_size()
        for pos in posicoes_espinhos:
            # Multiplica por 24 para converter coordenadas de tile para pixels
            x = pos[0] * 24
            y = pos[1] * 24
            # cria rect com topleft em pos
            rect = pygame.Rect(x, y, w, h)
            # hitbox do mesmo tamanho da imagem
            hitbox = pygame.Rect(rect.x, rect.y, int(w * 1), int(h * 1))
            # centraliza a hitbox no rect da imagem (opcional)
            hitbox.center = rect.center
            self.hitboxes.append(hitbox)

    def desenha(self, canvas):
        # Desenha cada espinho usando suas hitboxes
        for hb in self.hitboxes:
            img_rect = self.img.get_rect(center=hb.center)
            canvas.blit(self.img, img_rect)
        

class Moeda:
    def __init__(self, posicoes_moedas=None):
        self.img_moedas = pygame.image.load('img/moeda.png').convert_alpha()
        self.img_moedas = pygame.transform.scale(self.img_moedas, (30, 30))

        self.qnt_moedas_coletadas = 0

        # Se não forem passadas posições, usa as padrão da fase 1
        if posicoes_moedas is None:
            posicoes_moedas = [
                [46, 25], [62, 21], [74, 14], [82, 23], [111, 19],
                [116, 24], [134, 24], [143, 19], [174, 19], [195, 18],
                [217, 24], [240, 19], [260, 23], [271, 15]
            ]

        # lista de rects das moedas (hitboxes)
        self.hitboxes = []
        w, h = self.img_moedas.get_size()
        for pos in posicoes_moedas:
            # Converte coordenadas de tile para pixels
            x = pos[0] * 24
            y = pos[1] * 24
            # cria rect com topleft em pos
            rect = pygame.Rect(x, y, w, h)
            # se quiser deixar hitbox menor que a imagem:
            hitbox = pygame.Rect(rect.x, rect.y, int(w * 0.9), int(h * 0.9))
            # centraliza a hitbox no rect da imagem (opcional)
            hitbox.center = rect.center
            self.hitboxes.append(hitbox)
        self.hitboxes_iniciais = self.hitboxes.copy()

    def reiniciar(self):
        self.qnt_moedas_coletadas = 0
        self.hitboxes = self.hitboxes_iniciais.copy()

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