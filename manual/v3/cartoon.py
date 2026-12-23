"""Motor cartoon v3: personagem colorido com rosto + cenários coloridos (desenho vetorial em skia)."""
import math

import skia

from silhueta import W, H, CX, paint, tf, larg, caber
from explicado import p, ease, clamp

PRETO = (0.07, 0.06, 0.08)
BRANCO = (1, 1, 1)
PELE = (1.0, 0.84, 0.69)
AMARELO = (1.0, 0.82, 0.15)
VERMELHO = (0.93, 0.22, 0.24)
AZUL = (0.22, 0.52, 0.95)
VERDE = (0.25, 0.78, 0.42)
LARANJA = (1.0, 0.55, 0.15)
ROXO = (0.55, 0.35, 0.9)
CHAO_Y = 1300
LW = 8  # espessura do contorno


def P(rgb, a=1.0):
    return paint(a, rgb)


def S(w=LW, rgb=PRETO, a=1.0):
    return paint(a, rgb, stroke_w=w)


def forma(c, path, rgb, a=1.0, w=LW):
    c.drawPath(path, P(rgb, a))
    c.drawPath(path, S(w, PRETO, a))


def rrect(c, x, y, w, h, r, rgb, a=1.0, lw=LW):
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    c.drawRRect(rr, P(rgb, a))
    if lw:
        c.drawRRect(rr, S(lw, PRETO, a))


def circ(c, x, y, r, rgb, a=1.0, lw=LW):
    c.drawCircle(x, y, r, P(rgb, a))
    if lw:
        c.drawCircle(x, y, r, S(lw, PRETO, a))


def texto(c, s, x, y, tam, rgb=BRANCO, a=1.0, contorno=True, peso=900, alinha="c", esp=0.02):
    if a <= 0:
        return 0
    f = skia.Font(tf(peso), tam)
    w = sum(f.measureText(ch) for ch in s) + esp * tam * (len(s) - 1)
    x0 = x - w / 2 if alinha == "c" else x
    if contorno:
        xx = x0
        for ch in s:
            c.drawString(ch, xx, y, f, paint(a, PRETO, stroke_w=tam * 0.2))
            xx += f.measureText(ch) + esp * tam
    xx = x0
    for ch in s:
        c.drawString(ch, xx, y, f, paint(a, rgb))
        xx += f.measureText(ch) + esp * tam
    return w


def titulo(c, partes, y, tam=96, a=1.0, maxw=W - 90):
    """partes: [(texto, cor)] numa linha; encolhe para caber"""
    s = " ".join(t for t, _ in partes)
    while larg(s, tam, 900, 0.02) > maxw and tam > 40:
        tam -= 4
    w = larg(s, tam, 900, 0.02)
    x = W / 2 - w / 2
    for t, cor in partes:
        texto(c, t, x, y, tam, cor, a, alinha="e")
        x += larg(t + " ", tam, 900, 0.02)


def pop(t, t0, dur=0.35):
    """escala com overshoot (0 -> 1.15 -> 1)"""
    k = clamp((t - t0) / dur)
    if k <= 0:
        return 0.0
    return 1 + 0.18 * math.sin(k * math.pi) * (1 - k) if k < 1 else 1.0 if k >= 1 else k


def entra(t, t0, dur=0.35):
    k = clamp((t - t0) / dur)
    if k <= 0:
        return 0.0
    return k * (1 + 0.25 * math.sin(k * math.pi))


