import pygame

class TelaJogo:
    def __init__(self, window):
        self.window = window
        
        # Música
        pygame.mixer.music.load('musicas_pygame/tela_jogo.mp3')
        pygame.mixer.music.play(-1)
    
    def desenhar(self):
        pygame.display.update()
        
    def update(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"

        return "jogo"