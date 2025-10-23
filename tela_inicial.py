import pygame

class TelaInicial:
    def __init__(self, window):
        self.window = window

        # Carregar imagens
        self.imagem_fundo = pygame.image.load('img/tela_inicial.png')
        self.imagem_texto = pygame.image.load('img/texto_tela_inicial.png')
        self.imagem_texto = pygame.transform.scale(self.imagem_texto, (1000, 600))
        
        # Redimensionar imagens para o tamanho da tela
        largura, altura = window.get_size()
        self.imagem_fundo = pygame.transform.scale(self.imagem_fundo, (largura, altura))
        
        # Centralizar o texto
        self.texto_rect = self.imagem_texto.get_rect(center=(largura//2, altura//2))

        # Definir área clicável do botão 
        botao_largura = 230
        botao_altura = 90
        botao_x = (largura - botao_largura) // 2
        botao_y = int(altura * 0.62)
        
        self.botao_play_rect = pygame.Rect(botao_x, botao_y, botao_largura, botao_altura)

        # Música
        pygame.mixer.music.load('sons_pygame/tela_inicial.mp3')
        pygame.mixer.music.set_volume(0.4)
        pygame.mixer.music.play(-1)

    def desenhar(self):
        # Desenhar fundo
        self.window.blit(self.imagem_fundo, (0, 0))
        
        # Desenhar texto por cima
        self.window.blit(self.imagem_texto, self.texto_rect)
        
        pygame.display.update()
        
    def update(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            
            if evento.type == pygame.MOUSEBUTTONDOWN:
                if evento.button == 1:  # Botão esquerdo do mouse
                    if self.botao_play_rect.collidepoint(evento.pos):
                        return "jogo"
            
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_SPACE:
                    return "jogo"
                
                if evento.key == pygame.K_r:
                    return "ranking"
            
                if evento.key == pygame.K_ESCAPE:
                    return "sair"
            
        return "inicio"