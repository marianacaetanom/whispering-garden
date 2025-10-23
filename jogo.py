import pygame
from tela_inicial import *
from tela_jogo import *
from tela_gameover import *
from tela_nome import *
from gerenciador_pontuacao import GerenciadorPontuacao
from tela_ranking import TelaRanking
from tela_vitoria import TelaVitoria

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
        
        # Sistema de pontuação
        self.gerenciador_pontuacao = GerenciadorPontuacao()
        self.tela_ranking = TelaRanking(self.window, self.gerenciador_pontuacao)
        self.pontos_totais = 0
        self.tempo_inicio_jogo = 0

        self.tela_vitoria = TelaVitoria(self.window, self.largura, self.altura)
   
    def rodar(self):
        rodando = True
        
        while rodando:
            if self.estado == "inicio":
                self.tela_inicial.desenhar()
                resultado = self.tela_inicial.update()
                
                if resultado == "jogo":
                    self.estado = "registro"
                elif resultado == "ranking":
                    self.estado = "ranking"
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
                self.pontos_totais = 0
                self.tempo_inicio_jogo = pygame.time.get_ticks()
                
            elif self.estado.startswith("fase_"):
                fase_numero = int(self.estado.split("_")[1])
                self.fase_atual = fase_numero
                
                if self.tela_jogo is None or self.tela_jogo.fase_numero != fase_numero:
                    self.tela_jogo = TelaJogo(self.window, fase_numero)
                    # Restaura progresso
                    self.tela_jogo.player.vida = self.vida_entre_fases
                    self.tela_jogo.moedas.qnt_moedas_coletadas = self.moedas_entre_fases
                    # Restaura pontos acumulados
                    self.tela_jogo.pontos = self.pontos_totais

                self.tela_jogo.desenhar()
                resultado = self.tela_jogo.update()
                
                if resultado.startswith("fase_"):
                    # Salva progresso antes de mudar de fase
                    self.vida_entre_fases = self.tela_jogo.player.vida
                    self.moedas_entre_fases = self.tela_jogo.moedas.qnt_moedas_coletadas
                    self.pontos_totais = self.tela_jogo.pontos
                    self.tela_jogo = None  # Força recriação da próxima fase
                    self.estado = resultado
                    
                elif resultado == "gameover":
                    # Reinicia a fase atual: reseta moedas e reseta vida
                    self.moedas_entre_fases = 0   
                    self.vida_entre_fases = 3    
                    # CORREÇÃO: Salva os pontos totais acumulados, não só da fase atual
                    self.pontos_totais = self.tela_jogo.pontos
                    
                    # Salva pontuação no game over
                    tempo_jogado = (pygame.time.get_ticks() - self.tempo_inicio_jogo) // 1000
                    
                    pontuacao_final = self.calcular_pontuacao_final(
                        self.pontos_totais,  # Usa pontos totais acumulados
                        self.tela_jogo.moedas.qnt_moedas_coletadas,
                        tempo_jogado
                    )

                    self.gerenciador_pontuacao.salvar_pontuacao(
                        nome=self.player_name,
                        pontos=pontuacao_final,
                        moedas=self.tela_jogo.moedas.qnt_moedas_coletadas,
                        tempo_jogo=tempo_jogado
                    )
                    
                    # Reset completo após game over
                    self.vida_entre_fases = 3
                    self.moedas_entre_fases = 0
                    self.pontos_totais = 0
                    self.fase_atual = 1
                    self.tela_jogo = None
                    self.estado = f"fase_{fase_numero}"

                elif resultado == "vitoria":
                    # CORREÇÃO: Salva os pontos totais acumulados
                    self.pontos_totais = self.tela_jogo.pontos
                    
                    # Salva pontuação na vitória
                    tempo_jogado = (pygame.time.get_ticks() - self.tempo_inicio_jogo) // 1000
                    pontuacao_final = self.calcular_pontuacao_final(
                        self.pontos_totais,  # Usa pontos totais acumulados
                        self.tela_jogo.moedas.qnt_moedas_coletadas,
                        tempo_jogado,
                        vitoria=True
                    )
                    
                    self.estado = "vitoria"
                    
                elif resultado == "sair":
                    self.estado = "sair"
                
            elif self.estado == "vitoria":
                # calcula tempo jogado em segundos
                tempo_jogado = (pygame.time.get_ticks() - self.tempo_inicio_jogo) // 1000
                # pontuacao_final já foi salva antes, mas podemos recalcular/exibir pontos atuais:
                pontos_exibir = self.pontos_totais
                moedas_exibir = self.moedas_entre_fases  # ou pegar da tela_jogo se ainda existir

                # mostra a tela (bloqueante até o jogador confirmar)
                resultado = self.tela_vitoria.show(
                    nome=self.player_name or "Jogador",
                    pontos=pontos_exibir,
                    moedas=moedas_exibir,
                    tempo_segundos=tempo_jogado
                )

                # SALVA A PONTUAÇÃO AQUI (apenas 1 vez)
                pontuacao_final = self.calcular_pontuacao_final(
                    pontos_exibir,
                    moedas_exibir,
                    tempo_jogado,
                    vitoria=True
                )
                self.gerenciador_pontuacao.salvar_pontuacao(
                    nome=self.player_name,
                    pontos=pontuacao_final,
                    moedas=moedas_exibir,
                    tempo_jogo=tempo_jogado
                )

                # depois de fechar a tela de vitória, vai pro ranking
                self.estado = resultado  # espera "ranking"
                # reset básico de estado de jogo
                self.tela_jogo = None
                self.fase_atual = 1
                self.vida_entre_fases = 3
                self.moedas_entre_fases = 0
                self.pontos_totais = 0

            
            elif self.estado == "ranking":
                self.tela_ranking.desenhar()
                resultado = self.tela_ranking.update()
                if resultado == "inicio":
                    self.estado = "inicio"
                elif resultado == "sair":
                    self.estado = "sair"
                
            elif self.estado == "sair":
                rodando = False
                
        pygame.quit()
    
    def calcular_pontuacao_final(self, pontos_base, moedas, tempo_jogado, vitoria=False):
        """Calcula a pontuação final com bônus"""
        # Bônus por completar rápido (máximo 300 segundos = 5 min)
        bonus_tempo = max(0, 300 - tempo_jogado) * 2
        
        # Bônus de vitória (completou todas as fases)
        bonus_vitoria = 1000 if vitoria else 0
        
        # Bônus por moedas (já está incluído nos pontos_base, mas pode adicionar extra)
        bonus_moedas = moedas * 5  # Bônus extra além dos 10 pts por moeda
        
        pontuacao_final = pontos_base + bonus_tempo + bonus_vitoria + bonus_moedas
        
        return pontuacao_final


if __name__ == "__main__":
    jogo = Jogo()
    jogo.rodar()