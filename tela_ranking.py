import pygame

class TelaRanking:
    def __init__(self, window, gerenciador_pontuacao):
        self.window = window
        self.largura, self.altura = 1440, 800
        self.gerenciador = gerenciador_pontuacao
        self.fonte_titulo = pygame.font.Font(None, 70)
        self.fonte_texto = pygame.font.Font(None, 40)
        
    def desenhar(self):
        self.window.fill((20, 20, 40))
        
        # Título
        titulo = self.fonte_titulo.render("TOP 10 PONTUAÇÕES", True, (255, 215, 0))
        self.window.blit(titulo, (self.largura//2 - titulo.get_width()//2, 50))
        
        # CORREÇÃO: Recarrega as pontuações do arquivo toda vez que desenha
        self.gerenciador.pontuacoes = self.gerenciador.carregar_pontuacoes()
        
        # Lista de pontuações
        pontuacoes = self.gerenciador.obter_top_pontuacoes()
        y = 150
        
        if len(pontuacoes) == 0:
            # Mensagem se não houver pontuações
            texto_vazio = self.fonte_texto.render("Nenhuma pontuação registrada ainda!", True, (150, 150, 150))
            self.window.blit(texto_vazio, (self.largura//2 - texto_vazio.get_width()//2, 300))
        else:
            for i, pontuacao in enumerate(pontuacoes, 1):
                texto = f"{i}. {pontuacao['nome']} - {pontuacao['pontos']} pts - {pontuacao['moedas']} moedas"
                render = self.fonte_texto.render(texto, True, (255, 255, 255))
                self.window.blit(render, (100, y))
                y += 50
        
        # Instruções
        instrucao = self.fonte_texto.render("Pressione ESC para voltar", True, (150, 150, 150))
        self.window.blit(instrucao, (self.largura//2 - instrucao.get_width()//2, self.altura - 80))
        
        pygame.display.update()
    
    def update(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "sair"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "inicio"
        return "ranking"