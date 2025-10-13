import pygame

class TelaJogo:
    def __init__(self, window):
        self.window = window

        pygame.mixer.music.play()
             
    def desenhar(self):
        pygame.display.update()
        
    def update(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"

        return "jogo"