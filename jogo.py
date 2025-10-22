import pygame
from tela_inicial import *
from tela_jogo import *
from tela_gameover import *
from tela_nome import *
from gerenciador_pontuacao import *
from tela_ranking import *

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

        # Cria o gerenciador de pontuação
        self.gerenciador_pontuacao = GerenciadorPontuacao()
        self.tela_ranking = TelaRanking(self.window, self.gerenciador_pontuacao)

   
    def rodar(self):
        rodando = True
        
        while rodando:
            if self.estado == "inicio":
                self.tela_inicial.desenhar()
                self.estado = self.tela_inicial.update()

            elif self.estado == "registro":
                tela_registro = TelaNome(self.window, largura=self.largura, altura=self.altura)
                nome_jogador = tela_registro.tela_nome()
                self.player_name = nome_jogador
                self.estado = "jogo"
                
            elif self.estado == "jogo":
                if self.tela_jogo is None:
                    self.tela_jogo = TelaJogo(self.window)

                self.tela_jogo.desenhar()
                self.estado = self.tela_jogo.update()

                # Quando o jogo terminar, salva a pontuação
                if self.estado == "sair" or self.estado == "gameover":
                    pontuacao_final, tempo_jogado = self.tela_jogo.calcular_pontuacao_final()
                    
                    # Salva a pontuação
                    self.gerenciador_pontuacao.salvar_pontuacao(
                        nome=self.player_name,
                        pontos=pontuacao_final,
                        moedas=self.tela_jogo.moedas.qnt_moedas_coletadas,
                        tempo_jogo=tempo_jogado
                    )
                    
                    print(f"Pontuação salva: {self.player_name} - {pontuacao_final} pontos")
                
            elif self.estado == "gameover":
                self.tela_gameover.desenhar()
                self.estado = self.tela_gameover.update()

                if self.estado == "inicio":
                    self.tela_jogo = None
                
            elif self.estado == 'ranking':
                self.tela_ranking.desenhar()
                self.estado = self.tela_ranking.update()
                
            elif self.estado == "sair":
                rodando = False
                
        pygame.quit()


if __name__ == "__main__":
    jogo = Jogo()
    jogo.rodar()