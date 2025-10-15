import pygame
from tela_inicial import *
from tela_jogo import *
from tela_gameover import *

class Jogo:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
        pygame.display.set_caption('Whispering Garden')
        
        self.estado = "jogo"
        self.tela_inicial = TelaInicial(self.window)
        self.tela_jogo = None
        self.tela_gameover = TelaGameOver(self.window)
        
    def rodar(self):
        rodando = True
        
        while rodando:
            if self.estado == "inicio":
                self.tela_inicial.desenhar()
                self.estado = self.tela_inicial.update()
                
            elif self.estado == "jogo":
                if self.tela_jogo is None:
                    self.tela_jogo = TelaJogo(self.window)
                    
                self.tela_jogo.desenhar(self.window)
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