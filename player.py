import pygame

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()

        self.image = pygame.image.load("").convert_alpha()
        self.rect = self.image.get_rect(center=(x, y))

        self.vel_x = 0
        self.vel_y = 0
        self.velocidade = 5
        self.pulo_forca = -15
        self.gravidade = 1

        self.no_chao = False

    def gravidade_queda(self):
        self.vel_y += self.gravidade
        if self.vel_y > 20:
            self.vel_y = 20

    def pular(self):
        if self.no_chao:
            self.vel_y = self.pulo_forca
            self.no_chao = False

    def colisao_horizontal(self, plataformas):
        for bloco in plataformas:
            if self.rect.colliderect(bloco.rect):
                if self.vel_x > 0:
                    self.rect.right = bloco.rect.left
                if self.vel_x < 0:
                    self.rect.left = bloco.rect.right

    def colisao_vertical(self, plataformas):
        self.no_chao = False

        for bloco in plataformas:
            if self.rect.collide(bloco.rect):
                if self.vel_y > 0:
                    self.rect.bottom = bloco.rect.top
                    self.vel_y = 0
                    self.no_chao = True

                if self.vel_y < 0:
                    self.rect.top = bloco.rect.bottom
                    self.vel_y = 0

    def update(self, keys_pressed, plataformas):
        self.vel_x = 0
        
        if keys_pressed[pygame.K_a] or keys_pressed[pygame.K_LEFT]:
            self.vel_x = -self.velocidade
        if keys_pressed[pygame.K_d] or keys_pressed[pygame.K_RIGHT]:
            self.vel_x = self.velocidade
        if (keys_pressed[pygame.K_w] or keys_pressed[pygame.K_SPACE] or keys_pressed[pygame.K_UP]) and self.no_chao:
            self.pular()

        self.gravidade_queda()

        if self.vel_x != 0:
            self.rect.x += self.vel_x
            self.colisao_horizontal(plataformas)

        if self.vel_y != 0:
            self.rect.y += self.vel_y
            self.colisao_vertical(plataformas)
