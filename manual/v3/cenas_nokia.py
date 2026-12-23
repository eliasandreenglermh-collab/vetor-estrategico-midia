"""Cenas: 'Por que a Nokia perdeu, se teve a ideia antes do iPhone?' (cartoon v3 + retenção)."""
import math

import skia

from cartoon import (W, H, CX, CHAO_Y, PRETO, BRANCO, AMARELO, VERMELHO, AZUL, VERDE, LARANJA, ROXO, P, S,
                     personagem, seta, etiqueta, texto, titulo, rrect, circ, forma, entra, fundo_cor)
from explicado import p, ease, clamp

FUNDO = fundo_cor((0.2, 0.45, 0.85))
SEM_POEIRA = True
CONTORNO = True
Y_LEG = 1625

SONS = {
    0: [("nokia", "pop", -14), ("iphone", "whoosh_curto", -15), ("antes", "impacto", -12)],
    1: [("engenheiros", "pop", -15), ("toque", "tique", -14), ("internet", "pop", -15), ("tres", "impacto", -12)],
    2: [("diretoria", "riser", -18), ("engavetou", "carimbo", -11), ("teclado", "pop", -15), ("arriscar", "whoosh_rev", -14)],
    3: [("metade", "moedas", -13), ("menos", "whoosh_rev", -12), ("tres", "impacto", -10)],
    4: [("proteger", "pop", -15), ("amanha", "impacto", -12), ("perdeu", "whoosh_rev", -14)],
}
POPS = {}
PUNCH = {0: ["antes"], 1: ["tres"], 2: ["engavetou"], 3: ["metade", "tres"], 4: ["amanha"]}
TREME = {2: ["engavetou"], 3: ["menos"]}
CHAVES = {"nokia", "iphone", "antes", "toque", "internet", "tres", "anos", "diretoria", "engavetou", "teclado",
          "metade", "menos", "cento", "lucro", "amanha", "dois"}
REVELA = {0: "antes", 2: "engavetou", 3: "menos"}

AZUL_NK = (0.07, 0.3, 0.75)


def cel_teclado(c, x, y, s=1.0, a=1.0, rgb=AZUL_NK):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -80, -220, 160, 440, 50, rgb, a, 8)
    rrect(c, -55, -180, 110, 110, 10, (0.65, 0.85, 0.55), a, 6)
    for i in range(4):
        for j in range(3):
            rrect(c, -55 + j * 40, -40 + i * 40, 30, 26, 8, (0.85, 0.88, 0.95), a, 4)
    texto(c, "NOKIA", 0, -195, 22, BRANCO, a, contorno=False)
    c.restore()


def cel_touch(c, x, y, s=1.0, a=1.0, t=0.0, rgb=(0.15, 0.15, 0.18)):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -230, 220, 460, 30, rgb, a, 8)
    rrect(c, -95, -200, 190, 380, 12, (0.4, 0.7, 1.0), a, 5)
    for i in range(3):
        for j in range(3):
            rrect(c, -75 + j * 55, -170 + i * 60, 40, 40, 10, [VERMELHO, AMARELO, VERDE, LARANJA, ROXO][(i * 3 + j) % 5], a, 4)
    circ(c, 0, 205, 12, (0.3, 0.3, 0.35), a, 4)
    c.restore()


def gaveta(c, x, y, abre, a=1.0):
    rrect(c, x - 260, y - 160, 520, 320, 16, (0.6, 0.4, 0.22), a, 9)
    dx = 0
    rrect(c, x - 230, y - 130 + 0, 460, 120, 10, (0.75, 0.52, 0.3), a, 7)
    rrect(c, x - 230, y + 10, 460, 120, 10, (0.75, 0.52, 0.3), a, 7)
    rrect(c, x - 40, y + 60, 80, 20, 8, (0.3, 0.2, 0.1), a, 4)
    rrect(c, x - 40, y - 80, 80, 20, 8, (0.3, 0.2, 0.1), a, 4)


def _abertura(c, t):
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.2, 0.45, 0.85)))
    titulo(c, [("POR QUE A", BRANCO), ("NOKIA", AMARELO), ("PERDEU", BRANCO)], 200, 100)
    titulo(c, [("SE TEVE A IDEIA ANTES?", BRANCO)], 315, 90)
    cel_touch(c, CX - 230, 820, 1.1, t=t, rgb=AZUL_NK)
    cel_touch(c, CX + 230, 820, 1.1, t=t)
    texto(c, "NOKIA 2004", CX - 230, 1130, 52, AMARELO)
    texto(c, "iPHONE 2007", CX + 230, 1130, 52, BRANCO)
    personagem(c, CX, CHAO_Y + 280, 0.85, expr="duvida", bracos="cabeca", t=t, olhar=(0.5, -0.6))


def cena0(c, t, B):
    ta = B.T("antes")
    _abertura(c, t)
    if t > ta - 0.15:
        e = entra(t, ta - 0.15)
        c.save(); c.translate(CX - 230, 560); c.scale(e, e)
        etiqueta(c, "ELA VEIO ANTES", 0, 0, 44, VERMELHO, ang=-0.05)
        c.restore()


