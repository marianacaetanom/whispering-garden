import pygame
from tela_inicial import *
from tela_jogo import *
from tela_gameover import *
from tela_nome import *

class Jogo:
    def __init__(self):
        pygame.init()
        self.largura, self.altura = 1440, 800
        self.window = pygame.display.set_mode((self.largura, self.altura))
        pygame.display.set_caption('Whispering Garden')
        
        self.estado = "registro"
        self.tela_inicial = TelaInicial(self.window)
        self.tela_jogo = None
        self.tela_gameover = TelaGameOver(self.window)
        self.player_name = None
   
    def rodar(self):
        rodando = True
        
        while rodando:
            if self.estado == "inicio":
                self.tela_inicial.desenhar()
                self.estado = self.tela_inicial.update()

            elif self.estado == "registro":
                tela_registro = TelaNome(self.window, largura=self.largura, altura=self.altura)
                nome_jogador = tela_registro.tela_nome()
                print("Nome digitado:", nome_jogador)
                # Salve o nome no objeto Jogo para usar depois
                self.player_name = nome_jogador
                # agora muda o estado para iniciar a fase
                self.estado = "jogo"
                
            elif self.estado == "jogo":
                if self.tela_jogo is None:
                    self.tela_jogo = TelaJogo(self.window)

                self.tela_jogo.desenhar()
                self.estado = self.tela_jogo.update()
                
            elif self.estado == "gameover":
                self.tela_gameover.desenhar()
                self.estado = self.tela_gameover.update()

                if self.estado == "inicio":
                    self.tela_jogo = None
                
            elif self.estado == "sair":
                rodando = False
                
        pygame.quit()


if __name__ == "__main__":
    jogo = Jogo()
    jogo.rodar()