# ------------------------------------------------------------------ personagem
def personagem(c, x, y, s=1.0, a=1.0, expr="normal", olhar=(0, 0), t=0.0, anda=0.0, bracos="baixo",
               camisa=AZUL, cabelo=(0.35, 0.2, 0.1), boca_aberta=0.0, vira=1):
    """x, y = pés no chão. expr: normal, feliz, bravo, susto, duvida, esperto. anda: fase do passo (0 = parado)."""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s * vira, s)
    resp = 4 * math.sin(t * 3)
    # pernas
    ang = 22 * math.sin(anda * 2 * math.pi) if anda else 0
    for sg in (-1, 1):
        c.save(); c.translate(sg * 22, -170); c.rotate(sg * ang)
        c.drawLine(0, 0, 0, 160, S(11))
        c.drawOval(skia.Rect.MakeXYWH(-14 + 10, 150, 46, 24), P(PRETO, a))
        c.restore()
    # tronco (camisa)
    tr = skia.Path()
    tr.moveTo(-58, -330 + resp); tr.quadTo(0, -350 + resp, 58, -330 + resp)
    tr.lineTo(50, -165); tr.quadTo(0, -152, -50, -165); tr.close()
    forma(c, tr, camisa, a)
    c.drawLine(0, -325 + resp, 0, -200, S(4, (0, 0, 0), 0.25 * a))
    # braços
    poses = {"baixo": ((-60, -310, -80, -200), (60, -310, 80, -200)),
             "cima": ((-60, -310, -110, -430), (60, -310, 110, -430)),
             "cabeca": ((-60, -310, -95, -440), (60, -310, 80, -200)),
             "empurra": ((-60, -310, 70, -240), (60, -310, 110, -240)),
             "aponta": ((-60, -310, -80, -200), (60, -310, 175, -360)),
             "segura": ((-60, -310, -20, -250), (60, -310, 40, -250)),
             "maos": ((-60, -310, -125, -280), (60, -310, 125, -280))}
    for (x0, y0, x1, y1) in poses.get(bracos, poses["baixo"]):
        mx, my = (x0 + x1) / 2 + (x1 - x0) * 0.1, (y0 + y1) / 2 + 18
        pth = skia.Path(); pth.moveTo(x0, y0 + resp); pth.quadTo(mx, my + resp, x1, y1 + resp)
        c.drawPath(pth, S(11))
        circ(c, x1, y1 + resp, 16, PELE, a, 6)
    # cabeça
    hy = -450 + resp
    circ(c, -118, hy + 10, 26, PELE, a, 7); circ(c, 118, hy + 10, 26, PELE, a, 7)  # orelhas
    circ(c, 0, hy, 120, PELE, a, LW)
    # cabelo (topete)
    cab = skia.Path()
    cab.moveTo(-112, hy - 30); cab.quadTo(-100, hy - 125, 0, hy - 122); cab.quadTo(90, hy - 125, 112, hy - 40)
    cab.quadTo(60, hy - 85, 10, hy - 78); cab.quadTo(-10, hy - 105, -40, hy - 80); cab.quadTo(-80, hy - 70, -112, hy - 30)
    cab.close()
    forma(c, cab, cabelo, a, 7)
    # olhos
    ox, oy = olhar
    tam_o = {"susto": 34, "esperto": 24}.get(expr, 30)
    for sg in (-1, 1):
        ex, ey = sg * 45, hy - 5
        if expr == "esperto":
            c.drawOval(skia.Rect.MakeXYWH(ex - 30, ey - 14, 60, 30), P(BRANCO, a))
            c.drawOval(skia.Rect.MakeXYWH(ex - 30, ey - 14, 60, 30), S(6, PRETO, a))
            c.drawCircle(ex + ox * 8, ey + 2, 10, P(PRETO, a))
        else:
            c.drawOval(skia.Rect.MakeXYWH(ex - tam_o * 0.85, ey - tam_o, tam_o * 1.7, tam_o * 2), P(BRANCO, a))
            c.drawOval(skia.Rect.MakeXYWH(ex - tam_o * 0.85, ey - tam_o, tam_o * 1.7, tam_o * 2), S(6, PRETO, a))
            pr = 9 if expr == "susto" else 13
            c.drawCircle(ex + ox * 10, ey + oy * 10 + 4, pr, P(PRETO, a))
            c.drawCircle(ex + ox * 10 + 4, ey + oy * 10, 4, P(BRANCO, a))
    # sobrancelhas
    sob = {"normal": (-4, 4), "feliz": (-8, 8), "bravo": (18, -18), "susto": (-14, 14),
           "duvida": (-14, 8), "esperto": (10, -4)}[expr]
    for sg, d in ((-1, sob[0]), (1, sob[1])):
        bx = sg * 45
        y_ext = hy - 52 - (d if sg < 0 else -d) * 0.0
        c.drawLine(bx - 26, hy - 50 + (d if sg == -1 else -d) * (-1 if sg == -1 else 1) * 0.6 - (12 if expr == "susto" else 0),
                   bx + 26, hy - 50 - (d if sg == -1 else -d) * (-1 if sg == -1 else 1) * 0.6 - (12 if expr == "susto" else 0), S(9))
    # boca
    my = hy + 58
    ab = max(boca_aberta, {"susto": 1.0}.get(expr, 0.0))
    if ab > 0.15:
        c.drawOval(skia.Rect.MakeXYWH(-22, my - 18 * ab, 44, 40 * ab), P(PRETO, a))
        c.drawOval(skia.Rect.MakeXYWH(-12, my + 8 * ab, 24, 10 * ab), P(VERMELHO, a))
    elif expr in ("feliz", "esperto"):
        b = skia.Path(); b.moveTo(-40, my - 6); b.quadTo(0, my + 34, 40, my - 6); b.close()
        forma(c, b, BRANCO, a, 6)
    elif expr == "bravo":
        b = skia.Path(); b.moveTo(-30, my + 8); b.quadTo(0, my - 14, 30, my + 8)
        c.drawPath(b, S(8))
    elif expr == "duvida":
        b = skia.Path(); b.moveTo(-28, my + 4); b.quadTo(5, my - 4, 30, my - 8)
        c.drawPath(b, S(8))
    else:
        b = skia.Path(); b.moveTo(-26, my); b.quadTo(0, my + 12, 26, my)
        c.drawPath(b, S(8))
    c.restore()


