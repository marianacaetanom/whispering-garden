import pygame
import pytmx 
from renderiza_mapa import Mapa

class TelaJogo:
    def __init__(self, window):
        self.window = window

        largura, altura = self.window.get_size()

        # Carrega a imagem do fundo
        fundo_original = pygame.image.load('img/cenario_verao.png').convert()

        # Redimensiona o fundo
        self.fundo = pygame.transform.scale(fundo_original, (largura, altura))

        # Carrega o mapa inicial
        self.mapa = Mapa('mapas/fase1_mapa.tmx')

        # Música
        pygame.mixer.music.load('musicas_pygame/tela_jogo.mp3')
        pygame.mixer.music.play(-1)

    def desenhar(self):
        # Desenha o fundo
        self.window.blit(self.fundo, (0, 0))

        self.mapa.draw(self.window)

         

        # Atualiza a tela
        pygame.display.update()

    def update(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "sair"

        return "jogo"
