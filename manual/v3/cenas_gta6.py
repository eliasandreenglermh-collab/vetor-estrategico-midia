"""Cenas: 'Por que 32 milhões compraram o GTA 6 antes de existir?' (cartoon v3 + retenção)."""
import math

import skia

from cartoon import (W, H, CX, CHAO_Y, PRETO, BRANCO, AMARELO, VERMELHO, AZUL, VERDE, LARANJA, ROXO, P, S,
                     personagem, seta, etiqueta, texto, titulo, rrect, circ, forma, entra, fundo_cor)
from explicado import p, ease, clamp

FUNDO = fundo_cor((0.12, 0.08, 0.25))
SEM_POEIRA = True
CONTORNO = True
Y_LEG = 1625

SONS = {
    0: [("trinta", "impacto", -11), ("jogo", "pop", -15), ("existia", "whoosh_rev", -14), ("que", "tique", -18)],
    1: [("trailer", "whoosh_curto", -15), ("noventa", "moedas", -13), ("jogo", "pop", -15), ("tres", "impacto", -12)],
    2: [("truque", "riser", -18), ("adiaram", "carimbo", -12), ("afastou", "pop", -16), ("fila", "impacto", -11)],
    3: [("resultado", "riser", -18), ("bilhoes", "moedas", -11), ("cinco", "impacto", -11)],
    4: [("segredo", "pop", -15), ("fila", "carimbo", -12), ("loja", "whoosh_curto", -15)],
}
POPS = {}
PUNCH = {0: ["trinta", "existia"], 1: ["noventa", "tres"], 2: ["adiaram", "fila"], 3: ["bilhoes", "cinco"], 4: ["fila"]}
TREME = {0: ["trinta"], 2: ["fila"], 3: ["bilhoes"]}
CHAVES = {"trinta", "milhoes", "jogo", "existia", "trailer", "noventa", "tres", "anos", "truque", "adiaram", "fila",
          "bilhoes", "cinco", "segredo", "loja", "dois"}
REVELA = {0: "trinta", 2: "fila", 3: "bilhoes"}

CAMISAS = [AZUL, VERMELHO, VERDE, LARANJA, ROXO, (0.95, 0.45, 0.65), (0.2, 0.75, 0.8), AMARELO]


def noite(c, t):
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.12, 0.08, 0.25)))
    for k in range(40):
        x = (k * 271) % (W + 200) - 100; y = (k * 137) % 700
        a = 0.4 + 0.4 * math.sin(t * 2 + k)
        c.drawCircle(x, y, 3, P((1, 1, 1), a))
    c.drawRect(skia.Rect.MakeXYWH(-300, 1250, W + 600, H), P((0.22, 0.2, 0.3)))


def loja(c, x, y, a=1.0, t=0.0, placa="EM BREVE"):
    rrect(c, x - 260, y - 520, 520, 520, 12, (0.25, 0.22, 0.4), a, 8)
    rrect(c, x - 290, y - 600, 580, 100, 16, VERMELHO, a, 8)
    texto(c, "GAME STORE", x, y - 530, 52, BRANCO, a, contorno=False)
    rrect(c, x - 200, y - 440, 400, 300, 10, (0.55, 0.8, 1.0), a, 7)
    caixa_jogo(c, x, y - 200, 0.8, a)
    rrect(c, x - 150, y - 120, 300, 120, 0, (0.18, 0.16, 0.3), a, 7)
    etiqueta(c, placa, x, y - 470, 34, AMARELO, PRETO, a, ang=-0.05 + 0.02 * math.sin(t * 3))


def caixa_jogo(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -260, 220, 260, 10, (0.15, 0.15, 0.2), a, 7)
    rrect(c, -95, -245, 190, 70, 6, (1.0, 0.45, 0.7), a, 5)
    texto(c, "GTA 6", 0, -195, 46, BRANCO, a, contorno=False)
    texto(c, "?", 0, -40, 150, AMARELO, a)
    c.restore()


