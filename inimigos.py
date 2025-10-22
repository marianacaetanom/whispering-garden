import pygame
from spritesheet import load_spritesheet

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
        self.hp = 2
        self.vivo = True
        
        # Tamanho desejado dos sprites
        self.sprite_w = w
        self.sprite_h = h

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
            som_explosao = pygame.mixer.Sound('sons_pygame/explosao.mp3')
            som_explosao.set_volume(0.5)
            som_explosao.play()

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
    
    def tem_chao_a_frente(self, plataformas, distancia_y=4, distancia_x_extra=2):  # Feito com Deepseek

        # se não tem direcao (exemplo: mariposa), assume que existe chão
        if not hasattr(self, 'direcao'):
            return True

        if self.direcao >= 0:
            probe_x = self.hitbox.right + distancia_x_extra
        else:
            probe_x = self.hitbox.left - distancia_x_extra

        probe_y = self.hitbox.bottom + distancia_y

        # pequeno rect para checar colisão com tiles de chão
        probe_rect = pygame.Rect(probe_x - 1, probe_y - 1, 2, 2)

        for bloco in plataformas:
            if bloco.rect.colliderect(probe_rect):
                return True
        return False

    def atualizar_animacao(self):
        now = pygame.time.get_ticks()
        elapsed_ticks = now - self.last_update
        
        if elapsed_ticks > self.frame_ticks:
            self.last_update = now
            self.frame += 1
            
            if self.frame >= len(self.animation):
                self.frame = 0
            
            if self.animation:
                hitbox_center = self.hitbox.center
                
                # Escala a imagem para o tamanho definido
                self.image = pygame.transform.scale(
                    self.animation[self.frame], 
                    (self.sprite_w, self.sprite_h)
                )
                
                self.rect = self.image.get_rect()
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
    def __init__(self, x, y, w=80, h=80):
        super().__init__(x, y, w, h)

        # Carrega sprite sheet usando a função load_spritesheet
        spritesheet_imagem = pygame.image.load("img/spritesheet_inimigos.png").convert_alpha()
        spritesheet = load_spritesheet(spritesheet_imagem, 1, 6)
        
        # Mariposa usa os sprites 0 e 1 (primeira linha)
        self.animations = {
            0: spritesheet[0: 2]
        }

        self.state = 0
        self.animation = self.animations[self.state]
        self.frame = 0
        
        # Primeira imagem escalada
        self.image = pygame.transform.scale(self.animation[self.frame], (w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.hitbox = pygame.Rect(x + 4, y + 3, w - 8, h - 6)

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
    def __init__(self, x, y, w=50, h=50):
        super().__init__(x, y, w, h)

        # Carrega sprite sheet usando a função load_spritesheet
        spritesheet_imagem = pygame.image.load("img/spritesheet_inimigos.png").convert_alpha()
        spritesheet = load_spritesheet(spritesheet_imagem, 1, 6)
        
        # Caracol usa os sprites 4 e 5 (segunda linha, posições 1 e 2)
        self.animations = {
            0: spritesheet[4: 6]
        }

        self.state = 0
        self.animation = self.animations[self.state]
        self.frame = 0
        
        self.image = pygame.transform.scale(self.animation[self.frame], (w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.hitbox = pygame.Rect(x + 4, y + 3, w - 8, h - 6)

        self.vel_x = 0.6
        self.direcao = 1
        self.limite_passo = 0

    def movimentacao(self, plataformas):
        # Se não houver chão à frente, inverte direção 
        if not self.tem_chao_a_frente(plataformas):
            self.direcao *= -1
            self.limite_passo = 0

        self.vel_x = 0.8 * self.direcao
        self.limite_passo += 1
        if self.limite_passo >= 120:
            self.direcao *= -1
            self.limite_passo = 0
    
    def update(self, player, plataformas):
        # passa plataformas para movimentacao para checar beirada
        self.movimentacao(plataformas)
        super().update(player, plataformas)

class Sapo(Inimigo):
    def __init__(self, x, y, w=70, h=70):
        super().__init__(x, y, w, h)

        # Carrega sprite sheet usando a função load_spritesheet
        spritesheet_imagem = pygame.image.load("img/spritesheet_inimigos.png").convert_alpha()
        spritesheet = load_spritesheet(spritesheet_imagem, 1, 6)
        
        # Sapo usa os sprites 2 e 3 (sprite 2 da primeira linha e sprite 0 da segunda linha)
        self.animations = {
            0: spritesheet[2:4]
        }

        self.state = 0
        self.animation = self.animations[self.state]
        self.frame = 0
        
        self.image = pygame.transform.scale(self.animation[self.frame], (w, h))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        # Hitbox proporcional ao tamanho
        self.hitbox = pygame.Rect(x + 3, y + 2, w - 6, h - 4)

        self.vel_x = 1.5
        self.vel_y = 0
        self.direcao = 1
        self.limite_passo = 0
        self.pulando = False
        self.gravidade = 0.5
        self.forca_pulo = -9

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