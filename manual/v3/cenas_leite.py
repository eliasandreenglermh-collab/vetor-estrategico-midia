"""Cenas: 'Por que o leite fica no fundo do supermercado?' (cartoon v3)."""
import math

import skia

from cartoon import (W, H, CX, CHAO_Y, PRETO, BRANCO, PELE, AMARELO, VERMELHO, AZUL, VERDE, LARANJA, P, S,
                     personagem, carrinho, caixa_leite, biscoito, chocolate, refri, pao, gondola, loja_fundo, seta,
                     etiqueta, texto, titulo, rrect, circ, forma, entra, fundo_cor)
from explicado import p, ease, clamp

FUNDO = fundo_cor((0.99, 0.93, 0.78))
SEM_POEIRA = True
CONTORNO = True

SONS = {
    0: [("leite", "pop", -14), ("fundo", "whoosh_curto", -16), ("acaso", "impacto", -12)],
    1: [("leite", "pop", -16), ("biscoito", "pop", -13), ("chocolate", "pop", -13), ("refrigerante", "pop", -13)],
    2: [("caminho", "whoosh_curto", -14), ("forcado", "impacto", -11), ("corredor", "tique", -15), ("lista", "carimbo", -13)],
    3: [("funciona", "pop", -15), ("trinta", "impacto", -10), ("supermercado", "moedas", -14)],
    4: [("lista", "carimbo", -13), ("direto", "whoosh_curto", -14), ("sabe", "pop", -15)],
}
POPS = {}
PUNCH = {0: ["leite", "acaso"], 1: ["biscoito", "chocolate", "refrigerante"], 2: ["forcado"], 3: ["trinta"], 4: ["direto"]}
TREME = {0: ["acaso"], 2: ["forcado"], 3: ["trinta"]}
CHAVES = {"leite", "fundo", "acaso", "biscoito", "chocolate", "refrigerante", "caminho", "forcado", "lista", "trinta", "tres", "cento",
          "supermercado", "direto", "funciona"}
REVELA = {0: "acaso", 2: "forcado", 3: "trinta"}


def _titulo_pergunta(c, a=1.0, y=210):
    titulo(c, [("POR QUE O", BRANCO), ("LEITE", AMARELO)], y, 112, a)
    titulo(c, [("FICA NO FUNDO?", BRANCO)], y + 125, 112, a)


def cena0(c, t, B):
    ta = B.T("acaso")
    loja_fundo(c, glow=0.6 + 0.4 * math.sin(t * 4))
    _titulo_pergunta(c)
    pul = 0.5 + 0.5 * math.sin(t * 7)
    seta(c, CX + 60, 1010 - 20 * pul, CX + 10, 830 - 20 * pul)
    expr = "duvida" if t < ta - 0.1 else "esperto"
    personagem(c, CX - 210, CHAO_Y + 230, 1.25, expr=expr, bracos="cabeca" if t < ta - 0.1 else "aponta",
               olhar=(0.6, -0.7) if t < ta else (1, 0), t=t)
    carrinho(c, CX + 270, CHAO_Y + 230, 1.0, itens=[(biscoito, 1), (chocolate, 1), (refri, 1)])
    if t > ta - 0.1:
        e = entra(t, ta - 0.1)
        c.save(); c.translate(CX + 230, 1080); c.scale(e, e)
        etiqueta(c, "NÃO É POR ACASO", 0, 0, 52, VERMELHO, ang=-0.06)
        c.restore()


