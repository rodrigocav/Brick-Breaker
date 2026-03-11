import pygame
import random

# -----------------------
# CONFIGURAÇÕES
# -----------------------

LARGURA = 800
ALTURA = 600
LARGURA_BARRA = 100
ALTURA_BARRA = 20
RAIO_BOLA = 10
LARGURA_BLOCO = 60
ALTURA_BLOCO = 20

PRETO = (0, 0, 0)
BRANCO = (255, 255, 255)
VERDE = (0, 255, 0)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)
AMARELO = (255, 255, 0)
CINZA = (200, 200, 200)

pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Breakout - Projeto de Ciência da Computação")
clock = pygame.time.Clock()
fonte = pygame.font.SysFont("arial", 30)

# -----------------------
# CLASSES
# -----------------------

class Barra:
    def __init__(self):
        self.rect = pygame.Rect((LARGURA//2 - LARGURA_BARRA//2, ALTURA-50),
                                (LARGURA_BARRA, ALTURA_BARRA))
        self.vel = 8

    def mover(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.vel
        if keys[pygame.K_RIGHT] and self.rect.right < LARGURA:
            self.rect.x += self.vel

    def desenhar(self):
        pygame.draw.rect(tela, VERDE, self.rect)

class Bola:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = LARGURA // 2
        self.y = ALTURA // 2
        self.dx = 5 * random.choice([-1, 1])
        self.dy = -5

    def mover(self):
        self.x += self.dx
        self.y += self.dy
        if self.x - RAIO_BOLA <= 0 or self.x + RAIO_BOLA >= LARGURA:
            self.dx *= -1
        if self.y - RAIO_BOLA <= 0:
            self.dy *= -1

    def desenhar(self):
        pygame.draw.circle(tela, VERMELHO, (self.x, self.y), RAIO_BOLA)

class Bloco:
    def __init__(self, x, y, cor):
        self.rect = pygame.Rect(x, y, LARGURA_BLOCO, ALTURA_BLOCO)
        self.cor = cor

    def desenhar(self):
        pygame.draw.rect(tela, self.cor, self.rect)

# -----------------------
# FUNÇÕES AUXILIARES
# -----------------------

def criar_blocos():
    blocos = []
    cores = [AZUL, AMARELO, VERMELHO]
    for linha in range(5):
        for coluna in range(10):
            x = 10 + coluna * (LARGURA_BLOCO + 10)
            y = 50 + linha * (ALTURA_BLOCO + 5)
            blocos.append(Bloco(x, y, cores[linha % len(cores)]))
    return blocos

def mostrar_botao(texto, x, y, w, h, cor_fundo, cor_texto):
    pygame.draw.rect(tela, cor_fundo, (x, y, w, h))
    render = fonte.render(texto, True, cor_texto)
    tela.blit(render, (x + (w - render.get_width())//2, y + (h - render.get_height())//2))
    return pygame.Rect(x, y, w, h)

# -----------------------
# FUNÇÃO PARA REINICIAR O JOGO
# -----------------------

def reiniciar_jogo():
    global barra, bola, blocos, pontuacao, game_over
    barra = Barra()
    bola.reset()
    blocos = criar_blocos()
    pontuacao = 0
    game_over = False

# -----------------------
# LOOP PRINCIPAL
# -----------------------

barra = Barra()
bola = Bola()
blocos = criar_blocos()
pontuacao = 0
game_over = False
rodando = True

while rodando:
    clock.tick(60)
    tela.fill(PRETO)
    keys = pygame.key.get_pressed()

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.MOUSEBUTTONDOWN and game_over:
            mouse_pos = evento.pos
            if botao_reiniciar.collidepoint(mouse_pos):
                reiniciar_jogo()

    if not game_over:
        barra.mover(keys)
        bola.mover()

        # Colisão bola-barra
        if barra.rect.collidepoint(bola.x, bola.y + RAIO_BOLA):
            bola.dy *= -1
            offset = (bola.x - barra.rect.centerx) / (LARGURA_BARRA / 2)
            bola.dx += offset * 2

        # Colisão bola-blocos
        for bloco in blocos[:]:
            if bloco.rect.collidepoint(bola.x, bola.y):
                bola.dy *= -1
                blocos.remove(bloco)
                pontuacao += 10

        if bola.y - RAIO_BOLA > ALTURA:
            game_over = True

    # Desenhar elementos
    barra.desenhar()
    bola.desenhar()
    for bloco in blocos:
        bloco.desenhar()
    texto = fonte.render(f"Score: {pontuacao}", True, BRANCO)
    tela.blit(texto, (10, 10))

    # Mensagens de Game Over ou Vitória
    if game_over:
        if len(blocos) == 0:
            msg = fonte.render("PARABÉNS! VOCÊ VENCEU! 🎉", True, VERDE)
        else:
            msg = fonte.render("GAME OVER! :(", True, VERMELHO)
        tela.blit(msg, (LARGURA//2 - msg.get_width()//2, ALTURA//2 - 50))

        # Botão de jogar novamente
        botao_reiniciar = mostrar_botao("Jogar Novamente", LARGURA//2 - 100, ALTURA//2 + 20, 200, 50, CINZA, BRANCO)

    pygame.display.update()

pygame.quit()