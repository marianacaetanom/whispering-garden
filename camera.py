import pygame

vetor = pygame.math.Vector2

class Camera:
    def __init__(self, player, largura_janela, altura_janela, largura_mapa, altura_mapa):
        self.player = player
        self.offset = vetor(0, 0)
        self.offset_float = vetor(0, 0)
        
        # Área visível (viewport)
        self.DISPLAY_W, self.DISPLAY_H = 960, 540
        
        # Tamanho real da janela
        self.WINDOW_W = largura_janela
        self.WINDOW_H = altura_janela
        
        # Tamanho do mapa
        self.MAP_W = largura_mapa
        self.MAP_H = altura_mapa
        
        # Constante para posicionar o player
        self.CONST = vetor(
    -self.DISPLAY_W / 2 + self.player.rect.width / 2,
    -self.DISPLAY_H / 2 + self.player.rect.height / 2
)


    def scroll(self):
        # Faz a camera seguir o jogador suavemente
        self.offset_float.x += (self.player.hitbox.x - self.offset_float.x + self.CONST.x)
        self.offset_float.y += (self.player.hitbox.y - self.offset_float.y + self.CONST.y)

        
        # Aplica limites para não mostrar fora do mapa
        # Limite horizontal
        self.offset_float.x = max(0, min(self.offset_float.x, self.MAP_W - self.DISPLAY_W))
        
        # Limite vertical
        self.offset_float.y = max(0, min(self.offset_float.y, self.MAP_H - self.DISPLAY_H))
        
        self.offset.x, self.offset.y = int(self.offset_float.x), int(self.offset_float.y)