import pygame

class TelaInicial:
    def __init__(self, window):
        self.window = window

        # Música
        pygame.mixer.music.load('musicas_pygame/tela_inicial_musica.mp3')
        pygame.mixer.music.play(-1)

    def desenhar(self):
        pygame.display.update()
        
    def update(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type == pygame.KEYDOWN and evento.key == pygame.K_SPACE:
                return "jogo"
            
        return "inicio"