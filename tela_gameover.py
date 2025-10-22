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
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "sair"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:  # R = Restart
                    return "registro"
                if event.key == pygame.K_p:  # P = Pontuações
                    return "ranking"
                if event.key == pygame.K_ESCAPE:
                    return "inicio"
        return "gameover"