# ------------------------------------------------------------------ objetos
def carrinho(c, x, y, s=1.0, a=1.0, itens=()):
    """x,y = rodas no chão; alça à esquerda"""
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    for i, (desenho, k) in enumerate(itens):
        if k > 0:
            c.save(); c.translate(-30 + i * 70, -190 - 10 * (i % 2)); c.scale(k * 0.75, k * 0.75)
            desenho(c, 0, 0, 1.0, a)
            c.restore()
    cesta = skia.Path()
    cesta.moveTo(-150, -230); cesta.lineTo(170, -230); cesta.lineTo(140, -80); cesta.lineTo(-120, -80); cesta.close()
    c.drawPath(cesta, P((0.85, 0.88, 0.92), a * 0.55))
    c.drawPath(cesta, S(8))
    for k in range(1, 6):
        xx = -150 + k * 53
        c.drawLine(xx, -230, xx - 4 * (k - 3), -80, S(4))
    c.drawLine(-135, -155, 155, -155, S(4))
    c.drawLine(-150, -230, -200, -290, S(9)); c.drawLine(-215, -290, -185, -290, S(12, VERMELHO, a))
    c.drawLine(-120, -80, -110, -30, S(8)); c.drawLine(140, -80, 130, -30, S(8))
    c.drawLine(-125, -30, 145, -30, S(8))
    for wx in (-100, 120):
        circ(c, wx, -14, 15, (0.25, 0.25, 0.28), a, 6)
    c.restore()


