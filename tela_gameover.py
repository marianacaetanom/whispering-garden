import pygame

class TelaGameOver:
    def __init__(self, window):
        self.window = window

        # Música
        pygame.mixer.music.load('sons_pygame/game_over.mp3')
        pygame.mixer.music.set_volume(0.4)
        pygame.mixer.music.play(0)

    def desenhar(self):
        pygame.display.update()
        
    def update(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    return "inicio"
                if evento.key == pygame.K_ESCAPE:
                    return "sair"
                
        return "gameover"