def fila(c, x0, y, n, t, a=1.0, esc=0.42, passo=95):
    for i in range(n):
        personagem(c, x0 - i * passo, y, esc, a, expr="feliz" if i % 3 else "normal", t=t + i * 0.7,
                   camisa=CAMISAS[i % len(CAMISAS)], cabelo=[(0.35, 0.2, 0.1), (0.1, 0.1, 0.1), (0.85, 0.65, 0.2)][i % 3],
                   bracos="baixo")


def contador_txt(v):
    return f"{int(v):,}".replace(",", ".")


def _abertura(c, t, n_tx=1.0):
    noite(c, t)
    titulo(c, [("32 MILHÕES", AMARELO), ("PAGARAM POR UM", BRANCO)], 200, 96)
    titulo(c, [("JOGO QUE NÃO EXISTIA", BRANCO)], 310, 96)
    loja(c, CX + 250, 1250, t=t)
    fila(c, CX + 20, 1270, 7, t)
    texto(c, contador_txt(32_500_000 * n_tx), CX, 520, 120, AMARELO)
    texto(c, "PESSOAS NA FILA", CX, 590, 40, BRANCO)


def cena0(c, t, B):
    te = B.T("existia")
    k = ease(clamp(t / 1.4))
    _abertura(c, t, k)
    if t > B.dur - 1.0:
        e = entra(t, B.dur - 1.0)
        c.save(); c.translate(CX, 760); c.scale(e, e)
        etiqueta(c, "POR QUÊ?", 0, 0, 80, VERMELHO, ang=-0.05)
        c.restore()


def tela_video(c, x, y, s, a, views, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -300, -180, 600, 360, 24, (0.1, 0.1, 0.12), a, 9)
    rrect(c, -270, -150, 540, 260, 10, (0.9, 0.35, 0.55), a, 6)
    pth = skia.Path(); pth.moveTo(-40, -70); pth.lineTo(60, -20); pth.lineTo(-40, 30); pth.close()
    forma(c, pth, BRANCO, a, 6)
    texto(c, "TRAILER", 0, 95, 40, BRANCO, a, contorno=False)
    texto(c, views, 0, 160, 46, AMARELO, a, contorno=False)
    c.restore()


def calendario(c, x, y, s, ano, a=1.0, rgb=VERMELHO):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -120, -120, 240, 240, 18, BRANCO, a, 8)
    rrect(c, -120, -120, 240, 70, 18, rgb, a, 8)
    texto(c, ano, 0, 70, 70, PRETO, a, contorno=False)
    c.restore()


def cena1(c, t, B):
    tt = B.T("trailer"); tn = B.T("noventa"); tj = B.T("jogo"); t3 = B.T("tres")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.35, 0.62, 0.95)))
    titulo(c, [("O TRAILER:", BRANCO), ("2023", AMARELO)], 220, 100)
    v = 93_000_000 * ease(clamp((t - tn + 0.3) / 1.2))
    e = entra(t, tt - 0.2)
    if e > 0:
        c.save(); c.translate(CX, 640); c.scale(e, e)
        tela_video(c, 0, 0, 1.2, 1.0, contador_txt(v) + " views" if t > tn - 0.3 else "", t)
        c.restore()
    if t > tn + 0.6:
        etiqueta(c, "EM 24 HORAS", CX, 920, 46, AMARELO, PRETO, p(t, tn + 0.6, 0.3))
    if t > tj - 0.2:
        a = p(t, tj - 0.2, 0.3)
        calendario(c, 240, 1180, 0.75, "2023", a)
        if t > t3 - 0.3:
            seta(c, 360, 1180, W - 360, 1180, AMARELO, p(t, t3 - 0.3, 0.3))
            calendario(c, W - 240, 1180, 0.75 * max(entra(t, t3 - 0.2), 0.01), "2026", 1.0, VERDE)
            etiqueta(c, "3 ANOS DEPOIS", CX, 1320, 40, VERMELHO, a=p(t, t3, 0.3))
    personagem(c, 140, CHAO_Y + 300, 0.7, expr="susto" if t > tn else "normal", bracos="maos", t=t, olhar=(1, -0.5))