def caixa_leite(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    fr = skia.Path(); fr.moveTo(-45, 0); fr.lineTo(-45, -120); fr.lineTo(-25, -150); fr.lineTo(25, -150); fr.lineTo(45, -120); fr.lineTo(45, 0); fr.close()
    forma(c, fr, BRANCO, a, 6)
    rrect(c, -45, -95, 90, 50, 0, AZUL, a, 5)
    texto(c, "LEITE", 0, -62, 24, BRANCO, a, contorno=False)
    c.restore()


def biscoito(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -70, 140, 70, 18, LARANJA, a, 6)
    for k in range(3):
        circ(c, -40 + k * 40, -35, 15, (0.55, 0.32, 0.12), a, 4)
    c.restore()


def chocolate(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -40, -130, 80, 130, 8, (0.45, 0.25, 0.12), a, 6)
    rrect(c, -40, -80, 80, 80, 0, VERMELHO, a, 6)
    texto(c, "CHOCO", 0, -32, 18, BRANCO, a, contorno=False)
    c.restore()


def refri(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    g = skia.Path(); g.moveTo(-32, 0); g.lineTo(-32, -120); g.quadTo(-32, -150, -14, -165); g.lineTo(-14, -190)
    g.lineTo(14, -190); g.lineTo(14, -165); g.quadTo(32, -150, 32, -120); g.lineTo(32, 0); g.close()
    forma(c, g, (0.15, 0.1, 0.1), a, 6)
    rrect(c, -33, -100, 66, 40, 0, VERMELHO, a, 5)
    rrect(c, -16, -205, 32, 18, 4, VERMELHO, a, 5)
    c.restore()


def pao(c, x, y, s=1.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    pth = skia.Path(); pth.addOval(skia.Rect.MakeXYWH(-80, -60, 160, 60))
    forma(c, pth, (0.9, 0.62, 0.3), a, 6)
    for k in (-35, 0, 35):
        c.drawLine(k - 12, -45, k + 12, -20, S(5))
    c.restore()


PRODUTOS = [biscoito, chocolate, refri, pao, caixa_leite]
CORES_CX = [VERMELHO, AMARELO, AZUL, VERDE, LARANJA, ROXO, (0.95, 0.45, 0.65), (0.2, 0.75, 0.8)]


def gondola(c, x, y, w, h, a=1.0, semente=0, prat=4):
    """estante colorida; x,y = canto inferior esquerdo"""
    rrect(c, x, y - h, w, h, 10, (0.94, 0.94, 0.96), a, 7)
    ph = h / prat
    for i in range(prat):
        yy = y - h + (i + 1) * ph
        c.drawLine(x + 6, yy, x + w - 6, yy, S(7))
        xx = x + 14; k = 0
        while xx < x + w - 50:
            cor = CORES_CX[(semente * 7 + i * 3 + k) % len(CORES_CX)]
            bw = 38 + ((semente + i * 5 + k * 3) % 3) * 14
            bh = ph * (0.55 + 0.12 * ((k + i + semente) % 3))
            if xx + bw > x + w - 12:
                break
            rrect(c, xx, yy - bh - 3, bw, bh, 5, cor, a, 4)
            xx += bw + 8; k += 1


def loja_fundo(c, a=1.0, t=0.0, geladeira=True, glow=0.0):
    """corredor do supermercado em perspectiva com a geladeira do leite no fundo"""
    c.drawRect(skia.Rect.MakeXYWH(-300, -300, W + 600, H + 600), P((0.99, 0.93, 0.78)))
    # chão (piso xadrez em perspectiva)
    hz = 760
    c.drawRect(skia.Rect.MakeXYWH(-300, hz, W + 600, H), P((0.55, 0.82, 0.86)))
    for k in range(-8, 9):
        c.drawLine(CX + k * 30, hz, CX + k * 260, H + 300, S(3, (1, 1, 1), 0.5))
    yy = hz
    for k in range(12):
        yy += 12 + k * k * 4.5
        c.drawLine(-300, yy, W + 300, yy, S(3, (1, 1, 1), 0.5))
    # paredes laterais = gôndolas em perspectiva
    for sg in (-1, 1):
        for j in range(3):
            esc = 1 - j * 0.28
            gw, gh = 300 * esc, 640 * esc
            gx = CX + sg * (300 + (2 - j) * 0 + 60) * (esc) * 1.4 - (gw if sg < 0 else 0) + sg * (1 - esc) * -120
            gondola(c, gx if sg > 0 else gx, hz + 380 * esc - 80, gw, gh, a, semente=j + (3 if sg > 0 else 0))
    if geladeira:
        gx, gy, gw, gh = CX - 150, 420, 300, 340
        if glow > 0:
            pt = skia.Paint(Color4f=skia.Color4f(0.5, 0.85, 1.0, 0.55 * glow), MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 40))
            c.drawRoundRect(skia.Rect.MakeXYWH(gx - 30, gy - 30, gw + 60, gh + 60), 30, 30, pt)
        rrect(c, gx, gy, gw, gh, 16, (0.7, 0.9, 1.0), a, 7)
        c.drawLine(CX, gy + 8, CX, gy + gh - 8, S(6))
        for r in range(3):
            for k in range(4):
                caixa_leite(c, gx + 42 + k * 72, gy + 110 + r * 105, 0.55, a)
        rrect(c, gx + 40, gy - 70, gw - 80, 56, 12, AZUL, a, 6)
        texto(c, "LEITE", CX, gy - 28, 40, BRANCO, a, contorno=False)


def seta(c, x0, y0, x1, y1, rgb=VERMELHO, a=1.0, w=18):
    if a <= 0:
        return
    c.drawLine(x0, y0, x1, y1, paint(a, PRETO, stroke_w=w + 12))
    c.drawLine(x0, y0, x1, y1, paint(a, rgb, stroke_w=w))
    ang = math.atan2(y1 - y0, x1 - x0)
    pth = skia.Path()
    pth.moveTo(x1 + 40 * math.cos(ang), y1 + 40 * math.sin(ang))
    pth.lineTo(x1 + 40 * math.cos(ang + 2.4), y1 + 40 * math.sin(ang + 2.4))
    pth.lineTo(x1 + 40 * math.cos(ang - 2.4), y1 + 40 * math.sin(ang - 2.4)); pth.close()
    forma(c, pth, rgb, a, 7)


def etiqueta(c, s, x, y, tam=44, rgb=VERMELHO, cor_txt=BRANCO, a=1.0, ang=0):
    if a <= 0:
        return
    w = larg(s, tam, 900, 0.02) + tam * 1.0; h = tam * 1.6
    c.save(); c.translate(x, y); c.rotate(ang)
    rrect(c, -w / 2, -h / 2, w, h, 14, rgb, a, 7)
    texto(c, s, 0, tam * 0.36, tam, cor_txt, a, contorno=False)
    c.restore()


def fundo_cor(rgb):
    def f(c, t):
        c.clear(skia.Color4f(*rgb, 1))
    return f
