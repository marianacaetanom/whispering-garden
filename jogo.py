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
        
        self.estado = "inicio" 
        self.tela_inicial = TelaInicial(self.window)
        self.tela_jogo = None
        self.tela_gameover = TelaGameOver(self.window)
        self.player_name = None
        self.fase_atual = 1
        self.vida_entre_fases = 3
        self.moedas_entre_fases = 0
   
    def rodar(self):
        rodando = True
        
        while rodando:
            if self.estado == "inicio":
                self.tela_inicial.desenhar()
                resultado = self.tela_inicial.update()
                
                if resultado == "jogo":
                    self.estado = "registro"
                elif resultado == "sair":
                    self.estado = "sair"

            elif self.estado == "registro":
                tela_registro = TelaNome(self.window, largura=self.largura, altura=self.altura)
                nome_jogador = tela_registro.tela_nome()
                self.player_name = nome_jogador
                self.estado = "fase_1"
                # Reset do progresso ao começar novo jogo
                self.vida_entre_fases = 3
                self.moedas_entre_fases = 0
                self.fase_atual = 1
                
            elif self.estado.startswith("fase_"):
                fase_numero = int(self.estado.split("_")[1])
                self.fase_atual = fase_numero
                
                if self.tela_jogo is None or self.tela_jogo.fase_numero != fase_numero:
                    self.tela_jogo = TelaJogo(self.window, fase_numero)
                    # Restaura progresso
                    self.tela_jogo.player.vida = self.vida_entre_fases
                    self.tela_jogo.moedas.qnt_moedas_coletadas = self.moedas_entre_fases

                self.tela_jogo.desenhar()
                resultado = self.tela_jogo.update()
                
                if resultado.startswith("fase_"):
                    # Salva progresso antes de mudar de fase
                    self.vida_entre_fases = self.tela_jogo.player.vida
                    self.moedas_entre_fases = self.tela_jogo.moedas.qnt_moedas_coletadas
                    self.tela_jogo = None  # Força recriação da próxima fase
                    self.estado = resultado
                elif resultado == "gameover":
                    # Reinicia a fase atual mantendo moedas mas resetando vida
                    self.moedas_entre_fases = self.tela_jogo.moedas.qnt_moedas_coletadas
                    self.vida_entre_fases = 3  # Reseta vida no game over
                    self.tela_jogo = None
                    self.estado = f"fase_{fase_numero}"
                elif resultado == "vitoria":
                    self.estado = "vitoria"
                elif resultado == "sair":
                    self.estado = "sair"
                
            elif self.estado == "vitoria":
                # Tela de vitória 
                pygame.time.wait(3000)
                self.estado = "inicio"
                self.tela_jogo = None
                self.fase_atual = 1
                self.vida_entre_fases = 3
                self.moedas_entre_fases = 0
                
            elif self.estado == "sair":
                rodando = False
                
        pygame.quit()


if __name__ == "__main__":
    jogo = Jogo()
    jogo.rodar()