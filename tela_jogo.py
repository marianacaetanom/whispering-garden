import pygame
import pytmx 
from renderiza_mapa import Mapa
from camera import *
from player import *

class TelaJogo:
    def __init__(self, window):
        self.window = window

        self.largura, self.altura = self.window.get_size()

        # Carrega a imagem do fundo
        fundo_original = pygame.image.load('img/cenario_verao.png').convert()

        # Redimensiona o fundo
        self.fundo = pygame.transform.scale(fundo_original, (self.largura, self.altura))

        # Carrega o mapa inicial
        self.mapa = Mapa('mapas/fase1_mapa.tmx')

        # Música
        pygame.mixer.music.load('musicas_pygame/tela_jogo.mp3')
        pygame.mixer.music.play(-1)

        # Cria o jogador (posição inicial no centro da tela)
        self.player = Player(self.largura // 2, self.altura // 2)
        
        # Cria a câmera
        self.camera = Camera(self.player)
        
        # Grupos de sprites
        self.grupo_tiros = pygame.sprite.Group()
        
        # Plataformas (você precisa criar suas plataformas aqui)
        self.plataformas = []  # Adicione suas plataformas aqui

    def desenhar(self):
        canvas = pygame.Surface((self.largura, self.altura))
        
        # Atualiza a posição da câmera
        self.camera.scroll()
        
        # Desenha o fundo com offset da câmera
        canvas.blit(self.fundo, (0 - self.camera.offset.x, 0 - self.camera.offset.y))
        
        # Desenha o jogador com offset da câmera
        canvas.blit(self.player.image, (self.player.rect.x - self.camera.offset.x, self.player.rect.y - self.camera.offset.y))
        
        # Desenha os tiros com offset da câmera
        for tiro in self.grupo_tiros:
            canvas.blit(tiro.image, (tiro.rect.x - self.camera.offset.x, tiro.rect.y - self.camera.offset.y))
        
        self.mapa.draw(self.window)

        # Desenha o canvas na janela
        self.window.blit(canvas, (0, 0))

        # Atualiza a tela
        pygame.display.update()

    def update(self):
        # Calcula o delta
        delta_t = self.clock.tick(60) / 1000.0 if hasattr(self, 'clock') else 1/60
        if not hasattr(self, 'clock'):
            self.clock = pygame.time.Clock()
        
        # Captura teclas pressionadas
        keys_pressed = pygame.key.get_pressed()
        
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    return "sair"

        # Atualiza o jogador
        self.player.update(keys_pressed, self.plataformas, self.grupo_tiros)
        
        # Atualiza os tiros
        self.grupo_tiros.update(delta_t, self.altura, self.largura)

        return "jogo"