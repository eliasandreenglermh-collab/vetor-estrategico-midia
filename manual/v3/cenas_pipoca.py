"""Cenas: 'Por que a pipoca do cinema é tão cara?' (cartoon v3)."""
import math

import skia

from cartoon import (W, H, CX, CHAO_Y, PRETO, BRANCO, AMARELO, VERMELHO, AZUL, VERDE, LARANJA, P, S,
                     personagem, seta, etiqueta, texto, titulo, rrect, circ, forma, entra, fundo_cor)
from explicado import p, ease, clamp

FUNDO = fundo_cor((0.45, 0.08, 0.12))
SEM_POEIRA = True
CONTORNO = True
Y_LEG = 1625

SONS = {
    0: [("pipoca", "pop", -14), ("ingresso", "whoosh_curto", -16), ("motivo", "impacto", -12)],
    1: [("ingresso", "pop", -15), ("cinema", "whoosh_rev", -15), ("distribui", "moedas", -13)],
    2: [("pipoca", "pop", -15), ("milho", "pop", -15), ("quilo", "carimbo", -13), ("balde", "moedas", -13)],
    3: [("margem", "riser", -18), ("milhares", "impacto", -10), ("doze", "carimbo", -13), ("lucro", "moedas", -12)],
    4: [("balde", "pop", -15), ("pipoca", "whoosh_curto", -15), ("cinema", "impacto", -12)],
}
POPS = {}
PUNCH = {0: ["pipoca", "motivo"], 1: ["distribui"], 2: ["quilo", "balde"], 3: ["milhares", "lucro"], 4: ["cinema"]}
TREME = {0: ["motivo"], 3: ["milhares"]}
CHAVES = {"pipoca", "ingresso", "motivo", "cinema", "distribui", "filme", "milho", "quilo", "balde", "margem",
          "milhares", "doze", "lucro"}
REVELA = {0: "motivo", 3: "milhares"}

CREME = (1.0, 0.95, 0.82)
VINHO = (0.55, 0.1, 0.15)


def balde(c, x, y, s=1.0, a=1.0, t=0.0, cheio=1.0):
    """balde listrado de pipoca; x,y = base"""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(int(14 * cheio)):  # pipocas
        px = -95 + (k * 53) % 190; py = -255 - (k * 37) % 70 + 4 * math.sin(t * 5 + k)
        for d in ((-12, 0), (12, -4), (0, -14)):
            circ(c, px + d[0], py + d[1], 19, CREME, a, 5)
    b = skia.Path(); b.moveTo(-120, -250); b.lineTo(120, -250); b.lineTo(90, 0); b.lineTo(-90, 0); b.close()
    c.save(); c.clipPath(b, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeXYWH(-130, -260, 260, 270), P(BRANCO, a))
    for k in range(-3, 4):
        st = skia.Path(); st.moveTo(k * 70 - 18, -260); st.lineTo(k * 70 + 18, -260); st.lineTo(k * 55 + 14, 10); st.lineTo(k * 55 - 14, 10); st.close()
        c.drawPath(st, P(VERMELHO, a))
    c.restore()
    c.drawPath(b, S(8, PRETO, a))
    rrect(c, -55, -160, 110, 56, 10, AMARELO, a, 6)
    texto(c, "POP", 0, -118, 34, PRETO, a, contorno=False)
    c.restore()


def ingresso(c, x, y, s=1.0, a=1.0, ang=0.0, preco=None):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    pth = skia.Path(); pth.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-150, -75, 300, 150), 14, 14))
    pth.addCircle(-150, 0, 22); pth.addCircle(150, 0, 22)
    pth.setFillType(skia.PathFillType.kEvenOdd)
    forma(c, pth, AMARELO, a, 7)
    c.drawLine(70, -60, 70, 60, paint_dash(a))
    texto(c, "INGRESSO", -40, 12, 40, PRETO, a, contorno=False)
    if preco:
        texto(c, preco, -40, 58, 34, VERMELHO, a, contorno=False)
    c.restore()


def paint_dash(a):
    pt = S(5, PRETO, a); pt.setPathEffect(skia.DashPathEffect.Make([12, 10], 0)); return pt


def moeda(c, x, y, s=1.0, a=1.0):
    circ(c, x, y, 26 * s, AMARELO, a, 5)
    texto(c, "$", x, y + 11 * s, 30 * s, (0.6, 0.45, 0.0), a, contorno=False)