def cena1(c, t, B):
    tl = B.T("leite"); tb = B.T("biscoito"); tc = B.T("chocolate"); tr = B.T("refrigerante")
    # corredor rolando para a esquerda (o personagem anda para a direita)
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.99, 0.93, 0.78)))
    c.drawRect(skia.Rect.MakeXYWH(-300, 1150, W + 600, H), P((0.55, 0.82, 0.86)))
    for k in range(-2, 30):
        xx = (k * 90 - t * 260) % (W + 400) - 200
        c.drawLine(xx, 1150, xx - 200, H + 300, S(3, (1, 1, 1), 0.5))
    off = -t * 260
    for k in range(-1, 8):
        gondola(c, k * 380 + (off % 380), 1150, 340, 620, semente=k % 5)
    # placas dos produtos que vão aparecendo
    for (nome, tt, rgb) in (("BISCOITOS", tb, LARANJA), ("CHOCOLATES", tc, (0.45, 0.25, 0.12)), ("BEBIDAS", tr, VERMELHO)):
        if t > tt - 0.3:
            etiqueta(c, nome, CX + 220, 450, 40, rgb, a=clamp((t - tt + 0.3) / 0.2) * (1 - clamp((t - tt - 0.9) / 0.2)))
    # geladeira do leite ao fundo, sempre "longe"
    if t > tl - 0.3:
        a = clamp((t - tl + 0.3) / 0.3)
        rrect(c, W - 210, 520, 170, 220, 14, (0.7, 0.9, 1.0), a, 7)
        texto(c, "LEITE", W - 125, 500, 40, AZUL, a)
        texto(c, "lá no fundo…", W - 125, 790, 34, PRETO, a, contorno=False, peso=700)
    itens = [(biscoito, entra(t, tb)), (chocolate, entra(t, tc)), (refri, entra(t, tr))]
    fase = (t * 1.6) % 1
    personagem(c, CX - 170, CHAO_Y + 200, 1.15, expr="feliz" if t > tb else "normal", bracos="empurra",
               anda=fase, olhar=(1, 0), t=t, boca_aberta=0.0)
    carrinho(c, CX + 150, CHAO_Y + 200, 1.05, itens=itens)
    for (fn, tt) in ((biscoito, tb), (chocolate, tc), (refri, tr)):
        k = clamp((t - tt + 0.35) / 0.35)
        if 0 < k < 1:  # produto voando para o carrinho
            x = CX + 300 - 80 * k; y = 650 + 500 * k - 300 * math.sin(k * math.pi)
            fn(c, x, y, 1.0)


def mapa(c, t, k_cam, a=1.0):
    """planta da loja vista de cima com o caminho forçado"""
    x0, y0, w, h = 90, 330, W - 180, 1040
    rrect(c, x0, y0, w, h, 30, (1.0, 0.97, 0.9), a, 9)
    for i in range(4):  # corredores
        gx = x0 + 120 + i * 200
        rrect(c, gx, y0 + 220, 80, h - 440, 12, [VERMELHO, AMARELO, VERDE, LARANJA][i], a, 6)
    rrect(c, x0 + w - 300, y0 + 30, 260, 110, 16, (0.7, 0.9, 1.0), a, 7)
    texto(c, "LEITE", x0 + w - 170, y0 + 102, 52, AZUL, a)
    rrect(c, x0 + 30, y0 + h - 120, 220, 90, 16, (0.85, 0.85, 0.88), a, 7)
    texto(c, "ENTRADA", x0 + 140, y0 + h - 60, 36, PRETO, a, contorno=False)
    pts = [(x0 + 140, y0 + h - 140)]
    for i in range(5):
        cx = x0 + 60 + i * 200 + (0 if i == 0 else 0)
        yy = y0 + 170 if i % 2 == 0 else y0 + h - 170
        pts += [(x0 + 70 + i * 200, pts[-1][1]), (x0 + 70 + i * 200, yy)]
    pts += [(x0 + w - 170, y0 + 170)]
    n = len(pts) - 1; lim = k_cam * n
    pth = skia.Path(); ult = pts[0]; pth.moveTo(*pts[0])
    for i in range(1, len(pts)):
        if i > lim + 1:
            break
        X, Y = pts[i]
        if i > lim:
            fr = lim - (i - 1); PX, PY = pts[i - 1]
            X, Y = PX + (X - PX) * fr, PY + (Y - PY) * fr
        pth.lineTo(X, Y); ult = (X, Y)
    eff = skia.DashPathEffect.Make([34, 22], -t * 120)
    pt = paint_dash = S(16, VERMELHO, a); pt.setPathEffect(eff)
    c.drawPath(pth, S(26, PRETO, a))
    c.drawPath(pth, pt)
    return ult


def cena2(c, t, B):
    tf_ = B.T("forcado"); tco = B.T("corredor"); tli = B.T("lista")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.42, 0.72, 0.95)))
    k = ease(clamp((t - 0.1) / (B.dur - 0.8)))
    ult = mapa(c, t, k)
    # cabeça do personagem andando pelo caminho
    c.save(); c.translate(ult[0], ult[1]); c.scale(0.32, 0.32)
    personagem(c, 0, 470, 1.0, expr="susto" if t > tli - 0.3 else "duvida", bracos="baixo", t=t)
    c.restore()
    if t > tf_ - 0.15:
        e = entra(t, tf_ - 0.15)
        c.save(); c.translate(CX, 250); c.scale(e, e)
        etiqueta(c, "CAMINHO FORÇADO", 0, 0, 64, VERMELHO, ang=-0.04)
        c.restore()
    # "+1" a cada corredor
    for i in range(4):
        tt = tco + i * 0.45
        if t > tt:
            a = 1 - clamp((t - tt - 1.2) / 0.4)
            y = 820 - 60 * clamp((t - tt) / 0.5)
            etiqueta(c, "+1", 250 + i * 200, y, 46, AMARELO, PRETO, a)


