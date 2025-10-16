import pygame

class SpriteSheet(): # Código extraído de https://www.youtube.com/watch?v=M6e3_8LHc7A
    def __init__(self, imagem):
        self.sheet = imagem

    def obter_imagem(self, frame, x, y, largura, altura, escala):
        imagem = pygame.Surface((largura, altura)).convert_alpha()
        imagem.blit(self.sheet, (0, 0), (x, y, largura, altura))
        imagem = pygame.transform.scale(imagem, (largura * escala, altura * escala))
        imagem.set_colorkey((0, 0, 0))
        return imagem