def cena1(c, t, B):
    te = B.T("engenheiros"); tt = B.T("toque"); t3 = B.T("tres")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.98, 0.85, 0.35)))
    titulo(c, [("2004:", VERMELHO), ("O PROTÓTIPO", BRANCO)], 220, 100)
    e = entra(t, tt - 0.3)
    if e > 0:
        c.save(); c.translate(CX + 160, 800); c.rotate(-6 + 3 * math.sin(t * 2)); c.scale(e * 1.3, e * 1.3)
        cel_touch(c, 0, 0, 1.0, t=t, rgb=AZUL_NK)
        c.restore()
        etiqueta(c, "TELA DE TOQUE + INTERNET", CX, 1160, 42, AZUL, a=p(t, tt, 0.3))
    for i in range(2):
        personagem(c, 160 + i * 170, CHAO_Y + 280, 0.6, p(t, te - 0.3, 0.3), expr="feliz", bracos="cima" if i == 0 else "aponta",
                   t=t + i, camisa=BRANCO)
    if t > t3 - 0.2:
        e2 = entra(t, t3 - 0.2)
        c.save(); c.translate(CX, 470); c.scale(e2, e2)
        etiqueta(c, "3 ANOS ANTES DO iPHONE", 0, 0, 52, PRETO, AMARELO, ang=-0.04)
        c.restore()


def cena2(c, t, B):
    td = B.T("diretoria"); tg = B.T("engavetou"); tk = B.T("teclado")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.35, 0.3, 0.45)))
    titulo(c, [("A DIRETORIA", BRANCO), ("ENGAVETOU", VERMELHO)], 220, 96)
    # celular touch cai dentro da gaveta
    k = ease(clamp((t - tg + 0.3) / 0.6))
    gaveta(c, CX, 1050, 0)
    if k < 1:
        cel_touch(c, CX, 600 + 420 * k, 0.8 * (1 - 0.5 * k), 1 - k, t=t, rgb=AZUL_NK)
    if t > tg:
        etiqueta(c, "ENGAVETADO", CX, 1050, 54, VERMELHO, a=p(t, tg, 0.2), ang=-0.08)
    personagem(c, 190, CHAO_Y + 280, 0.85, expr="bravo", bracos="aponta", t=t, camisa=(0.2, 0.2, 0.25),
               cabelo=(0.6, 0.6, 0.6), a=p(t, td - 0.3, 0.3))
    if t > tk - 0.2:
        e = entra(t, tk - 0.2)
        c.save(); c.translate(W - 210, 1250); c.scale(e * 0.8, e * 0.8)
        cel_teclado(c, 0, -200, 0.9)
        c.restore()
        etiqueta(c, "$ VINHA DAQUI", W - 210, 1330, 34, VERDE, a=p(t, tk, 0.3))


def cena3(c, t, B):
    tm = B.T("metade"); tl = B.T("menos")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.95, 0.35, 0.3)))
    titulo(c, [("FATIA DOS SMARTPHONES", BRANCO)], 220, 76)
    # pizza 2007 -> 2013
    def pizza(x, y, r, frac, rot, a):
        c.drawCircle(x, y, r, P((0.95, 0.95, 0.95), a))
        pth = skia.Path(); pth.moveTo(x, y); pth.arcTo(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -90, 360 * frac, False); pth.close()
        c.drawPath(pth, P(AZUL_NK, a))
        c.drawCircle(x, y, r, S(9, PRETO, a))
        texto(c, rot, x, y + r + 80, 64, BRANCO, a)
    a1 = p(t, tm - 0.3, 0.3)
    pizza(CX - 230, 760, 190, 0.494, "2007", a1)
    if t > tm:
        texto(c, "~50%", CX - 230, 780, 80, AMARELO, p(t, tm, 0.3))
    if t > tl - 0.3:
        e = entra(t, tl - 0.3)
        c.save(); c.translate(CX + 230, 760); c.scale(e, e)
        pizza(0, 0, 190, 0.03, "2013", 1.0)
        c.restore()
        texto(c, "<3%", CX + 230, 790, 90, VERMELHO, p(t, tl + 0.4, 0.3))
        seta(c, CX - 30, 760, CX + 20, 760, AMARELO, p(t, tl - 0.3, 0.2))
    personagem(c, CX, CHAO_Y + 300, 0.75, expr="susto" if t > tl else "normal", bracos="cabeca", t=t)


def cena4(c, t, B):
    tp = B.T("proteger"); ta = B.T("amanha"); tpd = B.T("perdeu")
    if t < tpd - 1.6:
        c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.3, 0.78, 0.45)))
        titulo(c, [("A LIÇÃO", AMARELO)], 220, 110)
        e = entra(t, tp - 0.2)
        if e > 0:
            c.save(); c.translate(CX, 560); c.scale(e, e)
            etiqueta(c, "PROTEGER O LUCRO DE HOJE", 0, 0, 48, PRETO, BRANCO)
            c.restore()
        if t > ta - 0.2:
            e2 = entra(t, ta - 0.2)
            c.save(); c.translate(CX, 690); c.scale(e2, e2)
            etiqueta(c, "PODE CUSTAR O AMANHÃ", 0, 0, 52, VERMELHO, ang=-0.03)
            c.restore()
        personagem(c, CX, CHAO_Y + 280, 1.0, expr="esperto", bracos="aponta", t=t)
    else:
        _abertura(c, t)


CENAS = [cena0, cena1, cena2, cena3, cena4]
