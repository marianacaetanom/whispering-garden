import pygame
from spritesheet import *

class Inimigo(pygame.sprite.Sprite):
    def __init__(self, x, y, w=26, h=26):  
        super().__init__()

        self.rect = pygame.Rect(x, y, w, h)
        self.hitbox = pygame.Rect(x + 6, y + 4, w - 12, h - 8) 

        self.vel_x = 0
        self.vel_y = 0
        self.gravidade = 0.5
        self.vel_final = 8  
        self.no_chao = False
        self.hp = 1
        self.vivo = True

        # Sistema de animação igual ao player
        self.animations = {}
        self.state = 0
        self.animation = []
        self.frame = 0
        self.last_update = pygame.time.get_ticks()
        self.frame_ticks = 500

    def tomar_dano(self, quantidade):
        if not self.vivo:
            return 

        self.hp -= quantidade
        if self.hp <= 0:
            self.vivo = False
            self.kill()

    def aplicar_gravidade(self):
        self.vel_y += self.gravidade
        if self.vel_y > self.vel_final:
            self.vel_y = self.vel_final

    def colisao_horizontal(self, plataformas):
        for bloco in plataformas:
            if self.hitbox.colliderect(bloco.rect):
                if self.vel_x > 0:
                    self.hitbox.right = bloco.rect.left
                    self.rect.right = self.hitbox.right
                elif self.vel_x < 0:
                    self.hitbox.left = bloco.rect.right
                    self.rect.left = self.hitbox.left
                return True
        return False

    def colisao_vertical(self, plataformas):
        self.no_chao = False
        for bloco in plataformas:
            if self.hitbox.colliderect(bloco.rect):
                if self.vel_y > 0:  
                    self.hitbox.bottom = bloco.rect.top
                    self.rect.bottom = self.hitbox.bottom
                    self.vel_y = 0
                    self.no_chao = True
                elif self.vel_y < 0: 
                    self.hitbox.top = bloco.rect.bottom
                    self.rect.top = self.hitbox.top
                    self.vel_y = 0
                return True
        return False

    def atualizar_animacao(self):
        # Método IDÊNTICO ao do player
        now = pygame.time.get_ticks()
        elapsed_ticks = now - self.last_update
        
        if elapsed_ticks > self.frame_ticks:
            self.last_update = now
            self.frame += 1
            
            if self.frame >= len(self.animation):
                self.frame = 0
            
            if self.animation:
                # Salva as posições antigas antes de atualizar 
                hitbox_center = self.hitbox.center
                
                self.image = self.animation[self.frame]
                
                # Atualiza o rect baseado na nova imagem 
                self.rect = self.image.get_rect()
                
                # Reposiciona rect e hitbox mantendo a hitbox no mesmo lugar 
                self.hitbox.center = hitbox_center
                self.rect.center = self.hitbox.center

    def update(self, player, plataformas):
        if hasattr(self, 'aplicar_gravidade') and callable(getattr(self, 'aplicar_gravidade')):
            self.aplicar_gravidade()

        # Movimento horizontal
        if self.vel_x != 0:
            self.hitbox.x += self.vel_x
            self.rect.x += self.vel_x
            colidiu = self.colisao_horizontal(plataformas)
            if colidiu and hasattr(self, 'direcao'):
                self.direcao *= -1
                self.limite_passo = 0

        # Movimento vertical
        if self.vel_y != 0:
            self.hitbox.y += self.vel_y
            self.rect.y += self.vel_y
            self.colisao_vertical(plataformas)

        self.atualizar_animacao()