def predio(c, x, y, w, h, rot, rgb, a=1.0):
    rrect(c, x - w / 2, y - h, w, h, 10, rgb, a, 7)
    for i in range(3):
        for j in range(int(h / 90) - 1):
            rrect(c, x - w / 2 + 24 + i * (w - 48) / 3, y - h + 30 + j * 80, (w - 48) / 3 - 16, 46, 6, (0.75, 0.9, 1.0), a, 4)
    etiqueta(c, rot, x, y - h - 40, 34, PRETO, BRANCO, a)


def lobby(c, t):
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P(VINHO))
    for k in range(-2, 12):  # cortina
        x = k * 110 + 20 * math.sin(t + k)
        c.drawLine(x, -100, x + 10, 900, S(10, (0.35, 0.05, 0.08)))
    c.drawRect(skia.Rect.MakeXYWH(-300, 1000, W + 600, H), P((0.25, 0.12, 0.35)))
    for k in range(30):  # carpete
        c.drawCircle((k * 137) % (W + 200) - 100, 1080 + (k * 71) % 700, 10, P((0.95, 0.75, 0.2), 0.5))
    # balcão
    rrect(c, -60, 820, W + 120, 200, 0, (0.95, 0.6, 0.15), 1, 8)
    texto(c, "BOMBONIÈRE", CX, 945, 70, BRANCO)
    # luzinhas
    for k in range(12):
        on = (int(t * 6) + k) % 2
        circ(c, 40 + k * 90, 800, 12, AMARELO if on else (0.6, 0.45, 0.1), 1, 4)


def _titulo(c):
    titulo(c, [("POR QUE A", BRANCO), ("PIPOCA", AMARELO)], 210, 112)
    titulo(c, [("É TÃO CARA?", BRANCO)], 335, 112)


def _abertura(c, t, expr="susto"):
    lobby(c, t)
    _titulo(c)
    personagem(c, CX - 200, CHAO_Y + 230, 1.25, expr=expr, bracos="segura", t=t, olhar=(0.7, -0.2))
    balde(c, CX - 180, CHAO_Y - 70, 0.75, t=t)
    ingresso(c, CX + 250, 620, 0.85, ang=-0.12, preco="R$ 12")
    etiqueta(c, "PIPOCA > INGRESSO", CX + 230, 1120, 46, AMARELO, PRETO, ang=0.05)


def cena0(c, t, B):
    tm = B.T("motivo")
    _abertura(c, t, "susto" if t < tm - 0.1 else "duvida")
    if t > tm - 0.1:
        e = entra(t, tm - 0.1)
        c.save(); c.translate(CX + 230, 760); c.scale(e, e)
        etiqueta(c, "TEM UM MOTIVO", 0, 0, 52, VERMELHO, ang=-0.06)
        c.restore()


def cena1(c, t, B):
    ti = B.T("ingresso"); tc = B.T("cinema"); td = B.T("distribui")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.35, 0.62, 0.95)))
    c.drawRect(skia.Rect.MakeXYWH(-300, 1250, W + 600, H), P((0.3, 0.75, 0.4)))
    titulo(c, [("O", BRANCO), ("INGRESSO", AMARELO), ("NÃO É SÓ", BRANCO)], 210, 100)
    titulo(c, [("DO CINEMA", BRANCO)], 325, 100)
    e = entra(t, ti - 0.2)
    if e > 0:
        c.save(); c.translate(CX, 560); c.scale(e, e); ingresso(c, 0, 0, 1.2); c.restore()
    predio(c, 230, 1250, 300, 520, "CINEMA", (0.95, 0.45, 0.35), p(t, tc - 0.3, 0.3))
    predio(c, W - 240, 1250, 340, 640, "DISTRIBUIDORA", (0.55, 0.45, 0.85), p(t, td - 0.4, 0.3))
    # moedas saindo do ingresso: a maioria para a distribuidora
    if t > td - 0.2:
        for k in range(10):
            kk = clamp((t - td + 0.2 - k * 0.12) / 0.7)
            if kk <= 0:
                continue
            alvo = (230, 850) if k % 4 == 0 else (W - 240, 800)
            x = CX + (alvo[0] - CX) * kk; y = 600 + (alvo[1] - 600) * kk - 220 * math.sin(kk * math.pi)
            moeda(c, x, y, 1.0, 1 - 0.6 * clamp((kk - 0.9) / 0.1))
    personagem(c, CX, CHAO_Y + 250, 0.9, expr="duvida" if t < td else "bravo", bracos="maos", t=t, olhar=(0.8 if t > td else 0, -0.4))


