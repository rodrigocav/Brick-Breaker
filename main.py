import pygame
import random

# -----------------------
# CONFIGURAÇÕES
# -----------------------

LARGURA = 800
ALTURA = 600
LARGURA_BARRA = 110
ALTURA_BARRA = 18
RAIO_BOLA = 9
LARGURA_BLOCO = 64
ALTURA_BLOCO = 22

PALETA_FUNDO = (15, 15, 15)
PALETA_TEXTO_GERAL = (230, 230, 230)
PALETA_BARRA = (50, 220, 100)
PALETA_BOLA = (240, 60, 60)
PALETA_LINHA_1 = (0, 150, 255)
PALETA_LINHA_2 = (255, 215, 0)
PALETA_LINHA_3 = (210, 40, 40)
PALETA_LINHA_4 = (47, 79, 79)
PALETA_LINHA_5 = (160, 82, 45)
PALETA_MENSAGEM = (255, 50, 50)
PALETA_BOTAO_NORMAL = (150, 150, 150)
PALETA_BOTAO_ACENDER = (255, 255, 255)

pygame.init()
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Breakout - Projeto de Ciência da Computação")
clock = pygame.time.Clock()
fonte_pontos = pygame.font.SysFont("arial", 28, bold=True)
fonte_mestre = pygame.font.SysFont("arial", 48, bold=True)
fonte_botao = pygame.font.SysFont("arial", 32)


class Barra:
    def __init__(self):
        self.rect = pygame.Rect((LARGURA // 2 - LARGURA_BARRA // 2, ALTURA - 50),
                                (LARGURA_BARRA, ALTURA_BARRA))
        self.vel = 9

    def mover(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left > 0:
            self.rect.x -= self.vel
        if keys[pygame.K_RIGHT] and self.rect.right < LARGURA:
            self.rect.x += self.vel

    def desenhar(self):
        pygame.draw.rect(tela, PALETA_BARRA, self.rect)
        pygame.draw.rect(tela, (255, 255, 255), self.rect, 1)


class Bola:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = LARGURA // 2
        self.y = ALTURA // 2 + 100
        self.dx = 6 * random.choice([-1, 1])
        self.dy = -6

    def mover(self):
        self.x += self.dx
        self.y += self.dy
        if self.x - RAIO_BOLA <= 0 or self.x + RAIO_BOLA >= LARGURA:
            self.dx *= -1
        if self.y - RAIO_BOLA <= 0:
            self.dy *= -1

    def desenhar(self):
        pygame.draw.circle(tela, PALETA_BOLA, (int(self.x), int(self.y)), RAIO_BOLA)


class Bloco:
    def __init__(self, x, y, cor):
        self.rect = pygame.Rect(x, y, LARGURA_BLOCO, ALTURA_BLOCO)
        self.cor = cor

    def desenhar(self):
        pygame.draw.rect(tela, self.cor, self.rect)
        pygame.draw.rect(tela, (20, 20, 20), self.rect, 1)

# FUNÇÕES AUXILIARES

def criar_blocos():
    blocos = []
    cores = [PALETA_LINHA_1, PALETA_LINHA_2, PALETA_LINHA_3, PALETA_LINHA_4, PALETA_LINHA_5]

    total_blocos_horizontais = 10
    espacamento = 4
    area_blocos_largura = (LARGURA_BLOCO * total_blocos_horizontais) + (espacamento * (total_blocos_horizontais - 1))
    margem_esquerda = (LARGURA - area_blocos_largura) // 2

    for linha in range(5):
        for coluna in range(10):
            x = margem_esquerda + coluna * (LARGURA_BLOCO + espacamento)
            y = 70 + linha * (ALTURA_BLOCO + espacamento)
            blocos.append(Bloco(x, y, cores[linha % len(cores)]))
    return blocos


# FUNÇÃO PARA REINICIAR O JOGO

def reiniciar_jogo():
    global barra, bola, blocos, pontuacao, game_over
    barra = Barra()
    bola.reset()
    blocos = criar_blocos()
    pontuacao = 0
    game_over = False


# LOOP PRINCIPAL

barra = Barra()
bola = Bola()
blocos = criar_blocos()
pontuacao = 0
game_over = False
rodando = True

area_botao_reiniciar = None

while rodando:
    clock.tick(60)
    tela.fill(PALETA_FUNDO)
    keys = pygame.key.get_pressed()
    mouse_pos = pygame.mouse.get_pos()

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.MOUSEBUTTONDOWN and game_over:
            if area_botao_reiniciar and area_botao_reiniciar.collidepoint(evento.pos):
                reiniciar_jogo()

    if not game_over:
        barra.mover(keys)
        bola.mover()

        if barra.rect.collidepoint(bola.x, bola.y + RAIO_BOLA):
            if bola.dy > 0:
                bola.dy *= -1
                offset = (bola.x - barra.rect.centerx) / (LARGURA_BARRA / 2)
                bola.dx = 8 * offset

        for bloco in blocos[:]:
            if bloco.rect.collidepoint(bola.x, bola.y):
                bola.dy *= -1
                blocos.remove(bloco)
                pontuacao += 10
                break

        if bola.y - RAIO_BOLA > ALTURA:
            game_over = True


    for bloco in blocos:
        bloco.desenhar()
    barra.desenhar()
    bola.desenhar()

    texto_pontos = fonte_pontos.render(f"PONTOS: {pontuacao:04}", True, PALETA_TEXTO_GERAL)
    tela.blit(texto_pontos, (20, 15))

    if game_over:
        overlay = pygame.Surface((LARGURA, ALTURA))
        overlay.set_alpha(128)
        overlay.fill((0, 0, 0))
        tela.blit(overlay, (0, 0))

        if len(blocos) == 0:
            msg_texto = "VITÓRIA!"
            msg_cor = PALETA_BARRA
        else:
            msg_texto = "GAME OVER!"
            msg_cor = PALETA_MENSAGEM

        msg_render = fonte_mestre.render(msg_texto, True, msg_cor)
        tela.blit(msg_render, (LARGURA // 2 - msg_render.get_width() // 2, ALTURA // 2 - 60))

        texto_reiniciar = "REINICIAR"

        cor_botao_atual = PALETA_BOTAO_NORMAL

        render_temp = fonte_botao.render(texto_reiniciar, True, cor_botao_atual)
        largura_txt = render_temp.get_width()
        altura_txt = render_temp.get_height()
        posX_txt = LARGURA // 2 - largura_txt // 2
        posY_txt = ALTURA // 2 + 30

        area_botao_reiniciar = pygame.Rect(posX_txt, posY_txt, largura_txt, altura_txt)

        if area_botao_reiniciar.collidepoint(mouse_pos):
            cor_botao_atual = PALETA_BOTAO_ACENDER

        render_reiniciar = fonte_botao.render(texto_reiniciar, True, cor_botao_atual)
        tela.blit(render_reiniciar, (posX_txt, posY_txt))

    pygame.display.update()

pygame.quit()
