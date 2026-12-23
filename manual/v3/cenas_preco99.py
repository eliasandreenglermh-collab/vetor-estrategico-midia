"""Cenas: 'Por que todo preço termina em 99?' (cartoon v3)."""
import math

import skia

from cartoon import (W, H, CX, CHAO_Y, PRETO, BRANCO, AMARELO, VERMELHO, AZUL, VERDE, LARANJA, P, S,
                     personagem, seta, etiqueta, texto, titulo, rrect, circ, forma, entra, fundo_cor, gondola,
                     loja_fundo)
from explicado import p, ease, clamp

FUNDO = fundo_cor((0.98, 0.9, 0.75))
SEM_POEIRA = True
CONTORNO = True
Y_LEG = 1625

SONS = {
    0: [("noventa", "pop", -14), ("centavos", "whoosh_curto", -16), ("troco", "impacto", -12)],
    1: [("cerebro", "pop", -15), ("esquerda", "whoosh_curto", -15), ("grava", "carimbo", -13), ("dez", "whoosh_rev", -14)],
    2: [("centavo", "pop", -15), ("barato", "moedas", -14), ("efeito", "impacto", -12)],
    3: [("funciona", "pop", -15), ("trinta", "impacto", -10), ("noventa", "tique", -15)],
    4: [("arredonde", "whoosh_curto", -14), ("dez", "carimbo", -12), ("sabe", "pop", -15)],
}
POPS = {}
PUNCH = {0: ["noventa", "troco"], 1: ["grava"], 2: ["barato", "efeito"], 3: ["trinta"], 4: ["dez"]}
TREME = {0: ["troco"], 3: ["trinta"]}
CHAVES = {"noventa", "nove", "centavos", "centavo", "troco", "cerebro", "esquerda", "grava", "dez", "barato",
          "efeito", "digito", "trinta", "tres", "arredonde", "funciona"}
REVELA = {0: "troco", 3: "trinta"}


def plaquinha(c, x, y, s, inteiro, cent, a=1.0, rgb=AMARELO, foco=0.0, ang=0.0):
    """etiqueta de preço; foco 0..1 apaga tudo menos o primeiro dígito"""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    pth = skia.Path(); pth.moveTo(-230, -110); pth.lineTo(170, -110); pth.lineTo(240, 0); pth.lineTo(170, 110); pth.lineTo(-230, 110); pth.close()
    forma(c, pth, rgb, a, 9)
    circ(c, 160, 0, 16, BRANCO, a, 6)
    texto(c, "R$", -175, 18, 50, PRETO, a, contorno=False)
    f_a = 1 - 0.85 * foco
    from silhueta import larg
    tam = 190 if len(inteiro) == 1 else 150
    x0 = -140
    texto(c, inteiro[0], x0, 70, tam, PRETO, a, contorno=False, alinha="e")
    x = x0 + larg(inteiro[0], tam, 900, 0.02)
    if len(inteiro) > 1:
        texto(c, inteiro[1:], x, 70, tam, PRETO, a * f_a, contorno=False, alinha="e")
        x += larg(inteiro[1:], tam, 900, 0.02)
    texto(c, "," + cent, x + 4, -10, 80, PRETO, a * f_a, contorno=False, alinha="e")
    c.restore()


def balanca(c, x, y, s, inclina, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawLine(0, 0, 0, 380, S(12, PRETO, a)); rrect(c, -120, 370, 240, 40, 12, (0.6, 0.6, 0.65), a, 7)
    c.rotate(inclina)
    c.drawLine(-330, 0, 330, 0, S(12, PRETO, a))
    circ(c, 0, 0, 22, AMARELO, a, 6)
    c.restore()


def _titulo(c):
    titulo(c, [("POR QUE TODO PREÇO", BRANCO)], 210, 100)
    titulo(c, [("TERMINA EM", BRANCO), ("99?", AMARELO)], 330, 112)


def _abertura(c, t, expr="duvida"):
    loja_fundo(c, geladeira=False)
    _titulo(c)
    pul = 1 + 0.04 * math.sin(t * 6)
    plaquinha(c, CX + 170, 640, 0.95 * pul, "9", "99", ang=-0.08)
    personagem(c, CX - 220, CHAO_Y + 230, 1.25, expr=expr, bracos="cabeca", t=t, olhar=(0.8, -0.6))


def cena0(c, t, B):
    tt = B.T("troco")
    _abertura(c, t, "duvida" if t < tt - 0.1 else "esperto")
    if t > tt - 0.15:
        e = entra(t, tt - 0.15)
        c.save(); c.translate(CX + 220, 1000); c.scale(e, e)
        circ(c, -150, 0, 46, (0.85, 0.7, 0.4), 1, 7); texto(c, "1¢", -150, 16, 40, PRETO, contorno=False)
        c.drawLine(-195, -45, -105, 45, S(14, VERMELHO)); c.drawLine(-105, -45, -195, 45, S(14, VERMELHO))
        etiqueta(c, "NÃO É O TROCO", 90, 0, 46, VERMELHO, ang=-0.05)
        c.restore()


def cena1(c, t, B):
    tc = B.T("cerebro"); te = B.T("esquerda"); tg = B.T("grava"); td = B.T("dez")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.55, 0.4, 0.9)))
    titulo(c, [("SEU CÉREBRO LÊ", BRANCO)], 210, 100)
    titulo(c, [("DA", BRANCO), ("ESQUERDA", AMARELO), ("PRA DIREITA", BRANCO)], 320, 90)
    foco = ease(clamp((t - tg + 0.2) / 0.5))
    plaquinha(c, CX, 640, 1.25, "9", "99", 1.0, AMARELO, foco)
    # varredura de leitura
    if te - 0.3 < t < tg + 0.2:
        k = clamp((t - te + 0.3) / 0.9)
        x = CX - 250 + 520 * k
        seta(c, CX - 260, 820, x, 820, BRANCO, 1.0, 14)
    if t > tg - 0.1:
        e = entra(t, tg - 0.1)
        c.save(); c.translate(CX - 220, 980); c.scale(e, e)
        rrect(c, -150, -80, 300, 160, 80, BRANCO, 1, 7)
        texto(c, "\"9\"", 0, 30, 90, PRETO, contorno=False)
        c.restore()
    if t > td - 0.2:
        e = entra(t, td - 0.2)
        c.save(); c.translate(CX + 230, 1000); c.scale(e, e)
        texto(c, "10", 0, 40, 130, BRANCO)
        c.drawLine(-90, -60, 90, 70, S(18, VERMELHO)); c.drawLine(90, -60, -90, 70, S(18, VERMELHO))
        c.restore()
    personagem(c, CX - 260, CHAO_Y + 280, 0.75, expr="esperto" if t > tg else "normal", bracos="aponta", t=t)