def cena2(c, t, B):
    tp = B.T("pipoca"); tm = B.T("milho"); tq = B.T("quilo"); tb = B.T("balde")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((1.0, 0.8, 0.25)))
    titulo(c, [("A", BRANCO), ("PIPOCA", VERMELHO), ("É DO CINEMA", BRANCO)], 220, 100)
    eb = entra(t, tp - 0.2)
    if eb > 0 and t < tm - 0.2:
        c.save(); c.translate(CX, 1050); c.scale(eb * 1.3, eb * 1.3); balde(c, 0, 0, 1.0, t=t); c.restore()
        for k in range(8):
            kk = clamp((t - tp - k * 0.1) / 0.6)
            if kk > 0:
                moeda(c, CX + 260 * math.cos(k) * (1 - kk) - 0 * kk, 700 + 300 * kk, 1.1, 1 - kk)
        etiqueta(c, "QUASE TUDO FICA COM O CINEMA", CX, 1250, 40, VERDE, a=p(t, tp + 0.3, 0.3))
    if t > tm - 0.3:
        a = p(t, tm - 0.3, 0.3)
        # saco de milho barato -> vários baldes
        sx = 230
        rrect(c, sx - 110, 600, 220, 300, 40, (0.95, 0.85, 0.5), a, 8)
        texto(c, "MILHO", sx, 720, 50, PRETO, a, contorno=False)
        texto(c, "1 kg", sx, 800, 60, VERMELHO, a, contorno=False)
        if t > tq - 0.1:
            etiqueta(c, "COMPRA POR QUILO", sx, 990, 36, PRETO, BRANCO, p(t, tq - 0.1, 0.3))
        if t > tb - 0.4:
            seta(c, sx + 140, 760, sx + 330, 760, VERMELHO, p(t, tb - 0.4, 0.2))
            for k in range(6):
                e = entra(t, tb - 0.3 + k * 0.1)
                if e > 0:
                    c.save(); c.translate(W - 300 + (k % 3) * 120 - 60, 760 + (k // 3) * 280); c.scale(e * 0.45, e * 0.45)
                    balde(c, 0, 0, 1.0, t=t); c.restore()
            etiqueta(c, "VENDE POR BALDE", W - 300, 1350, 40, VERMELHO, a=p(t, tb, 0.3))


def cena3(c, t, B):
    tm = B.T("milhares"); td = B.T("doze"); tl = B.T("lucro")
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.2, 0.75, 0.4)))
    c.save(); c.translate(CX, 700); c.rotate(t * 8)
    for i in range(16):
        c.rotate(360 / 16)
        pth = skia.Path(); pth.moveTo(0, 0); pth.lineTo(-70, -1400); pth.lineTo(70, -1400); pth.close()
        c.drawPath(pth, P((1, 1, 1), 0.18))
    c.restore()
    titulo(c, [("MARGEM DA PIPOCA:", BRANCO)], 230, 90)
    if t > tm - 0.15:
        e = entra(t, tm - 0.15)
        c.save(); c.translate(CX, 470); c.scale(e, e)
        texto(c, "MILHARES", 0, 0, 150, AMARELO)
        texto(c, "POR CENTO", 0, 140, 110, BRANCO)
        c.restore()
    if t > td - 0.3:
        a = p(t, td - 0.3, 0.3)
        ingresso(c, 270, 920, 0.9, a, ang=-0.1, preco="R$ 12")
        etiqueta(c, "SEMANA DO CINEMA", 270, 1060, 32, PRETO, BRANCO, a)
    if t > tl - 0.3:
        e = entra(t, tl - 0.3)
        c.save(); c.translate(W - 280, 1150); c.scale(e, e); balde(c, 0, 0, 0.9, t=t); c.restore()
        etiqueta(c, "O LUCRO ESTÁ AQUI", W - 280, 1250, 38, VERMELHO, a=p(t, tl, 0.3))
    personagem(c, CX - 30, CHAO_Y + 260, 0.85, expr="susto" if t > tm else "normal", bracos="cima" if t > tm else "baixo", t=t)


def cena4(c, t, B):
    tc = B.T("cinema")
    if t < tc - 0.6:
        lobby(c, t)
        titulo(c, [("VOCÊ NÃO PAGA", BRANCO), ("A PIPOCA", AMARELO)], 230, 96)
        personagem(c, CX - 150, CHAO_Y + 230, 1.25, expr="esperto", bracos="segura", t=t)
        balde(c, CX - 130, CHAO_Y - 70, 0.75, t=t)
        if t > B.T("pipoca") + 0.3:
            etiqueta(c, "VOCÊ PAGA O CINEMA", CX + 200, 650, 50, VERMELHO, ang=-0.05, a=p(t, B.T("pipoca") + 0.3, 0.3))
    else:
        _abertura(c, t)


CENAS = [cena0, cena1, cena2, cena3, cena4]
