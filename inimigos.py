import pygame
from spritesheet import SpriteSheet

class Inimigo(pygame.sprite.Sprite):
    def __init__(self, x, y, w=48, h=48):
        super().__init__()

        self.vel_x = 0
        self.vel_y = 0

        self.gravidade = 1
        self.vel_final = 12  

        self.no_chao = False
        self.hp = 1
        self.vivo = True


    def tomar_dano(self, quantidade):
        if not self.vivo:
            return 

        self.hp -= quantidade

        if self.hp <= 0:
            self.kill()

    def aplicar_gravidade(self):
        self.vel_y += self.gravidade
        if self.vel_y > self.vel_final:
            self.vel_y = self.vel_final

    def colisao_horizontal(self, plataformas):
        for bloco in plataformas:
            if self.rect.colliderect(bloco.rect):
                if self.vel_x > 0:
                    self.rect.right = bloco.rect.left

                elif self.vel_x < 0:
                    self.rect.left = bloco.rect.right

    def colisao_vertical(self, plataformas):
        self.no_chao = False

        for bloco in plataformas:
            if self.rect.colliderect(bloco.rect):
                if self.vel_y > 0:  
                    self.rect.bottom = bloco.rect.top
                    self.vel_y = 0
                    self.no_chao = True

                elif self.vel_y < 0: 
                    self.rect.top = bloco.rect.bottom
                    self.vel_y = 0

    def update(self, player, plataformas):
        self.aplicar_gravidade()

        if self.vel_x != 0:
            self.rect.x += self.vel_x
            self.colisao_horizontal(plataformas)

        if self.vel_y != 0:
            self.rect.y += self.vel_y
            self.colisao_vertical(plataformas)

class Mariposa(Inimigo):
    def __init__(self, x, y, w=48, h=48):
        super().__init__(x, y, w, h)

        # Carrega sprite sheet
        sprite_sheet_imagem = pygame.image.load("img/mariposa_spritesheet.png").convert_alpha()
        self.sprite_sheet = SpriteSheet(sprite_sheet_imagem)

        # Cria frame
        self.image = self.sprite_sheet.obter_imagem(1, 48, 48, 1)
        self.rect = self.image.get_rect(center=(x, y))

        self.rect.x = x
        self.rect.y = y

        self.vel_y = 3
        self.direcao = 1
        self.limite_passo = 0

    def aplicar_gravidade(self):
        pass

    def movimentacao(self):
        self.rect.y += self.vel_y * self.direcao
        self.limite_passo += 1
        if self.limite_passo >= 30:
            self.direcao *= -1
            self.limite_passo = 0
    
    def update(self, player, plataformas):
        self.movimentacao()
        super().update(player, plataformas)

class Caracol(Inimigo):
    def __init__(self, x, y, w=48, h=48):
        super().__init__(x, y, w, h)

        # Carrega sprite sheet
        sprite_sheet_imagem = pygame.image.load("img/caracol_spritesheet.png").convert_alpha()
        self.sprite_sheet = SpriteSheet(sprite_sheet_imagem)

        # Cria frame
        self.image = self.sprite_sheet.obter_imagem(1, 48, 48, 1)
        self.rect = self.image.get_rect(center=(x, y))


        self.rect.x = x
        self.rect.y = y

        self.vel_x = 1.5
        self.direcao = 1
        self.limite_passo = 0

    def movimentacao(self):
        self.rect.x += self.vel_x * self.direcao
        self.limite_passo += 1
        if self.limite_passo >= 30:
            self.direcao *= -1
            self.limite_passo = 0
    
    def update(self, player, plataformas):
        self.movimentacao()
        super().update(player, plataformas)

class Sapo(Inimigo):
    def __init__(self, x, y, w=48, h=48):
        super().__init__(x, y, w, h)

        # Carrega sprite sheet
        sprite_sheet_imagem = pygame.image.load("img/sapo_spritesheet.png").convert_alpha()
        self.sprite_sheet = SpriteSheet(sprite_sheet_imagem)

        # Cria frame
        self.image = self.sprite_sheet.obter_imagem(1, 48, 48, 1)
        self.rect = self.image.get_rect(center=(x, y))

        self.rect.x = x
        self.rect.y = y

        self.vel_x = 3
        self.vel_y = 0

        self.direcao = 1
        self.limite_passo = 0
        self.pulando = False

        self.gravidade = 1
        self.forca_pulo = -12


    def movimentacao(self):
        self.rect.x += self.vel_x * self.direcao
        self.limite_passo += 1

        if self.limite_passo == 15 and not self.pulando:
            self.vel_y = self.forca_pulo
            self.pulando = True

        if self.limite_passo >= 30:
            self.direcao *= -1
            self.limite_passo = 0

        self.vel_y += self.gravidade
        self.rect.y += self.vel_y

        # if self.rect.bottom >= # Y DO CHAO DO MAPA:
        #     self.rect.bottom = # Y DO CHAO DO MAPA
        #     self.vel_y = 0
        #     self.pulando = False

    def update(self, player, plataformas):
        self.movimentacao()
        super().update(player, plataformas)
