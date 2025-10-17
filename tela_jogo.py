import pygame
import pytmx 
from renderiza_mapa import Mapa
from camera import *
from player import *

class TelaJogo:
    def __init__(self, window):
        self.window = window
        self.largura, self.altura = 1440, 800

        # Carrega a imagem do fundo
        self.fundo = pygame.image.load('img/cenario_verao_extendido.png').convert()

        # Carrega o mapa inicial
        self.tmx_data = pytmx.util_pygame.load_pygame("mapas/fase1_mapa.tmx")
        self.tile_w = self.tmx_data.tilewidth
        self.tile_h = self.tmx_data.tileheight
        
        # Inicializa a lista de plataformas
        self.plataformas = []

        # Carrega as colisões do Tiled
        self.carregar_colisoes()

        # Música
        pygame.mixer.music.load('musicas_pygame/tela_jogo.mp3')
        pygame.mixer.music.play(-1)

        # Cria o jogador (posição inicial no centro da tela)
        self.player = Player(self.largura // 2, self.altura // 2)
        
        # Cria a câmera
        self.camera = Camera(self.player)
        
        # Grupos de sprites
        self.grupo_tiros = pygame.sprite.Group()
        
        # Clock para delta time
        self.clock = pygame.time.Clock()

    def carregar_colisoes(self):
        for layer in self.tmx_data.visible_layers:
            # Verifica se a camada tem a propriedade "solid"
            props_layer = getattr(layer, "properties", {})
            if props_layer.get("solid"):
                # Percorre todos os tiles dessa layer
                for x, y, gid in layer:
                    if gid == 0:  # Tile vazio
                        continue
                    rect = pygame.Rect(x * self.tile_w, y * self.tile_h, self.tile_w, self.tile_h)
                    # Cria um objeto com rect E a imagem do tile
                    tile_image = self.tmx_data.get_tile_image_by_gid(gid)
                    self.plataformas.append(type("Tile", (), {
                        "rect": rect, 
                        "image": tile_image
                    }))
    

    def desenhar(self):
        canvas = pygame.Surface((self.largura, self.altura))
        
        # Atualiza a posição da câmera
        self.camera.scroll()
        
        # Desenha o fundo com offset da câmera
        canvas.blit(self.fundo, (0 - self.camera.offset.x, 0 - self.camera.offset.y))
        
        # DESENHA OS TILES DE COLISÃO
        for bloco in self.plataformas:
            if hasattr(bloco, 'image') and bloco.image:
                canvas.blit(bloco.image, (bloco.rect.x - self.camera.offset.x, bloco.rect.y - self.camera.offset.y))
        
        # Desenha o jogador
        img_player = pygame.transform.scale(self.player.image, (100, 120))
        img_player.set_colorkey((0, 0, 0))
        canvas.blit(img_player, (self.player.rect.x - self.camera.offset.x, self.player.rect.y - self.camera.offset.y))

        
        # Desenha os tiros
        for tiro in self.grupo_tiros:
            canvas.blit(tiro.image, (tiro.rect.x - self.camera.offset.x, tiro.rect.y - self.camera.offset.y))

        # Desenha o canvas na janela
        self.window.blit(canvas, (0, 0))
        pygame.display.update()

    def update(self):
        # Calcula o delta
        delta_t = self.clock.tick(60) / 1000.0
        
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