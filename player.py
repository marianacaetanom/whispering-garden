import pygame
from spritesheet import *
from tela_jogo import *
from objetos import *



class Player(pygame.sprite.Sprite):
    parado = 0
    andando = 1
    pulando = 2
    atacando = 3
    def __init__(self, player_sheet):

        # Construtor da classe pai (Sprite).
        pygame.sprite.Sprite.__init__(self)

        #adiciona vida
        self.vida = 3

        self.largura_player = 600
        self.altura_player = 100

        # Aumenta o tamanho do spritesheet para ficar mais fácil de ver
        player_sheet = pygame.transform.scale(player_sheet, (self.largura_player, self.altura_player))


        self.direita = True
        self.esquerda = False

        # Define sequências de sprites de cada animação
        spritesheet = load_spritesheet(player_sheet, 1, 6)
        self.animations = {
            Player.parado: spritesheet[3:5],
            Player.andando: spritesheet[0:2],
            Player.pulando: spritesheet[0:3],
            Player.atacando: spritesheet[5:6],
        }
        # Define estado atual (que define qual animação deve ser mostrada)
        self.state = Player.parado
        # Define animação atual
        self.animation = self.animations[self.state]
        # Inicializa o primeiro quadro da animação
        self.frame = 0
        self.image = self.animation[self.frame]
        # Detalhes sobre o posicionamento.
        self.rect = self.image.get_rect()

        # Cria hitbox menor para colisão (ajuste os valores conforme necessário)
        self.hitbox = pygame.Rect(0, 0, self.rect.width * 0.3, self.rect.height * 0.8)
        self.hitbox.center = self.rect.center
        
        # Centraliza na tela.
        self.rect.centerx = 1440 / 2
        self.rect.centery = 800 / 2
        self.hitbox.center = self.rect.center

        # moedas
        self.moeda = Moeda()

        # Guarda o tick da primeira imagem
        self.last_update = pygame.time.get_ticks()

        # Controle de ticks de animação: troca de imagem a cada self.frame_ticks milissegundos.
        self.frame_ticks = 300


        # Física
        self.vel_x = 0
        self.vel_y = 0
        self.velocidade = 5
        self.pulo_forca = -20
        self.gravidade = 1
        self.no_chao = False

        # Sistema de tiro
        self.ultimo_tiro = 0
        self.cooldown_tiro = 500 

        # Invencibilidade após dano
        self.invencivel = False
        self.duracao_invencivel = 2000
        self.tempo_ultimo_dano = 0


    def gravidade_queda(self):
        self.vel_y += self.gravidade
        if self.vel_y > 20:
            self.vel_y = 20

    def pular(self):
        if self.no_chao:
            self.vel_y = self.pulo_forca
            self.no_chao = False
            self.pulando = True

            som_pulo = pygame.mixer.Sound('sons_pygame/pulo.mp3')
            som_pulo.set_volume(0.6) 
            som_pulo.play()

    def colisao_horizontal(self, plataformas):
        for bloco in plataformas:
            if self.hitbox.colliderect(bloco.rect):
                if self.vel_x > 0:  # Movendo para direita
                    self.hitbox.right = bloco.rect.left
                if self.vel_x < 0:  # Movendo para esquerda
                    self.hitbox.left = bloco.rect.right

    def colisao_vertical(self, plataformas):
        self.no_chao = False
        for bloco in plataformas:
            if self.hitbox.colliderect(bloco.rect):
                if self.vel_y > 0:  # Caindo
                    self.hitbox.bottom = bloco.rect.top
                    self.vel_y = 0
                    self.no_chao = True
                    self.pulando = False
                elif self.vel_y < 0:  # Pulando
                    self.hitbox.top = bloco.rect.bottom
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

            som_tiro = pygame.mixer.Sound('sons_pygame/tiro.mp3')
            som_tiro.set_volume(0.15)
            som_tiro.play()

    def tomar_dano(self, quantidade=1):
        # Dá dano se não estiver invencível
        agora = pygame.time.get_ticks()
        if self.invencivel:
            return False

        # Aplica o dano
        self.vida -= quantidade

        # Ativa invencibilidade
        self.invencivel = True
        self.tempo_ultimo_dano = agora
        return True
    
    def atualizar_invencibilidade(self):
        # Desativa invencibilidade quando o tempo passa
        if self.invencivel:
            agora = pygame.time.get_ticks()
            if agora - self.tempo_ultimo_dano >= self.duracao_invencivel:
                self.invencivel = False

    def draw(self, surface):
        super().draw()
        pygame.draw_rect(surface, (255,0,0) , self.rect)

    def update(self, keys_pressed, plataformas, grupo_tiros):
        # Reseta os estados de movimento
        self.vel_x = 0
        
        # Setinhas e awsd
        if keys_pressed[pygame.K_a] or keys_pressed[pygame.K_LEFT]:
            self.vel_x = -self.velocidade
            self.direita = False
            
        if keys_pressed[pygame.K_d] or keys_pressed[pygame.K_RIGHT]:
            self.vel_x = self.velocidade
            self.direita = True
            
        if (keys_pressed[pygame.K_w] or keys_pressed[pygame.K_UP]) and self.no_chao:
            self.pular()

        if keys_pressed[pygame.K_SPACE]:
            self.atirar(grupo_tiros)

        # Aplica física
        self.gravidade_queda()

        # Movimento horizontal
        if self.vel_x != 0:
            self.hitbox.x += self.vel_x  # Move a hitbox
            self.colisao_horizontal(plataformas)
            self.rect.centerx = self.hitbox.centerx  # Sincroniza rect com hitbox

        # Movimento vertical
        if self.vel_y != 0:
            self.hitbox.y += self.vel_y  # Move a hitbox
            self.colisao_vertical(plataformas)
            self.rect.centery = self.hitbox.centery  # Sincroniza rect com hitbox
        
        # Atualiza animação
        self.atualizar_animacao()

        # Verifica colisão com moedas
        index = self.hitbox.collidelist(self.moeda.hitboxes)
        if index != -1:
            self.moeda.coletar_por_indice(index)

        # Atualiza o estado de invencibilidade
        self.atualizar_invencibilidade()

    def atualizar_animacao(self):
        # Verifica o tick atual.
        now = pygame.time.get_ticks()

        # Verifica quantos ticks se passaram desde a ultima mudança de frame.
        elapsed_ticks = now - self.last_update
        # Se já está na hora de mudar de imagem...
        if elapsed_ticks > self.frame_ticks:

            # Marca o tick da nova imagem.
            self.last_update = now

            # Avança um quadro.
            self.frame += 1

            # Atualiza animação atual
            self.animation = self.animations[self.state]
            # Reinicia a animação caso o índice da imagem atual seja inválido
            if self.frame >= len(self.animation):
                self.frame = 0
            
            # Salva as posições antigas antes de atualizar
            hitbox_center = self.hitbox.center
            
            # Atualiza imagem atual
            self.image = self.animation[self.frame]
            
            # Atualiza o rect baseado na nova imagem
            self.rect = self.image.get_rect()
            
            # Reposiciona rect e hitbox mantendo a hitbox no mesmo lugar
            self.hitbox.center = hitbox_center
            self.rect.center = self.hitbox.center

class TiroPoder(pygame.sprite.Sprite):
    def __init__(self, x, y, direita):
        super().__init__()
        
        # Carrega a imagem
        self.image = pygame.transform.scale(pygame.image.load('img/poder_tiro.png'), (45, 30)).convert_alpha()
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
            self.image = pygame.transform.flip(self.image, True, False)
        
    def update(self, delta_t, altura_tela, largura_tela):
        # Move o tiro
        self.rect.x += self.velocidade * delta_t
        
        # # Remove o tiro se sair da tela
        # if self.rect.right < 0 or self.rect.left > largura_tela:
        #     self.kill()

