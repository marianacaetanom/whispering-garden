import pygame
import pytmx 
from renderiza_mapa import Mapa
from camera import *
from player import Player
from os import path
import jogo
from inimigos import *
from objetos import *

class TelaJogo:
    def __init__(self, window):
        self.window = window
        self.largura, self.altura = 1440, 800

        # Carrega a imagem do fundo
        img_fundo = pygame.image.load('img/cenario_verao_extendido.png').convert()
        self.fundo = pygame.transform.scale(img_fundo, (7200, 816))

        # Carrega o mapa inicial
        self.tmx_data = pytmx.util_pygame.load_pygame("mapas/fase1_mapa.tmx")
        self.tile_w = self.tmx_data.tilewidth
        self.tile_h = self.tmx_data.tileheight
        
        # Calcula o tamanho total do mapa
        self.largura_mapa = self.tmx_data.width * self.tile_w
        self.altura_mapa = self.tmx_data.height * self.tile_h
        
        # Inicializa a lista de plataformas
        self.plataformas = []

        # Carrega as colisões do Tiled
        self.carregar_colisoes()

        # Música
        pygame.mixer.music.load('sons_pygame/tela_jogo.mp3')
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)

        # Estabelece a pasta que contem as figuras e sons.
        img_dir = path.join(path.dirname(__file__), 'img')

        # Carrega spritesheet
        self.player_sheet = pygame.image.load(path.join(img_dir, 'player_spritesheet.png')).convert_alpha()

        # Cria Sprite do jogador
        self.player = Player(self.player_sheet)
        
        # Cria grupos de sprites
        self.all_sprites = pygame.sprite.Group()
        self.all_sprites.add(self.player)
        self.grupo_tiros = pygame.sprite.Group()

        # Carrega inimigos
        self.pos_mariposa = [
            [82, 18],
            [142, 14],
            [181, 23],
            [249, 24],
            [130, 20],
            [215, 25]
        ]
        self.pos_caracol = [
            [88, 20],
            [198, 21],
            [225, 29],
            [256, 22],
            [275, 29],
            [134, 16],
            [120, 20]
        ]
        self.pos_sapo = [
            [133, 29],
            [158, 29],
            [179, 29],
            [71, 29]
        ]
        self.inimigos = self.carregar_inimigos()
        
        # Cria a câmera passando o player, dimensões da janela E do mapa
        self.camera = Camera(self.player, self.largura, self.altura, self.largura_mapa, self.altura_mapa)

        # moedas
        self.moedas = Moeda()

        # espinhos
        self.espinhos = Espinho()

        # vidas
        self.vidas = pygame.image.load('img/coracao.png')
        self.vidas = pygame.transform.scale(self.vidas, (30, 30))

        # fonte para escritos
        self.fonte_moedas = pygame.font.Font(None, 30)
        
        # Clock para delta time
        self.clock = pygame.time.Clock()

        #Sistema de pontuação
        self.pontos = 0
        self.tempo_inicio = pygame.time.get_ticks()
        self.pontos_por_moeda = 10
        self.pontos_por_inimigo = 50
    
    def calcular_pontuacao_final(self):
        """Calcula a pontuação final do jogador"""
        tempo_jogado = (pygame.time.get_ticks() - self.tempo_inicio) // 1000  # em segundos
        bonus_tempo = max(0, 300 - tempo_jogado) * 2  # Bonus por completar rápido
        
        pontuacao_final = (
            self.pontos + 
            bonus_tempo + 
            (self.moedas.qnt_moedas_coletadas * self.pontos_por_moeda)
        )
        
        return pontuacao_final, tempo_jogado
        # Porta encantada
        self.porta_img_fechada = pygame.image.load('img/porta_encantada.png').convert_alpha()
        self.porta_img_aberta = pygame.image.load('img/porta_encantada_aberta.png').convert_alpha()

        # Posição da porta (fim do mapa)
        self.porta_pos_x = 284 * 24  
        self.porta_pos_y = 24 * 24  
        self.porta_largura = 5 * 24 
        self.porta_altura = 6 * 24 

        # Hitbox da porta
        self.porta_hitbox = pygame.Rect(
            self.porta_pos_x, 
            self.porta_pos_y, 
            self.porta_largura, 
            self.porta_altura
        )

        # Distância para abrir a porta
        self.distancia_abertura = 8 * 24
        self.som_vitoria_fase = 0

    def carregar_inimigos(self):
        inimigos_lista = []
        
        for pos in self.pos_caracol:
            caracol = Caracol(pos[0] * 24, pos[1] * 24)
            inimigos_lista.append(caracol)
            self.all_sprites.add(caracol)

        for pos in self.pos_mariposa:
            mariposa = Mariposa(pos[0] * 24, pos[1] * 24)
            inimigos_lista.append(mariposa)
            self.all_sprites.add(mariposa)
        
        for pos in self.pos_sapo:
            sapo = Sapo(pos[0] * 24, pos[1] * 24)
            inimigos_lista.append(sapo)
            self.all_sprites.add(sapo)
        
        return inimigos_lista

    def carregar_colisoes(self): # Feito com Deepseek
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
        # Cria uma superfície menor (área visível)
        canvas = pygame.Surface((self.camera.DISPLAY_W, self.camera.DISPLAY_H))
        
        # Atualiza a posição da câmera
        self.camera.scroll()
        
        # Desenha o fundo com offset da câmera
        canvas.blit(self.fundo, (0 - self.camera.offset.x, 0 - self.camera.offset.y))

        
        # desenha os tiles de colisao
        for bloco in self.plataformas:
            if hasattr(bloco, 'image') and bloco.image:
                canvas.blit(bloco.image, (bloco.rect.x - self.camera.offset.x, bloco.rect.y - self.camera.offset.y))

        # desenha as moedas
        for hb in self.moedas.hitboxes:
            img_rect = self.moedas.img_moedas.get_rect(center=(hb.centerx - self.camera.offset.x, hb.centery - self.camera.offset.y))
            canvas.blit(self.moedas.img_moedas, img_rect)
        
        # desenha moedas coletadas
        canvas.blit(self.moedas.img_moedas, (10, 50))
        # Cria o texto da contagem de moedas
        texto_moedas = f"{self.moedas.qnt_moedas_coletadas}"
        render_moedas = self.fonte_moedas.render(texto_moedas, True, (224, 158, 1))  # Amarelo
        canvas.blit(render_moedas, (43, 56))

        # desenha as vidas
        i = 10
        j = 0
        while j < self.player.vida:
            canvas.blit(self.vidas, (i, 10))
            i += 30
            j += 1
        
        # desenha os inimigos
        for inimigo in self.inimigos:
            if inimigo.vivo:
                if hasattr(inimigo, 'direcao') and inimigo.direcao == -1:
                    img_flipada = pygame.transform.flip(inimigo.image, True, False)
                    canvas.blit(img_flipada, (inimigo.rect.x - self.camera.offset.x, inimigo.rect.y - self.camera.offset.y))
                else:
                    canvas.blit(inimigo.image, (inimigo.rect.x - self.camera.offset.x, inimigo.rect.y - self.camera.offset.y))
        

        # desenha os espinhos
        for hb in self.espinhos.hitboxes:
            img_rect = self.espinhos.img.get_rect(center=(hb.centerx - self.camera.offset.x, hb.centery - self.camera.offset.y))
            canvas.blit(self.espinhos.img, img_rect)

        # Desenha a porta encantada
        distancia_player_porta = abs(self.player.hitbox.centerx - self.porta_hitbox.centerx)

        if distancia_player_porta <= self.distancia_abertura:
            # Porta aberta
            img_rect = self.porta_img_aberta.get_rect()
            img_rect.midbottom = (self.porta_hitbox.centerx - self.camera.offset.x, self.porta_hitbox.bottom - self.camera.offset.y)
            canvas.blit(self.porta_img_aberta, img_rect)

            self.som_vitoria_fase += 1

            if self.som_vitoria_fase == 1:
                som_vitoria_fase = pygame.mixer.Sound('sons_pygame/vitoria_fase.mp3')
                som_vitoria_fase.set_volume(0.4)
                som_vitoria_fase.play(0)
        else:
            # Porta fechada 
            img_rect = self.porta_img_fechada.get_rect()
            img_rect.midbottom = (self.porta_hitbox.centerx - self.camera.offset.x, self.porta_hitbox.bottom - self.camera.offset.y)
            canvas.blit(self.porta_img_fechada, img_rect)

        # Desenha o jogador
        if not self.player.direita:
            img_flipada = pygame.transform.flip(self.player.image, True, False)
            canvas.blit(img_flipada, (self.player.rect.x - self.camera.offset.x, self.player.rect.y - self.camera.offset.y))
        else:
            canvas.blit(self.player.image, (self.player.rect.x - self.camera.offset.x, self.player.rect.y - self.camera.offset.y))
        
        # Desenha os tiros
        for tiro in self.grupo_tiros:
            canvas.blit(tiro.image, (tiro.rect.x - self.camera.offset.x, tiro.rect.y - self.camera.offset.y))

        # Escala o canvas para o tamanho da janela (efeito zoom)
        canvas_escalado = pygame.transform.scale(canvas, (self.largura, self.altura))
        
        # Desenha o canvas escalado na janela
        self.window.blit(canvas_escalado, (0, 0))
        
        # Atualiza a tela
        pygame.display.update()

    def update(self):
        # Calcula o delta
        delta_t = self.clock.tick(60) / 1000.0
        
        # Captura teclas pressionadas
        keys_pressed = pygame.key.get_pressed()

        if self.player.hitbox.y >= 900:
            return 'sair'
        
        if self.player.hitbox.x >= 7150:
            self.player.hitbox.x = 7149

        if self.player.hitbox.x <= 11:
            self.player.hitbox.x = 12

        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "sair"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "sair"
                
            if (event.type == pygame.KEYDOWN and event.key == pygame.K_LEFT) or (event.type == pygame.KEYDOWN and event.key == pygame.K_a):
                self.player.state = self.player.andando
            if (event.type == pygame.KEYUP and event.key == pygame.K_LEFT) or (event.type == pygame.KEYUP and event.key == pygame.K_a):
                self.player.state = self.player.parado

            if (event.type == pygame.KEYDOWN and event.key == pygame.K_RIGHT) or (event.type == pygame.KEYDOWN and event.key == pygame.K_d):
                self.player.state = self.player.andando
            if (event.type == pygame.KEYUP and event.key == pygame.K_RIGHT) or (event.type == pygame.KEYUP and event.key == pygame.K_d):
                self.player.state = self.player.parado
                

            if (event.type == pygame.KEYDOWN and event.key == pygame.K_UP) or (event.type == pygame.KEYDOWN and event.key == pygame.K_w):
                self.player.state = self.player.pulando
            if (event.type == pygame.KEYUP and event.key == pygame.K_UP) or (event.type == pygame.KEYUP and event.key == pygame.K_w):
                self.player.state = self.player.pulando

            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                self.player.state = self.player.atacando
            if event.type == pygame.KEYUP and event.key == pygame.K_SPACE:
                self.player.state = self.player.parado

        # Atualiza o jogador
        self.player.update(keys_pressed, self.plataformas, self.grupo_tiros)
        
        # Atualiza os inimigos
        for inimigo in self.inimigos:
            if inimigo.vivo:
                inimigo.update(self.player, self.plataformas)
        
        # Atualiza os tiros
        self.grupo_tiros.update(delta_t, self.altura, self.largura)

        for tiro in list(self.grupo_tiros): 
            for bloco in self.plataformas:
                if tiro.rect.colliderect(bloco.rect):
                    tiro.kill()
                    break

        # Verifica colisão entre tiros e inimigos
        for tiro in self.grupo_tiros:
            for inimigo in self.inimigos:
                if inimigo.vivo and tiro.rect.colliderect(inimigo.hitbox):
                    inimigo.tomar_dano(1)
                    tiro.kill()
                    #Adiciona pontos ao matar inimigo
                    self.pontos += self.pontos_por_inimigo
                    break

        # Verifica colisão entre jogador e inimigos 
        for inimigo in self.inimigos:
            if inimigo.vivo and self.player.hitbox.colliderect(inimigo.hitbox):
                levou_dano = self.player.tomar_dano(1)
                if levou_dano:
                    som_dano = pygame.mixer.Sound('sons_pygame/dano.mp3')
                    som_dano.set_volume(0.5)
                    som_dano.play()
                    if self.player.vida <= 0:
                        return 'sair'
                    
        # verifica colisão com espinhos
        index_espinho = self.player.hitbox.collidelist(self.espinhos.hitboxes)
        if index_espinho != -1:
            levou_dano = self.player.tomar_dano(1)
            if levou_dano:
                som_dano = pygame.mixer.Sound('sons_pygame/dano.mp3')
                som_dano.set_volume(0.5)
                som_dano.play()
                if self.player.vida <= 0:
                    return 'sair'

        # Verifica colisão com moedas
        index = self.player.hitbox.collidelist(self.moedas.hitboxes)
        if index != -1:
            self.moedas.coletar_por_indice(index)
            # adiciona pontuação ao coletar moedas
            self.pontos += self.pontos_por_moeda

        # if self.player.hitbox.colliderect(self.porta_hitbox):
            # LEMBRAR: Implementar a lógica para mudar de fase
            # return proxima_fase


        return "jogo"