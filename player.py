import pygame
from spritesheet import SpriteSheet

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        #adiciona vida
        self.vida = 3

        # Carrega sprite sheet
        self.sprite_sheet_imagem = pygame.image.load("img/player_spritesheet.png").convert_alpha()

        self.sprite_sheet = SpriteSheet(self.sprite_sheet_imagem)
        self.altura_player = 30
        self.largura_player = 10

        # Configurações de animação
        self.frame_index = 0
        self.vel_animacao = 0.1
        self.last_update = pygame.time.get_ticks()
        
        # Estados do player
        self.parado = True
        self.andando = False
        self.pulando = False
        self.direita = True 
        
        # Frames de animação
        self.frames = {
            'parado': [
                self.sprite_sheet.obter_imagem(4, 0, 0, 100, 105, 3),  # frame 4
                self.sprite_sheet.obter_imagem(5, 0, 0, 100, 105, 3)   # frame 5
            ],
            'andando': [
                self.sprite_sheet.obter_imagem(1, 0, 0, 100, 105, 3),  # frame 1
                self.sprite_sheet.obter_imagem(3, 0, 0, 100, 105, 3),  # frame 3
                self.sprite_sheet.obter_imagem(4, 0, 0, 100, 105, 3)   # frame 4
            ],
            'pulando': [
                self.sprite_sheet.obter_imagem(2, 0, 0, 100, 105, 3)   # frame 2
            ]
        }

        # Frame inicial
        self.image = self.frames['parado'][0]
        self.rect = self.image.get_rect(center=(x, y))

        # Física
        self.vel_x = 0
        self.vel_y = 0
        self.velocidade = 5
        self.pulo_forca = -15
        self.gravidade = 1
        self.no_chao = False

        # Sistema de tiro
        self.ultimo_tiro = 0
        self.cooldown_tiro = 500 

    def atualizar_animacao(self): # Referência: https://www.youtube.com/watch?v=G8MYGDf_9ho
        t1 = pygame.time.get_ticks()
        
        # Verifica se precisa atualizar o frame
        if t1 - self.last_update > self.vel_animacao * 1000: 
            self.last_update = t1
            
            # Diz qual animação usar
            if self.pulando:
                animacao = 'pulando'
            elif self.andando:
                animacao = 'andando'
            else:
                animacao = 'parado'
            
            # Atualiza frame index
            self.frame_index += 1
            if self.frame_index >= len(self.frames[animacao]):
                self.frame_index = 0
            
            # Atualiza imagem
            self.image = self.frames[animacao][self.frame_index]
            
            # Inverte a imagem
            if not self.direita:
                self.image = pygame.transform.flip(self.image, True, False)
                self.image.set_colorkey((0, 0, 0))

    def gravidade_queda(self):
        self.vel_y += self.gravidade
        if self.vel_y > 20:
            self.vel_y = 20

    def pular(self):
        if self.no_chao:
            self.vel_y = self.pulo_forca
            self.no_chao = False
            self.pulando = True

    def colisao_horizontal(self, plataformas):
        for bloco in plataformas:
            if self.rect.colliderect(bloco.rect):
                if self.vel_x > 0:  # Movendo para direita
                    self.rect.right = bloco.rect.left
                if self.vel_x < 0:  # Movendo para esquerda
                    self.rect.left = bloco.rect.right

    def colisao_vertical(self, plataformas):
        self.no_chao = False
        for bloco in plataformas:
            if self.rect.colliderect(bloco.rect):
                if self.vel_y > 0:  # Caindo
                    self.rect.bottom = bloco.rect.top
                    self.vel_y = 0
                    self.no_chao = True
                    self.pulando = False
                elif self.vel_y < 0:  # Pulando
                    self.rect.top = bloco.rect.bottom
                    self.vel_y = 0

    def atirar(self, grupo_tiros):
        # Verifica cooldown
        agora = pygame.time.get_ticks()
        if agora - self.ultimo_tiro > self.cooldown_tiro:
            self.ultimo_tiro = agora
            
            # Cria o tiro na posição baseada na direção
            if self.direita:
                tiro = TiroPoder(self.rect.right, self.rect.centery, self.direita)
            else:
                tiro = TiroPoder(self.rect.left, self.rect.centery, self.direita)
            
            grupo_tiros.add(tiro)

    def update(self, keys_pressed, plataformas, grupo_tiros):
        # Reseta os estados de movimento
        self.vel_x = 0
        self.andando = False
        self.parado = True
        
        # Setinhas e awsd
        if keys_pressed[pygame.K_a] or keys_pressed[pygame.K_LEFT]:
            self.vel_x = -self.velocidade
            self.andando = True
            self.parado = False
            self.direita = False
            
        if keys_pressed[pygame.K_d] or keys_pressed[pygame.K_RIGHT]:
            self.vel_x = self.velocidade
            self.andando = True
            self.parado = False
            self.direita = True
            
        if (keys_pressed[pygame.K_w] or keys_pressed[pygame.K_UP]) and self.no_chao:
            self.pular()

        if keys_pressed[pygame.K_SPACE]:
            self.atirar(grupo_tiros)

        # Aplica física
        self.gravidade_queda()

        # Movimento horizontal
        if self.vel_x != 0:
            self.rect.x += self.vel_x
            self.colisao_horizontal(plataformas)

        # Movimento vertical
        if self.vel_y != 0:
            self.rect.y += self.vel_y
            self.colisao_vertical(plataformas)
        
        # Atualiza animação
        self.atualizar_animacao()


class TiroPoder(pygame.sprite.Sprite):
    def __init__(self, x, y, direita):
        super().__init__()
        
        # Carrega a imagem
        self.image = pygame.transform.scale(pygame.image.load('img/poder_tiro.png'), (10, 5)).convert_alpha()
        self.image.set_colorkey((0,0,0))
        
        self.rect = self.image.get_rect()
        
        # Posiciona o tiro baseado na direção
        if direita:
            self.rect.left = x 
            self.rect.centery = y
            self.velocidade = 300 
        else:
            self.rect.right = x 
            self.rect.centery = y
            self.velocidade = -300  
        
    def update(self, delta_t, altura_tela, largura_tela):
        # Move o tiro
        self.rect.x += self.velocidade * delta_t
        
        # Remove o tiro se sair da tela
        if self.rect.right < 0 or self.rect.left > largura_tela:
            self.kill()

