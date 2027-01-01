import pygame


class TelaGameOver:
    def __init__(self, window):
        self.window = window
        self.clock = pygame.time.Clock()
        self.fundo = window.copy()
        self.fundo.fill((65, 75, 85), special_flags=pygame.BLEND_RGB_MULT)
        self.titulo = pygame.font.Font(None, 116).render("GAME OVER", True, (255, 232, 179))
        self.fonte = pygame.font.Font(None, 36)
        pygame.mixer.music.load('sons_pygame/game_over.mp3')
        pygame.mixer.music.set_volume(0.4)
        pygame.mixer.music.play(0)
        self.reinicio = pygame.time.get_ticks() + 4000

    def desenhar(self):
        x, y = self.window.get_rect().center
        self.window.blit(self.fundo, (0, 0))
        painel = pygame.Rect(0, 0, 600, 250)
        painel.center = (x, y)
        pygame.draw.rect(self.window, (19, 45, 41), painel, border_radius=28)
        pygame.draw.rect(self.window, (220, 192, 125), painel, 3, border_radius=28)
        self.window.blit(self.titulo, self.titulo.get_rect(center=(x, y - 47)))
        segundos = max(0, (self.reinicio - pygame.time.get_ticks() + 999) // 1000)
        for texto, altura in [(f"Voltando à fase 1 em {segundos} s", 30),
                              ("R para reiniciar agora     •     Esc para sair", 76)]:
            linha = self.fonte.render(texto, True, (240, 248, 225))
            self.window.blit(linha, linha.get_rect(center=(x, y + altura)))
        pygame.display.flip()
        self.clock.tick(30)

    def update(self):
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                return "sair"
            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_r:
                    return "reiniciar"
                if evento.key == pygame.K_ESCAPE:
                    return "sair"
        if pygame.time.get_ticks() >= self.reinicio:
            return "reiniciar"
        return "gameover"