def cena2(c, t, B):
    tb = B.T("barato"); te = B.T("efeito")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.35, 0.72, 0.95)))
    titulo(c, [("UM CENTAVO", AMARELO), ("DE DIFERENÇA", BRANCO)], 220, 96)
    k = ease(clamp((t - tb + 0.4) / 0.6))
    ang = 12 * k
    balanca(c, CX, 820, 1.0, ang)
    dy = 330 * math.sin(math.radians(ang)); dx = 330 * math.cos(math.radians(ang))
    plaquinha(c, CX - dx + 60, 820 - dy - 80, 0.55, "9", "99", 1.0, VERDE)
    plaquinha(c, CX + dx - 60, 820 + dy - 80, 0.55, "10", "00", 1.0, VERMELHO)
    if t > tb - 0.1:
        etiqueta(c, "PARECE BEM MAIS BARATO", CX, 1330, 44, VERDE, a=p(t, tb - 0.1, 0.3))
    if t > te - 0.2:
        e = entra(t, te - 0.2)
        c.save(); c.translate(CX, 470); c.scale(e, e)
        etiqueta(c, "EFEITO DO DÍGITO À ESQUERDA", 0, 0, 44, PRETO, AMARELO, ang=-0.03)
        c.restore()


def cena3(c, t, B):
    tt = B.T("trinta")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((1.0, 0.82, 0.25)))
    c.save(); c.translate(CX, 640); c.rotate(t * 8)
    for i in range(16):
        c.rotate(360 / 16)
        pth = skia.Path(); pth.moveTo(0, 0); pth.lineTo(-70, -1400); pth.lineTo(70, -1400); pth.close()
        c.drawPath(pth, P((1, 1, 1), 0.22))
    c.restore()
    titulo(c, [("NUM GRANDE VAREJISTA DOS EUA", BRANCO)], 210, 60)
    if t > tt - 0.15:
        e = entra(t, tt - 0.15)
        c.save(); c.translate(CX, 440); c.scale(e, e)
        texto(c, "ATÉ 33%", 0, 90, 190, BRANCO)
        c.restore()
        titulo(c, [("DOS PREÇOS TERMINAVAM EM", BRANCO), ("99", VERMELHO)], 640, 56, p(t, tt, 0.3))
    # grade de etiquetas: 1 em cada 3 acende
    for i in range(9):
        col, lin = i % 3, i // 3
        ponta = i % 3 == 1
        a = p(t, 0.2 + i * 0.08, 0.2)
        cor = VERMELHO if (ponta and t > tt) else (0.95, 0.95, 0.95)
        plaquinha(c, 200 + col * 340, 820 + lin * 230, 0.42, str(3 + i), "99" if ponta else ["49", "90", "00"][i % 3], a, cor)


def cena4(c, t, B):
    ta = B.T("arredonde"); td = B.T("dez"); ts = B.T("sabe")
    if t < ts - 0.5:
        c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.3, 0.78, 0.45)))
        titulo(c, [("A SAÍDA:", BRANCO), ("ARREDONDE", AMARELO)], 220, 100)
        plaquinha(c, CX - 160, 560, 0.75, "9", "99")
        if t > td - 0.3:
            seta(c, CX - 160, 720, CX + 150, 860, BRANCO, p(t, td - 0.3, 0.2))
            e = entra(t, td - 0.2)
            c.save(); c.translate(CX + 200, 950); c.scale(e, e)
            texto(c, "= R$ 10", 0, 40, 120, BRANCO)
            c.restore()
        personagem(c, CX - 230, CHAO_Y + 260, 1.1, expr="esperto", bracos="aponta", t=t)
    else:
        _abertura(c, t)


CENAS = [cena0, cena1, cena2, cena3, cena4]
