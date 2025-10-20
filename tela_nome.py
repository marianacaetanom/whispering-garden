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
                    elif event.key == pygame.K_BACKSPACE:
                        self.nome = self.nome[:-1]
                    else:
                        # adiciona letras e números imprimíveis
                        if len(self.nome) < self.max_len and event.unicode.isprintable():
                            self.nome += event.unicode

            # --- desenha a tela ---
            self.window.fill((20, 20, 30))
            texto_titulo = self.fonte.render("Digite seu nome:", True, (255, 255, 255))
            # cursor piscante simples
            cursor = "|" if (pygame.time.get_ticks() // 500) % 2 == 0 else ""
            texto_nome = self.fonte.render(self.nome + cursor, True, (255, 255, 0))

            # centraliza titulo e input (ou posicione como quiser)
            self.window.blit(texto_titulo, (self.largura*0.5 - texto_titulo.get_width()/2, 200))
            self.window.blit(texto_nome, (self.largura*0.5 - texto_nome.get_width()/2, 300))

            pygame.display.flip()
            clock.tick(30)

        return self.nome