def cena2(c, t, B):
    ttr = B.T("truque"); ta = B.T("adiaram"); tf = B.T("fila")
    noite(c, t)
    titulo(c, [("O TRUQUE", AMARELO)], 220, 110)
    n = 4 + int(10 * ease(clamp((t - ta) / (tf - ta + 0.5))))
    loja(c, CX + 300, 1250, t=t, placa="ADIADO" if t > ta else "EM BREVE")
    fila(c, CX + 70, 1270, n, t, esc=0.36, passo=78)
    for i, tt in enumerate((ta, ta + 0.9)):
        if t > tt - 0.1:
            e = entra(t, tt - 0.1)
            c.save(); c.translate(CX - 120 + i * 240, 560 + i * 90); c.rotate(-8 + 16 * i); c.scale(e, e)
            rrect(c, -170, -55, 340, 110, 14, BRANCO, 1, 9)
            texto(c, "ADIADO", 0, 26, 74, VERMELHO, contorno=False)
            c.restore()
    if t > tf - 0.2:
        e = entra(t, tf - 0.2)
        c.save(); c.translate(CX, 860); c.scale(e, e)
        etiqueta(c, "A FILA SÓ CRESCEU", 0, 0, 60, VERDE, ang=-0.04)
        c.restore()


def cena3(c, t, B):
    tb = B.T("bilhoes"); tc = B.T("cinco")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.25, 0.78, 0.45)))
    c.save(); c.translate(CX, 640); c.rotate(t * 8)
    for i in range(16):
        c.rotate(360 / 16)
        pth = skia.Path(); pth.moveTo(0, 0); pth.lineTo(-70, -1400); pth.lineTo(70, -1400); pth.close()
        c.drawPath(pth, P((1, 1, 1), 0.18))
    c.restore()
    titulo(c, [("NO PRIMEIRO DIA:", BRANCO)], 220, 90)
    if t > tb - 0.2:
        v = 3.79 * ease(clamp((t - tb + 0.2) / 0.9))
        e = entra(t, tb - 0.2)
        c.save(); c.translate(CX, 470); c.scale(e, e)
        texto(c, f"US$ {v:.2f} BI".replace(".", ","), 0, 0, 140, AMARELO)
        c.restore()
    # barras GTA 5 x GTA 6
    k = ease(clamp((t - tc + 0.4) / 0.8))
    base = 1300
    for i, (rot, val, rgb) in enumerate((("GTA 5", 0.8, (0.6, 0.6, 0.65)), ("GTA 6", 3.79, VERMELHO))):
        x = CX - 200 + i * 400
        h = 560 * val / 3.79 * (k if i == 1 else 1) * p(t, 0.3, 0.4)
        rrect(c, x - 110, base - h, 220, h, 14, rgb, 1, 8)
        texto(c, rot, x, base + 60, 46, BRANCO)
    if t > tc - 0.1:
        e = entra(t, tc - 0.1)
        c.save(); c.translate(CX + 200, 640); c.scale(e, e)
        etiqueta(c, "QUASE 5x", 0, 0, 64, PRETO, AMARELO, ang=-0.06)
        c.restore()


def cena4(c, t, B):
    ts = B.T("segredo"); tf = B.T("fila"); tl = B.T("loja")
    if t < B.T("isso") - 0.3:
        noite(c, t)
        titulo(c, [("O SEGREDO:", AMARELO)], 220, 100)
        titulo(c, [("CRIE A FILA", BRANCO)], 340, 110)
        titulo(c, [("ANTES DA LOJA", BRANCO)], 460, 110)
        loja(c, CX + 250, 1250, t=t, placa="EM BREVE")
        fila(c, CX + 20, 1270, 7, t)
        personagem(c, 200, CHAO_Y + 280, 0.85, expr="esperto", bracos="aponta", t=t)
    else:
        _abertura(c, t, 1.0)


CENAS = [cena0, cena1, cena2, cena3, cena4]
