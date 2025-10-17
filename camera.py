import pygame

vetor = pygame.math.Vector2

class Camera:
    def __init__(self, player, largura_janela, altura_janela):
        self.player = player
        self.offset = vetor(0, 0)
        self.offset_float = vetor(0, 0)
        
        # Área visível (viewport) - área dentro do retângulo vermelho
        self.DISPLAY_W, self.DISPLAY_H = 960, 540  # Ajuste esses valores conforme necessário
        
        # Tamanho real da janela
        self.WINDOW_W = largura_janela
        self.WINDOW_H = altura_janela
        
        # Constante para centralizar o player
        self.CONST = vetor( -self.DISPLAY_W / 2 + player.largura_player / 2, -355)

    def scroll(self):
        # Faz a camera seguir o jogador suavemente
        self.offset_float.x += (self.player.rect.x - self.offset_float.x + self.CONST.x)
        self.offset_float.y += (self.player.rect.y - self.offset_float.y + self.CONST.y)
        self.offset.x, self.offset.y = int(self.offset_float.x), int(self.offset_float.y)