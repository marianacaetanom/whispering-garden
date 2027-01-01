import pygame
from sys import exit

pygame.font.init()
clock = pygame.time.Clock()

class TelaNome:
    def __init__(self, window, largura=1440, altura=800, max_len=12):
        self.window = window
        self.largura = largura
        self.altura = altura
        self.fonte = pygame.font.Font(None, 50)
        self.nome = ""
        self.ativo = True
        self.max_len = max_len

        self.imagem_fundo = pygame.image.load('img/tela_inicial.png')
        largura, altura = window.get_size()
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (largura, altura))

        self.imagem_texto = pygame.image.load('img/texto_tela_nome.png')
        self.imagem_texto = pygame.transform.scale(self.imagem_texto, (1500, 900))
        # Centralizar o texto
        self.texto_rect = self.imagem_texto.get_rect(center=(largura//2, altura//2))

    def tela_nome(self):
        """Roda a tela de input e retorna o nome digitado (string) ou None se o jogador fechou."""
        self.nome = ""
        self.ativo = True

        while self.ativo:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    # jogador fechou a janela -> encerra o jogo
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:  # ENTER → confirma o nome
                        self.ativo = False
                        break
                    if event.key == pygame.K_ESCAPE:
                        exit()
                    elif event.key == pygame.K_BACKSPACE:
                        self.nome = self.nome[:-1]
                    else:
                        # adiciona letras e números imprimíveis
                        if len(self.nome) < self.max_len and event.unicode.isprintable():
                            self.nome += event.unicode

            # --- desenha a tela ---
            self.window.blit(self.imagem_fundo, (0, 0))
            # Desenhar texto por cima
            self.window.blit(self.imagem_texto, self.texto_rect)
            # cursor piscante simples
            cursor = "|" if (pygame.time.get_ticks() // 500) % 2 == 0 else ""
            texto_nome = self.fonte.render(self.nome + cursor, True, (23, 92, 52))

            # Reserva espaço para o cursor sem mover o nome quando ele pisca.
            largura, altura = self.fonte.size(self.nome + "|")
            campo = pygame.Rect(0, 0, max(64, largura + 28), altura + 14)
            campo.midtop = (self.window.get_width() // 2, 393)
            pygame.draw.rect(self.window, (255, 249, 224), campo, border_radius=15)
            self.window.blit(texto_nome, (campo.centerx - largura // 2, campo.y + 7))

            pygame.display.flip()
            clock.tick(30)

        return self.nome
