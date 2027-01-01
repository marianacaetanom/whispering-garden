# tela_vitoria.py
import pygame
from sys import exit

class TelaVitoria:
    def __init__(self, window, largura=1440, altura=800):
        self.window = window
        self.largura = largura
        self.altura = altura
        fundo = pygame.image.load('img/tela_inicial.png')
        self.imagem_fundo = pygame.transform.scale(fundo, window.get_size())
        pygame.font.init()
        self.titulo_fonte = pygame.font.Font(None, 120)
        self.info_fonte = pygame.font.Font(None, 36)
        self.small_fonte = pygame.font.Font(None, 28)
        self.clock = pygame.time.Clock()
        # opcional: som de vitória (coloque o arquivo em sons_pygame/vitoria_total.mp3)
        try:
            self.som_vitoria = pygame.mixer.Sound('sons_pygame/vitoria_total.mp3')
            self.som_vitoria.set_volume(0.4)
        except Exception:
            self.som_vitoria = None

    def show(self, nome, pontos, moedas, tempo_segundos):
        """Mostra a tela de vitória e bloqueia até o jogador confirmar (ENTER ou clique).
           Retorna a string 'ranking' para o fluxo do jogo."""
        # toca som apenas na primeira execução
        if self.som_vitoria:
            try:
                self.som_vitoria.play()
            except Exception:
                pass

        rodando = True
        blink_timer = 0

        while rodando:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        rodando = False
                        break
                    if event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        exit()
                if event.type == pygame.MOUSEBUTTONDOWN:
                    # qualquer clique confirma
                    rodando = False
                    break

            # --- desenho ---
            self.window.blit(self.imagem_fundo, (0, 0))
            # Título
            titulo = self.titulo_fonte.render("VITÓRIA!", True, (255, 255, 255))
            self.window.blit(titulo, (self.largura//2 - titulo.get_width()//2, 120))

            # Subtítulo
            subt = self.info_fonte.render("Você restaurou o equilíbrio ao jardim", True, (255, 255, 255))
            self.window.blit(subt, (self.largura//2 - subt.get_width()//2, 240))

            # Informações do jogador
            bloco_x = self.largura//2 - 300
            bloco_y = 340
            # retângulo leve atrás
            pygame.draw.rect(self.window, (20, 80, 30), (bloco_x, bloco_y, 600, 180), border_radius=8)
            # texto dentro
            nome_txt = self.info_fonte.render(f"Jogador: {nome}", True, (255,255,255))
            pontos_txt = self.info_fonte.render(f"Pontos: {pontos}", True, (255,255,255))
            moedas_txt = self.info_fonte.render(f"Moedas: {moedas}", True, (255,255,255))
            tempo_txt = self.info_fonte.render(f"Tempo: {tempo_segundos} s", True, (255,255,255))

            self.window.blit(nome_txt, (bloco_x + 24, bloco_y + 18))
            self.window.blit(pontos_txt, (bloco_x + 24, bloco_y + 56))
            self.window.blit(moedas_txt, (bloco_x + 24, bloco_y + 94))
            self.window.blit(tempo_txt, (bloco_x + 24, bloco_y + 132))

            # Mensagem para continuar (pisca)
            blink_timer += self.clock.get_time()
            if (pygame.time.get_ticks() // 500) % 2 == 0:
                continuar_txt = self.small_fonte.render("Pressione ENTER ou clique para continuar", True, (255, 255, 255))
                self.window.blit(continuar_txt, (self.largura//2 - continuar_txt.get_width()//2, bloco_y + 210))

            pygame.display.flip()
            self.clock.tick(30)

        # garante parar som se estiver tocando
        if self.som_vitoria:
            try:
                self.som_vitoria.stop()
            except Exception:
                pass

        return "ranking"