def cena3(c, t, B):
    tt = B.T("trinta"); ts = B.T("supermercado")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((1.0, 0.82, 0.25)))
    # raios
    c.save(); c.translate(CX, 760); c.rotate(t * 8)
    for i in range(16):
        c.rotate(360 / 16)
        pth = skia.Path(); pth.moveTo(0, 0); pth.lineTo(-70, -1400); pth.lineTo(70, -1400); pth.close()
        c.drawPath(pth, P((1, 1, 1), 0.22))
    c.restore()
    if t > tt - 0.15:
        e = entra(t, tt - 0.15)
        c.save(); c.translate(CX, 560); c.scale(e, e)
        texto(c, "33%", 0, 90, 280, BRANCO)
        c.restore()
        a = clamp((t - tt) / 0.3)
        titulo(c, [("DAS COMPRAS", BRANCO), ("SEM PLANEJAMENTO", AMARELO)], 780, 56, a)
    if t > ts - 0.3:
        titulo(c, [("ACONTECEM NO", BRANCO), ("SUPERMERCADO", VERMELHO)], 860, 56, clamp((t - ts + 0.3) / 0.3))
    # nota fiscal desenrolando
    kn = ease(clamp((t - tt) / 1.4))
    if kn > 0:
        hh = 80 + 420 * kn
        rrect(c, CX + 160, 940, 200, hh, 6, BRANCO, 1.0, 6)
        for i in range(int(hh / 40)):
            c.drawLine(CX + 185, 975 + i * 40, CX + 335, 975 + i * 40, S(5, (0.6, 0.6, 0.6)))
    personagem(c, CX - 180, CHAO_Y + 250, 1.2, expr="susto" if t > tt else "normal", bracos="maos", t=t, olhar=(0.6, -0.3))
    texto(c, "fonte: SPC Brasil / CNDL", CX, 925, 30, PRETO, 0.8 * clamp((t - tt) / 0.5), contorno=False, peso=700)


def cena4(c, t, B):
    tl = B.T("lista"); td = B.T("direto"); ts = B.T("sabe")
    loja_fundo(c, glow=0.6 + 0.4 * math.sin(t * 4))
    if t < ts - 0.4:
        # lista na mão + seta reta até o leite
        k = ease(clamp((t - td + 0.2) / 0.8))
        personagem(c, CX - 120 + 80 * k, CHAO_Y + 230 - 150 * k, 1.25 - 0.3 * k, expr="esperto", bracos="segura",
                   t=t, anda=(t * 1.5) % 1 if t > td else 0, olhar=(0, -1))
        if t > tl - 0.2:
            e = entra(t, tl - 0.2)
            c.save(); c.translate(CX - 120 + 80 * k, CHAO_Y + 230 - 150 * k - 300 * (1.25 - 0.3 * k)); c.scale(e * (1 - 0.3 * k), e * (1 - 0.3 * k))
            rrect(c, -90, -120, 180, 220, 10, BRANCO, 1.0, 7)
            for i, nome in enumerate(("leite", "pão", "ovos")):
                texto(c, "✓ " + nome, -65, -60 + i * 60, 34, VERDE if i == 0 else PRETO, contorno=False, peso=800, alinha="e")
            c.restore()
        if t > td - 0.2:
            seta(c, CX + 150, 1150, CX + 40, 860, VERDE, clamp((t - td + 0.2) / 0.2))
            etiqueta(c, "VÁ DIRETO", CX + 260, 1040, 48, VERDE, a=clamp((t - td) / 0.25))
    else:
        # volta para o quadro de abertura (loop)
        _titulo_pergunta(c)
        pul = 0.5 + 0.5 * math.sin(t * 7)
        seta(c, CX + 60, 1010 - 20 * pul, CX + 10, 830 - 20 * pul)
        personagem(c, CX - 210, CHAO_Y + 230, 1.25, expr="duvida", bracos="cabeca", olhar=(0.6, -0.7), t=t)
        carrinho(c, CX + 270, CHAO_Y + 230, 1.0, itens=[(biscoito, 1), (chocolate, 1), (refri, 1)])
    if t < ts - 0.4:
        titulo(c, [("A SAÍDA:", BRANCO), ("LISTA", AMARELO)], 230, 104)


CENAS = [cena0, cena1, cena2, cena3, cena4]
Y_LEG = 1625