class Mariposa(Inimigo):
    def __init__(self, x, y, w=26, h=26):  
        super().__init__(x, y, w, h)

        # Carrega sprite sheet
        spritesheet_imagem = pygame.image.load("img/spritesheet_inimigos.png").convert_alpha()
        
        # Recorta os sprites da mariposa (1 e 2)
        sprite1 = pygame.Surface((150, 130), pygame.SRCALPHA)
        sprite1.blit(spritesheet_imagem, (0, 0), (0, 0, 150, 130))
        
        sprite2 = pygame.Surface((150, 130), pygame.SRCALPHA)
        sprite2.blit(spritesheet_imagem, (0, 0), (150, 0, 150, 130))

        self.animations = {
            0: [sprite1, sprite2]
        }

        self.state = 0
        self.animation = self.animations[self.state]
        self.frame = 0
        self.image = self.animation[self.frame]
        
        self.image = pygame.transform.scale(self.image, (w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.hitbox = pygame.Rect(x + 7, y + 5, w - 14, h - 10)  # Hitbox ajustada

        self.vel_y = 1
        self.direcao = 1
        self.limite_passo = 0

    def aplicar_gravidade(self):
        pass

    def movimentacao(self):
        self.vel_y = 1 * self.direcao
        self.limite_passo += 1
        if self.limite_passo >= 60:
            self.direcao *= -1
            self.limite_passo = 0
    
    def update(self, player, plataformas):
        self.movimentacao()
        super().update(player, plataformas)

class Caracol(Inimigo):
    def __init__(self, x, y, w=26, h=26):  
        super().__init__(x, y, w, h)

        # Carrega sprite sheet
        spritesheet_imagem = pygame.image.load("img/spritesheet_inimigos.png").convert_alpha()
        
        # Recorta os sprites do caracol (5 e 6)
        sprite5 = pygame.Surface((150, 130), pygame.SRCALPHA)
        sprite5.blit(spritesheet_imagem, (0, 0), (150, 130, 150, 130))
        
        sprite6 = pygame.Surface((150, 130), pygame.SRCALPHA)
        sprite6.blit(spritesheet_imagem, (0, 0), (300, 130, 150, 130))

        self.animations = {
            0: [sprite5, sprite6]
        }

        self.state = 0
        self.animation = self.animations[self.state]
        self.frame = 0
        self.image = self.animation[self.frame]
        
        self.image = pygame.transform.scale(self.image, (w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.hitbox = pygame.Rect(x + 6, y + 4, w - 12, h - 8)

        self.vel_x = 0.8
        self.direcao = 1
        self.limite_passo = 0

    def movimentacao(self):
        self.vel_x = 0.8 * self.direcao
        self.limite_passo += 1
        if self.limite_passo >= 120:
            self.direcao *= -1
            self.limite_passo = 0
    
    def update(self, player, plataformas):
        self.movimentacao()
        super().update(player, plataformas)

class Sapo(Inimigo):
    def __init__(self, x, y, w=26, h=26): 
        super().__init__(x, y, w, h)

        # Carrega sprite sheet
        spritesheet_imagem = pygame.image.load("img/spritesheet_inimigos.png").convert_alpha()
        
        # Recorta os sprites do sapo (3 e 4)
        sprite3 = pygame.Surface((150, 130), pygame.SRCALPHA)
        sprite3.blit(spritesheet_imagem, (0, 0), (300, 0, 150, 130))
        
        sprite4 = pygame.Surface((150, 130), pygame.SRCALPHA)
        sprite4.blit(spritesheet_imagem, (0, 0), (0, 130, 150, 130))

        self.animations = {
            0: [sprite3, sprite4]
        }

        self.state = 0
        self.animation = self.animations[self.state]
        self.frame = 0
        self.image = self.animation[self.frame]
        
        # Redimensiona para 26x26
        self.image = pygame.transform.scale(self.image, (w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.hitbox = pygame.Rect(x + 6, y + 4, w - 12, h - 8)

        self.vel_x = 1.5
        self.vel_y = 0
        self.direcao = 1
        self.limite_passo = 0
        self.pulando = False
        self.gravidade = 0.5
        self.forca_pulo = -8

    def movimentacao(self):
        self.vel_x = 1.5 * self.direcao
        self.limite_passo += 1

        if self.limite_passo == 30 and not self.pulando and self.no_chao:
            self.vel_y = self.forca_pulo
            self.pulando = True

        if self.limite_passo >= 60:
            self.direcao *= -1
            self.limite_passo = 0
            self.pulando = False
    
    def update(self, player, plataformas):
        self.movimentacao()
        super().update(player, plataformas)