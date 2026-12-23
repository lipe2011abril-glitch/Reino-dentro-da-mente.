
import pygame
import math
import random

pygame.init()

# =====================================
# CONFIGURACOES
# =====================================

W, H = 720, 900

tela = pygame.display.set_mode((W, H))
pygame.display.set_caption("Reino Dentro da Mente")

clock = pygame.time.Clock()

BRANCO = (255, 245, 245)
PRETO = (15, 12, 25)
VERDE = (40, 140, 65)
ROSA = (255, 120, 170)
VERMELHO = (205, 0, 35)
OURO = (255, 210, 70)

fonte = pygame.font.SysFont("serif", 27, bold=True)
pequena = pygame.font.SysFont("serif", 19)
fonte_dialogo = pygame.font.SysFont("serif", 24, bold=True)

# =====================================
# TELA INICIAL
# =====================================

tela_inicial = True
botao_jogar = pygame.Rect(235, 550, 250, 85)


def desenhar_tela_inicial():

    tela.fill((25, 12, 35))

    random.seed(20)

    for i in range(65):
        x = random.randint(0, W)
        y = random.randint(0, H)
        pygame.draw.circle(tela, (100, 75, 115), (x, y), 2)

    pygame.draw.circle(tela, VERMELHO, (360, 410), 35)

    for i in range(6):
        ang = i * math.pi / 3
        x = int(360 + math.cos(ang) * 35)
        y = int(410 + math.sin(ang) * 35)

        pygame.draw.circle(tela, (230, 40, 70), (x, y), 22)

    pygame.draw.circle(tela, (100, 0, 15), (360, 410), 12)

    titulo = fonte.render("Reino Dentro da Mente", True, BRANCO)
    tela.blit(titulo, titulo.get_rect(center=(W//2, 280)))

    subtitulo = pequena.render(
        "Uma jornada dentro de si mesmo", True, ROSA
    )
    tela.blit(subtitulo, subtitulo.get_rect(center=(W//2, 475)))

    pygame.draw.rect(tela, ROSA, botao_jogar, border_radius=22)
    pygame.draw.rect(tela, BRANCO, botao_jogar, 3, border_radius=22)

    texto = fonte.render("JOGAR", True, BRANCO)
    tela.blit(texto, texto.get_rect(center=botao_jogar.center))


# =====================================
# FASES
# =====================================

fases = [
    {
        "nome": "Floresta do Silencio",
        "fundo": (15, 45, 35),
        "item": "cristal",
        "cor": (70, 220, 255)
    },
    {
        "nome": "Vale da Ansiedade",
        "fundo": (45, 25, 65),
        "item": "luz",
        "cor": (255, 220, 90)
    },
    {
        "nome": "Labirinto dos Pensamentos",
        "fundo": (25, 30, 65),
        "item": "estrela",
        "cor": (220, 220, 255)
    },
    {
        "nome": "Jardim da Esperanca",
        "fundo": (30, 65, 40),
        "item": "flor",
        "cor": (255, 120, 190)
    },
    {
        "nome": "Castelo dos Lirios",
        "fundo": (35, 20, 45),
        "item": "final",
        "cor": VERMELHO
    }
]

fase = 0
coletados = 0
objetos = []

final_ativado = False
tempo_final = 0


# =====================================
# PERSONAGEM
# =====================================

px = 180
py = 450

velocidade = 4


# =====================================
# ANALOGICO VIRTUAL
# =====================================

CX = 105
CY = 770
RAIO = 65

ax = CX
ay = CY

arrastando = False


def mover_analogo(pos):

    global ax, ay

    dx = pos[0] - CX
    dy = pos[1] - CY

    distancia = math.hypot(dx, dy)

    if distancia > RAIO:
        dx = dx / distancia * RAIO
        dy = dy / distancia * RAIO

    ax = CX + dx
    ay = CY + dy


def desenhar_analogo():

    pygame.draw.circle(tela, (65, 65, 80), (CX, CY), RAIO)
    pygame.draw.circle(tela, (150, 150, 165), (CX, CY), RAIO, 4)

    pygame.draw.circle(
        tela, (225, 225, 235),
        (int(ax), int(ay)), 27
    )


def movimento():

    global px, py

    dx = (ax - CX) / RAIO
    dy = (ay - CY) / RAIO

    distancia = math.hypot(dx, dy)

    if distancia > 1:
        dx /= distancia
        dy /= distancia

    px += dx * velocidade
    py += dy * velocidade

    px = max(40, min(1360, px))
    py = max(100, min(850, py))


# =====================================
# CAMERA
# =====================================

def camera(x, y):

    return (
        int(x - px + W / 2),
        int(y - py + H / 2)
    )


# =====================================
# PRINCESA
# =====================================

def desenhar_princesa():

    x, y = W // 2, H // 2

    pygame.draw.ellipse(
        tela, (95, 55, 35),
        (x-25, y-48, 50, 65)
    )

    pygame.draw.circle(
        tela, (245, 190, 155), (x, y-25), 19
    )

    pygame.draw.circle(tela, (85, 45, 25), (x-7, y-27), 3)
    pygame.draw.circle(tela, (85, 45, 25), (x+7, y-27), 3)

    pygame.draw.arc(
        tela, (95, 55, 35),
        (x-23, y-50, 46, 45),
        0, math.pi, 7
    )

    pygame.draw.polygon(
        tela, OURO,
        [
            (x-17, y-43),
            (x-13, y-62),
            (x-5, y-48),
            (x, y-67),
            (x+7, y-48),
            (x+15, y-62),
            (x+17, y-43)
        ]
    )

    pygame.draw.polygon(
        tela, (240, 100, 160),
        [
            (x-13, y-8),
            (x+13, y-8),
            (x+34, y+42),
            (x-34, y+42)
        ]
    )

    pygame.draw.circle(tela, OURO, (x, y+10), 5)


# =====================================
# OBJETOS
# =====================================

def criar_objetos():

    global objetos

    objetos = []

    for i in range(5):

        objetos.append({
            "x": random.randint(300, 1100),
            "y": random.randint(180, 780),
            "pegou": False
        })


def desenhar_objeto(obj):

    x, y = camera(obj["x"], obj["y"])

    if not (-50 < x < W+50 and -50 < y < H+50):
        return

    cor = fases[fase]["cor"]

    if fase == 0:

        pygame.draw.polygon(
            tela, cor,
            [
                (x, y-20),
                (x+15, y),
                (x, y+20),
                (x-15, y)
            ]
        )

    elif fase == 1:

        pygame.draw.circle(tela, cor, (x, y), 17)
        pygame.draw.circle(tela, BRANCO, (x, y), 7)

    elif fase == 2:

        pygame.draw.polygon(
            tela, cor,
            [
                (x, y-20),
                (x+7, y-5),
                (x+20, y),
                (x+7, y+5),
                (x, y+20),
                (x-7, y+5),
                (x-20, y),
                (x-7, y-5)
            ]
        )

    elif fase == 3:

        pygame.draw.circle(tela, cor, (x, y), 12)

        for i in range(5):

            ang = i * math.pi * 2 / 5

            pygame.draw.circle(
                tela, cor,
                (
                    int(x+15*math.cos(ang)),
                    int(y+15*math.sin(ang))
                ), 9
            )


# =====================================
# AMIGO
# =====================================

def desenhar_amigo():

    x, y = camera(1020, 450)

    pygame.draw.circle(
        tela, (190, 145, 115), (x, y-25), 19
    )

    pygame.draw.polygon(
        tela, (70, 120, 220),
        [
            (x-20, y-5),
            (x+20, y-5),
            (x+30, y+50),
            (x-30, y+50)
        ]
    )

    pygame.draw.circle(tela, (80, 45, 30), (x-7, y-27), 3)
    pygame.draw.circle(tela, (80, 45, 30), (x+7, y-27), 3)


# =====================================
# CASTELO
# =====================================

def desenhar_castelo():

    x, y = camera(1190, 420)

    pygame.draw.rect(
        tela, (170, 135, 190),
        (x-100, y-110, 200, 180)
    )

    pygame.draw.rect(
        tela, (100, 70, 130),
        (x-25, y+5, 50, 65)
    )

    for lado in [-1, 1]:

        pygame.draw.rect(
            tela, (145, 105, 175),
            (x+lado*65-20, y-170, 40, 230)
        )

        pygame.draw.polygon(
            tela, (210, 80, 130),
            [
                (x+lado*65-25, y-170),
                (x+lado*65, y-220),
                (x+lado*65+25, y-170)
            ]
        )

    pygame.draw.polygon(
        tela, OURO,
        [
            (x, y-170),
            (x-15, y-120),
            (x+15, y-120)
        ]
    )


# =====================================
# DIALOGO FINAL
# =====================================

dialogos = [

    ("Amigo", "Voce finalmente chegou..."),

    ("Princesa", "Eu procurei tanto por voce."),

    ("Amigo", "Durante toda essa jornada, voce enfrentou seus medos."),

    ("Princesa", "Mas eu nao sabia se conseguiria chegar ate aqui."),

    ("Amigo", "Voce conseguiu. E nunca esteve tao longe quanto imaginava."),

    ("Princesa", "Eu so queria encontrar alguem que entendesse meu coracao."),

    ("Amigo", "Talvez voce tenha encontrado mais do que procurava."),

    ("Princesa", "O que voce quer dizer?"),

    ("Amigo", "Tenho uma ultima surpresa para voce...")

]

dialogo_atual = 0
dialogo_ativo = False

TEMPO_FALA = 3.5
tempo_proxima_fala = 0


def desenhar_dialogo():

    pygame.draw.rect(
        tela, (20, 12, 30),
        (25, 665, 670, 190),
        border_radius=20
    )

    pygame.draw.rect(
        tela, (180, 120, 160),
        (25, 665, 670, 190),
        3, border_radius=20
    )

    personagem, fala = dialogos[dialogo_atual]

    cor = OURO if personagem == "Amigo" else ROSA

    nome = fonte_dialogo.render(personagem, True, cor)
    tela.blit(nome, (50, 690))

    palavras = fala.split()
    linhas = []
    linha = ""

    for palavra in palavras:

        teste = linha + palavra + " "

        if fonte_dialogo.size(teste)[0] < 610:
            linha = teste
        else:
            linhas.append(linha)
            linha = palavra + " "

    linhas.append(linha)

    for i, texto in enumerate(linhas):

        imagem = pequena.render(texto, True, BRANCO)
        tela.blit(imagem, (50, 730 + i*28))


# =====================================
# BUQUE DE LIRIOS
# =====================================

def desenhar_petala(x, y, angulo, tamanho, abertura):

    comprimento = tamanho * abertura
    largura = tamanho * 0.30 * abertura

    pontos = []

    for u, lado in [
        (0, 0),
        (0.3, -0.8),
        (0.65, -1),
        (0.9, -0.6),
        (1, 0),
        (0.9, 0.6),
        (0.65, 1),
        (0.3, 0.8)
    ]:

        d = comprimento * u
        l = largura * lado

        xx = x + math.cos(angulo)*d
        xx -= math.sin(angulo)*l

        yy = y + math.sin(angulo)*d*0.65
        yy += math.cos(angulo)*l*0.65

        pontos.append((int(xx), int(yy)))

    pygame.draw.polygon(tela, (225, 0, 35), pontos)

    pygame.draw.lines(
        tela, (255, 90, 110),
        False, pontos, 2
    )


def desenhar_lirio(x, y, abertura):

    if abertura <= 0:
        return

    for i in range(6):

        angulo = i * math.pi / 3 - math.pi / 2

        desenhar_petala(x, y, angulo, 75, abertura)

    pygame.draw.circle(tela, (100, 0, 10), (x, y), 12)

    for i in range(6):

        angulo = i * math.pi / 3

        ex = x + math.cos(angulo)*22*abertura
        ey = y + math.sin(angulo)*15*abertura

        pygame.draw.line(
            tela, OURO,
            (x, y), (int(ex), int(ey)), 3
        )

        pygame.draw.circle(
            tela, OURO,
            (int(ex), int(ey)), 4
        )


def desenhar_buque(tempo):

    tela.fill((15, 10, 25))

    # Estrelas
    random.seed(20)

    for i in range(75):

        x = random.randint(0, W)
        y = random.randint(0, H)

        pygame.draw.circle(
            tela, (65, 45, 75), (x, y), 2
        )

    # Posicoes das flores
    flores = [
        (360, 250),
        (290, 300),
        (430, 300),
        (235, 380),
        (330, 385),
        (390, 385),
        (485, 380),
        (285, 460),
        (360, 445),
        (435, 460)
    ]

    base_x = 360
    base_y = 750

    # Caules e flores
    for i, (fx, fy) in enumerate(flores):

        atraso = i * 0.25

        crescimento = max(
            0, min(1, (tempo-atraso)/3)
        )

        abertura = max(
            0, min(1, (tempo-3-atraso)/4)
        )

        abertura = abertura*abertura*(3-2*abertura)

        bx = base_x + (fx-base_x)*0.12
        by = base_y

        atual_x = bx + (fx-bx)*crescimento
        atual_y = by + (fy-by)*crescimento

        pygame.draw.line(
            tela, VERDE,
            (base_x, base_y),
            (int(atual_x), int(atual_y)),
            8
        )

        # Folhas
        if crescimento > 0.4:

            pygame.draw.ellipse(
                tela, (35, 125, 55),
                (
                    int(atual_x-35),
                    int(atual_y+65),
                    65, 22
                )
            )

            pygame.draw.ellipse(
                tela, (35, 125, 55),
                (
                    int(atual_x+5),
                    int(atual_y+85),
                    65, 22
                )
            )

        # Lirios
        desenhar_lirio(
            int(atual_x),
            int(atual_y),
            abertura
        )

    # Laco vermelho
    pygame.draw.polygon(
        tela, (155, 0, 35),
        [
            (360, 690),
            (275, 720),
            (300, 805),
            (360, 760),
            (420, 805),
            (445, 720)
        ]
    )

    pygame.draw.ellipse(
        tela, (235, 30, 65),
        (325, 675, 70, 55)
    )

    # FRASE FINAL: SOMENTE APOS A ABERTURA
    if tempo >= 8:

        msg = fonte.render(
            "Liriros para meu delirio",
            True, BRANCO
        )

        tela.blit(
            msg,
            msg.get_rect(center=(W//2, 100))
        )


# =====================================
# DESENHAR MUNDO
# =====================================

def desenhar_mundo():

    tela.fill(fases[fase]["fundo"])

    caminho = camera(650, 450)

    pygame.draw.rect(
        tela, (75, 65, 65),
        (caminho[0]-800, caminho[1]-90, 1600, 180)
    )

    random.seed(5+fase)

    for i in range(55):

        wx = random.randint(0, 1400)
        wy = random.randint(100, 850)

        x, y = camera(wx, wy)

        if 0 < x < W and 0 < y < H:

            pygame.draw.circle(
                tela, (80, 100, 90), (x, y), 5
            )

    for obj in objetos:

        if not obj["pegou"]:
            desenhar_objeto(obj)

    if fase == 4:

        desenhar_castelo()
        desenhar_amigo()

    desenhar_princesa()


# =====================================
# PROXIMA FASE
# =====================================

def proxima_fase():

    global fase, coletados, px, py

    fase += 1
    coletados = 0

    px = 180
    py = 450

    if fase < 4:
        criar_objetos()


# =====================================
# INICIAR JOGO
# =====================================

criar_objetos()

rodando = True

while rodando:

    dt = clock.tick(60) / 1000
    agora = pygame.time.get_ticks()

    # TELA INICIAL
    if tela_inicial:

        for evento in pygame.event.get():

            if evento.type == pygame.QUIT:
                rodando = False

            if evento.type == pygame.KEYDOWN:

                if evento.key == pygame.K_ESCAPE:
                    rodando = False

            if evento.type == pygame.MOUSEBUTTONDOWN:

                if botao_jogar.collidepoint(evento.pos):
                    tela_inicial = False

            if evento.type == pygame.FINGERDOWN:

                pos = (
                    int(evento.x * W),
                    int(evento.y * H)
                )

                if botao_jogar.collidepoint(pos):
                    tela_inicial = False

        desenhar_tela_inicial()

        pygame.display.flip()
        continue

    # EVENTOS DO JOGO
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:
                rodando = False

        if not dialogo_ativo and not final_ativado:

            if evento.type == pygame.MOUSEBUTTONDOWN:

                distancia = math.hypot(
                    evento.pos[0]-CX,
                    evento.pos[1]-CY
                )

                if distancia < RAIO+35:

                    arrastando = True
                    mover_analogo(evento.pos)

            if evento.type == pygame.MOUSEMOTION:

                if arrastando:
                    mover_analogo(evento.pos)

            if evento.type == pygame.MOUSEBUTTONUP:

                arrastando = False
                ax, ay = CX, CY

            if evento.type == pygame.FINGERDOWN:

                pos = (
                    int(evento.x*W),
                    int(evento.y*H)
                )

                if math.hypot(pos[0]-CX, pos[1]-CY) < RAIO+35:

                    arrastando = True
                    mover_analogo(pos)

            if evento.type == pygame.FINGERMOTION:

                if arrastando:

                    mover_analogo(
                        (
                            int(evento.x*W),
                            int(evento.y*H)
                        )
                    )

            if evento.type == pygame.FINGERUP:

                arrastando = False
                ax, ay = CX, CY

    # DIALOGO AUTOMATICO
    if dialogo_ativo:

        if agora >= tempo_proxima_fala:

            dialogo_atual += 1

            if dialogo_atual >= len(dialogos):

                dialogo_ativo = False
                final_ativado = True

                tempo_final = agora

            else:

                tempo_proxima_fala = (
                    agora + int(TEMPO_FALA * 1000)
                )

    # MOVIMENTO
    if not final_ativado and not dialogo_ativo:
        movimento()

    # FASES 1 A 4
    if fase < 4:

        desenhar_mundo()

        for obj in objetos:

            if not obj["pegou"]:

                distancia = math.hypot(
                    px-obj["x"],
                    py-obj["y"]
                )

                if distancia < 55:

                    obj["pegou"] = True
                    coletados += 1

        # Portal
        if coletados >= 5:

            portal = camera(1300, 450)

            pygame.draw.circle(
                tela, (170, 80, 255), portal, 55
            )

            pygame.draw.circle(
                tela, BRANCO, portal, 35, 4
            )

            if math.hypot(px-1300, py-450) < 75:

                proxima_fase()

    # FASE 5
    elif fase == 4 and not final_ativado:

        desenhar_mundo()

        distancia = math.hypot(
            px-1020,
            py-450
        )

        if distancia < 100 and not dialogo_ativo:

            dialogo_ativo = True
            dialogo_atual = 0

            tempo_proxima_fala = (
                agora + int(TEMPO_FALA * 1000)
            )

    # INTERFACE
    if not final_ativado:

        if dialogo_ativo:

            desenhar_dialogo()

        else:

            desenhar_analogo()

            nome = pequena.render(
                fases[fase]["nome"],
                True, BRANCO
            )

            tela.blit(nome, (20, 25))

            if fase < 4:

                progresso = pequena.render(
                    "Objetos: " + str(coletados) + "/5",
                    True, BRANCO
                )

                tela.blit(progresso, (20, 60))

            else:

                aviso = pequena.render(
                    "Encontre seu amigo no castelo",
                    True, BRANCO
                )

                tela.blit(aviso, (20, 60))

    # FINAL - BUQUE DE LIRIOS
    else:

        tempo = (agora-tempo_final) / 1000

        desenhar_buque(tempo)

    pygame.display.flip()

pygame.quit()
