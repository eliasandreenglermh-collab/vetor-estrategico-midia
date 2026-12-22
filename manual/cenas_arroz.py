"""Cenas: 'O Bitcoin perdeu… para o ARROZ' (silhueta v2)."""
import math

import skia

from silhueta import (AM, VM, BR, CHAO, CX, W, H, boneco, balao, pilula, txt, cabeca, saida, contador, paint,
                      brilho, calendario)
from explicado import p, ease, clamp, xis, check, telefone
from cenas_maquininha import entra, anel, mini

VD = (0.35, 0.95, 0.55)   # verde (só para "subiu")
CZ = (0.55, 0.55, 0.58)

SONS = {
    0: [("bitcoin", "whoosh_curto", -16), ("arroz", "impacto", -11), ("mesmo", "pop", -17), ("almoco", "pop", -16)],
    1: [("mil", "moedas", -16), ("dois", "riser", -20), ("bitcoin", "whoosh_rev", -15), ("quinhentos", "impacto", -12)],
    2: [("ouro", "pop", -16), ("oitocentos", "whoosh_rev", -16), ("acoes", "pop", -17), ("passou", "impacto", -13)],
    3: [("india", "pop", -16), ("fraca", "trovao", -17), ("quarenta", "carimbo", -14), ("encolheu", "whoosh_rev", -15), ("unidos", "pop", -17)],
    4: [("resultado", "riser", -18), ("maior", "impacto", -11), ("dezoito", "relogio", -15)],
    5: [("calma", "pop", -17), ("pacote", "carimbo", -14), ("despencou", "whoosh_rev", -13), ("duas", "impacto", -13)],
    6: [("licao", "pop", -16), ("ninguem", "tique", -15), ("promete", "pop", -17), ("vendendo", "carimbo", -13)],
    7: [("comenta", "pop", -16), ("arroz", "pop", -17), ("bitcoin", "pop", -17), ("manda", "whoosh_curto", -17)],
}
POPS = {}
PUNCH = {0: ["arroz", "almoco"], 1: ["quinhentos"], 2: ["passou"], 3: ["fraca", "quarenta"], 4: ["maior", "dezoito"],
         5: ["despencou"], 6: ["ninguem", "vendendo"], 7: ["comenta"]}
TREME = {0: ["arroz"], 1: ["quinhentos"], 4: ["maior"], 5: ["despencou"]}
CHAVES = {"bitcoin", "arroz", "almoco", "dolares", "ouro", "india", "safra", "dois", "mil", "quinhentos", "oitocentos",
          "quarenta", "dezoito", "anos", "despencou", "ninguem", "vendendo", "cripto", "monção", "moncao", "fraca"}
REVELA = {0: "arroz", 1: "quinhentos", 4: "maior"}


# ---------------------------------------------------------------- ícones
def moeda_btc(c, x, y, s=1.0, a=1.0, rgb=AM, ang=0.0, racha=0.0):
    if a <= 0:
        return

    def d(cc):
        cc.save(); cc.translate(x, y); cc.rotate(ang); cc.scale(s, s)
        cc.drawCircle(0, 0, 120, paint(a * 0.9, (0.08, 0.07, 0.04)))
        cc.drawCircle(0, 0, 120, paint(a, rgb, stroke_w=8))
        cc.drawCircle(0, 0, 98, paint(a * 0.6, rgb, stroke_w=3))
        txt(cc, "₿", 0, 42, 130, a, 900, rgb=rgb)
        if racha > 0:
            pth = skia.Path(); pth.moveTo(-20, -120); pth.lineTo(10, -60); pth.lineTo(-15, -10); pth.lineTo(25, 50); pth.lineTo(5, 120)
            cc.drawPath(pth, paint(a * racha, (0.02, 0.02, 0.02), stroke_w=12))
            cc.drawPath(pth, paint(a * racha, VM, stroke_w=4))
        cc.restore()
    brilho(c, d, 16, 0.5 * a)


def saco(c, x, y, s=1.0, a=1.0, rgb=BR, rot="ARROZ"):
    """saco de arroz em pé (y = base)"""
    if a <= 0:
        return

    def d(cc):
        cc.save(); cc.translate(x, y); cc.scale(s, s)
        pth = skia.Path()
        pth.moveTo(-110, 0); pth.lineTo(-120, -250); pth.quadTo(-100, -300, -70, -310)
        pth.lineTo(-40, -350); pth.lineTo(40, -350); pth.lineTo(70, -310); pth.quadTo(100, -300, 120, -250)
        pth.lineTo(110, 0); pth.close()
        cc.drawPath(pth, paint(a * 0.9, (0.07, 0.07, 0.07)))
        cc.drawPath(pth, paint(a, rgb, stroke_w=6))
        cc.drawLine(-50, -330, 50, -330, paint(a, rgb, stroke_w=5))
        txt(cc, rot, 0, -150, 40, a, 900, rgb=rgb)
        for k in range(7):   # grãos
            gx, gy = -60 + k * 20, -90 + 12 * math.sin(k * 1.7)
            cc.save(); cc.translate(gx, gy); cc.rotate(25 * (k % 3 - 1))
            cc.drawOval(skia.Rect.MakeXYWH(-5, -11, 10, 22), paint(a * 0.8, rgb))
            cc.restore()
        cc.restore()
    brilho(c, d, 14, 0.45 * a)


def prato(c, x, y, s=1.0, a=1.0):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawOval(skia.Rect.MakeXYWH(-150, -30, 300, 60), paint(a, BR, stroke_w=5))
    mt = skia.Path(); mt.moveTo(-110, -10); mt.quadTo(0, -130, 110, -10)
    c.drawPath(mt, paint(a, BR, stroke_w=5))
    for k in range(14):
        gx = -80 + (k * 37) % 160; gy = -25 - (k * 23) % 60
        c.save(); c.translate(gx, gy); c.rotate(40 * (k % 3 - 1))
        c.drawOval(skia.Rect.MakeXYWH(-4, -9, 8, 18), paint(a * 0.8, BR))
        c.restore()
    c.restore()


def barra(c, x, base, larg_, alt, a, rgb, rot, valor, cheia=True):
    if a <= 0:
        return
    r = skia.Rect.MakeXYWH(x - larg_ / 2, base - alt, larg_, alt)
    c.drawRRect(skia.RRect.MakeRectXY(r, 12, 12), paint(a * (0.85 if cheia else 0.0), rgb))
    c.drawRRect(skia.RRect.MakeRectXY(r, 12, 12), paint(a, rgb, stroke_w=4))
    txt(c, valor, x, base - alt - 26, 44, a, 900, rgb=rgb, glow=8)
    txt(c, rot, x, base + 56, 32, a, 800)


def lingote(c, x, y, s=1.0, a=1.0, rgb=AM):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    pth = skia.Path(); pth.moveTo(-90, 40); pth.lineTo(-60, -40); pth.lineTo(60, -40); pth.lineTo(90, 40); pth.close()
    c.drawPath(pth, paint(a * 0.3, rgb)); c.drawPath(pth, paint(a, rgb, stroke_w=5))
    c.restore()


def nuvem(c, x, y, s=1.0, a=1.0, t=0.0, gotas=3, rgb=BR):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    pth = skia.Path()
    pth.addCircle(-60, 0, 55); pth.addCircle(10, -35, 70); pth.addCircle(80, 5, 50)
    pth.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-115, 0, 245, 55), 27, 27))
    pth.setFillType(skia.PathFillType.kWinding)
    c.drawPath(pth, paint(a * 0.15, rgb)); c.drawPath(pth, paint(a, rgb, stroke_w=5))
    for k in range(gotas):
        fase = (t * 1.3 + k * 0.37) % 1
        gx = -60 + k * 60
        c.drawLine(gx, 75 + fase * 160, gx - 6, 105 + fase * 160, paint(a * (1 - fase), (0.5, 0.75, 1.0), stroke_w=5))
    c.restore()


def planta(c, x, y, s=1.0, a=1.0, murcha=0.0, rgb=VD):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s * (1 - 0.45 * murcha))
    caule = skia.Path(); caule.moveTo(0, 0); caule.quadTo(10 + 60 * murcha, -90, 40 * murcha, -170)
    c.drawPath(caule, paint(a, rgb, stroke_w=5))
    for k in range(4):
        yy = -40 - k * 32; sg = 1 if k % 2 else -1
        f = skia.Path(); f.moveTo(5 * murcha * k, yy); f.quadTo(sg * 45, yy - 30 + 40 * murcha, sg * 70, yy + 10 + 50 * murcha)
        c.drawPath(f, paint(a, rgb, stroke_w=4))
    c.restore()


def grafico(c, x0, y0, w, h, pts, k, a, rgb=AM, marca=None):
    """linha que se desenha de 0 a k (0..1). pts em [0..1]x[0..1]."""
    if a <= 0:
        return
    c.drawLine(x0, y0, x0 + w, y0, paint(a * 0.5, BR, stroke_w=3))
    c.drawLine(x0, y0, x0, y0 - h, paint(a * 0.5, BR, stroke_w=3))
    n = len(pts) - 1
    lim = k * n
    pth = skia.Path(); ult = None
    for i, (u, v) in enumerate(pts):
        if i > lim + 1:
            break
        if i > lim:
            fr = lim - (i - 1); pu, pv = pts[i - 1]
            u, v = pu + (u - pu) * fr, pv + (v - pv) * fr
        X, Y = x0 + u * w, y0 - v * h
        if i == 0:
            pth.moveTo(X, Y)
        else:
            pth.lineTo(X, Y)
        ult = (X, Y)
    brilho(c, lambda cc: cc.drawPath(pth, paint(a, rgb, stroke_w=8)), 12, 0.6 * a)
    if ult:
        c.drawCircle(ult[0], ult[1], 14, paint(a, rgb))
    return ult


def globo(c, x, y, s=1.0, a=1.0, t=0.0):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawCircle(0, 0, 110, paint(a, BR, stroke_w=5))
    for k in (-1, 0, 1):
        c.drawOval(skia.Rect.MakeXYWH(-110 * (0.35 + 0.3 * abs(k)) if k else -40, -110, 220 * (0.35 + 0.3 * abs(k)) if k else 80, 220), paint(a * 0.6, BR, stroke_w=3))
    for yy in (-55, 0, 55):
        hw = math.sqrt(max(0, 110 ** 2 - yy ** 2))
        c.drawLine(-hw, yy, hw, yy, paint(a * 0.6, BR, stroke_w=3))
    c.restore()


# ---------------------------------------------------------------- cenas
def cena0(c, t, B):
    tb = B.T("bitcoin"); ta = B.T("arroz"); tl = B.T("almoco")
    cabeca(c, t, B, "EM 2026, O BITCOIN PERDEU PARA O", "ARROZ", ta - 0.1, AM)
    s = saida(t, B)
    # moeda entra, cai e racha quando "arroz" aparece
    e = entra(t, tb - 0.2)
    if e > 0:
        cai = ease(clamp((t - ta + 0.1) / 0.6))
        moeda_btc(c, CX + 260, 760 + 470 * cai, 0.95 * e, s * (1 - 0.85 * cai), AM, ang=35 * cai, racha=cai)
    es = entra(t, ta - 0.15)
    if es > 0:
        saco(c, CX - 260, CHAO - 10, 1.15 * es, s, AM)
        anel(c, CX - 260, CHAO - 200, t, ta, AM, 260)
    ep = entra(t, tl - 0.2)
    if ep > 0:
        prato(c, CX + 290, CHAO - 40, 0.8 * ep, s)
    boneco(c, CX + 30, CHAO, 0.85, s * p(t, 0.1, 0.4) * 0.9, BR, t=t, pose="cabeca" if t > ta + 0.2 else "baixo")


def cena1(c, t, B):
    tm = B.T("mil"); td = B.T("dois"); tb = B.T("bitcoin"); tq = B.T("quinhentos")
    cabeca(c, t, B, "US$ 1.000 NO COMEÇO DO ANO", "ARROZ x BITCOIN", tm - 0.3, BR)
    s = saida(t, B)
    base = 1250
    # arroz sobe a ~2000
    va = 1000 + contador(950, t, td - 0.3, 1.0)
    alt_a = 260 * va / 1000 * p(t, tm - 0.3, 0.4)
    barra(c, CX - 220, base, 230, alt_a, s * p(t, tm - 0.3, 0.3), VD if t > td - 0.3 else BR, "ARROZ", f"US$ {va:,.0f}".replace(",", "."))
    vb = 1000 - contador(480, t, tq - 0.3, 0.9)
    alt_b = 260 * vb / 1000 * p(t, tb - 0.3, 0.4)
    barra(c, CX + 220, base, 230, alt_b, s * p(t, tb - 0.3, 0.3), VM if t > tq - 0.3 else BR, "BITCOIN", f"US$ {vb:,.0f}".replace(",", "."))
    if t > tq - 0.1:
        anel(c, CX + 220, base - alt_b, t, tq, VM)
        txt(c, "−48%", CX + 220, base - alt_b - 110, 56, s * p(t, tq, 0.3), 900, rgb=VM, glow=10)
    if t > td:
        txt(c, "≈ +95%", CX - 220, base - alt_a - 110, 56, s * p(t, td + 0.4, 0.3), 900, rgb=VD, glow=10)


def cena2(c, t, B):
    to = B.T("ouro"); toc = B.T("oitocentos"); tac = B.T("acoes"); tp = B.T("passou")
    cabeca(c, t, B, "E NÃO FOI SÓ O BITCOIN", "RANKING 2026", to - 0.4, AM)
    s = saida(t, B)
    base = 1250
    itens = [("ARROZ", 1950, VD, tp - 0.2), ("AÇÕES EUA", 1070, BR, tac - 0.2), ("OURO", 840, AM, toc - 0.2), ("BITCOIN", 520, VM, 0.2)]
    for i, (rot, v, rgb, ti) in enumerate(itens):
        x = 175 + i * 243
        k = ease(clamp((t - ti) / 0.6))
        barra(c, x, base, 170, 330 * v / 1950 * k, s * p(t, ti, 0.25), rgb, rot, f"{v:,}".replace(",", "."))
    if t > to - 0.2:
        lingote(c, 175 + 2 * 243, 560, 0.9, s * p(t, to - 0.2, 0.3) * (1 - p(t, tp - 0.3, 0.3)), AM)
    if t > tp - 0.2:
        e = entra(t, tp - 0.2)
        pilula(c, "O ARROZ PASSOU TODO MUNDO", CX, 560, 36 * max(e, 0.01), s, VD, cheia=True)
        anel(c, 175, base - 330, t, tp, VD, 300)


def cena3(c, t, B):
    ti = B.T("india"); tf = B.T("fraca"); tq = B.T("quarenta"); te = B.T("encolheu"); tu = B.T("unidos")
    cabeca(c, t, B, "MAS POR QUÊ?", "ÍNDIA", ti - 0.1, AM)
    s = saida(t, B)
    nuvem(c, CX - 160, 640, 1.0, s * p(t, B.T("chuva") - 0.3, 0.4), t, gotas=2 if t > tf else 5)
    if t > tf - 0.1:
        pilula(c, "MONÇÃO FRACA", CX - 160, 520, 30, s * p(t, tf - 0.1, 0.3), VM)
    mur = ease(clamp((t - te + 0.2) / 0.8))
    for k in range(5):
        planta(c, 140 + k * 95, CHAO, 0.9, s * p(t, tf + 0.1 + k * 0.08, 0.3), mur)
    eg = entra(t, tq - 0.3)
    if eg > 0:
        globo(c, CX + 250, 760, 0.95 * eg, s)
        txt(c, "≈40%", CX + 250, 785, 70, s * clamp(eg), 900, rgb=AM, glow=10)
        txt(c, "DO ARROZ VENDIDO NO MUNDO", CX + 250, 930, 24, s * p(t, tq, 0.3), 800)
    if t > tu - 0.3:
        pilula(c, "EUA: SAFRA MENOR TAMBÉM", CX + 250, 1060, 28, s * p(t, tu - 0.3, 0.3), BR)


def cena4(c, t, B):
    tr = B.T("resultado"); tm = B.T("maior"); td = B.T("dezoito")
    cabeca(c, t, B, "NESTA SEMANA", "RECORDE", tm - 0.1, AM)
    s = saida(t, B)
    pts = [(0, 0.15), (0.1, 0.12), (0.2, 0.2), (0.3, 0.18), (0.42, 0.3), (0.55, 0.36), (0.65, 0.5), (0.75, 0.58), (0.85, 0.78), (1.0, 1.0)]
    k = ease(clamp((t - tr + 0.2) / (tm - tr + 0.4)))
    ult = grafico(c, 130, 1250, 820, 620, pts, k, s * p(t, tr - 0.3, 0.3), AM)
    if t > tm - 0.1 and ult:
        anel(c, ult[0], ult[1], t, tm, AM, 300)
        pilula(c, "MAIOR PREÇO DESDE 2008", CX, 520, 36, s * p(t, tm, 0.3), AM, cheia=True)
    ec = entra(t, td - 0.3)
    if ec > 0:
        calendario(c, CX - 230, 820, 1.0 * ec, s, "18", AM)
        txt(c, "ANOS", CX - 230, 960, 40, s * clamp(ec), 900, rgb=AM)


def cena5(c, t, B):
    tc = B.T("calma"); tpc = B.T("pacote"); td = B.T("despencou"); tw = B.T("duas")
    cabeca(c, t, B, "MAS CALMA", "NÃO É O DO MERCADO", tc - 0.1, BR)
    s = saida(t, B)
    fase2 = t > B.T("dois") - 0.3
    a1 = s * (1 - p(t, B.T("dois") - 0.3, 0.3))
    if a1 > 0:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(CX - 400, 760, 340, 230), 16, 16), paint(a1, BR, stroke_w=5))
        c.drawLine(CX - 230, 990, CX - 230, 1050, paint(a1, BR, stroke_w=5)); c.drawLine(CX - 300, 1050, CX - 160, 1050, paint(a1, BR, stroke_w=5))
        grafico(c, CX - 375, 960, 290, 160, [(0, .1), (.3, .3), (.5, .25), (.75, .7), (1, 1)], 1.0, a1, VD)
        txt(c, "BOLSA DOS EUA", CX - 230, 1130, 30, a1 * p(t, B.T("bolsa") - 0.2, 0.3), 800, rgb=AM)
        saco(c, CX + 230, 1080, 0.8, a1 * p(t, tpc - 0.3, 0.3), BR, "MERCADO")
        xis(c, CX + 230, 930, 1.6, a1 * p(t, tpc, 0.2))
    if fase2:
        pts = [(0, 0.2), (0.2, 0.4), (0.35, 0.65), (0.5, 1.0), (0.62, 0.85), (0.75, 0.6), (0.9, 0.5), (1.0, 0.45)]
        k = ease(clamp((t - B.T("dois") + 0.2) / (tw - B.T("dois") + 0.6)))
        cor = VM if t > td - 0.2 else AM
        grafico(c, 140, 1250, 800, 560, pts, k, s * p(t, B.T("dois") - 0.3, 0.3), cor)
        txt(c, "2008", 140 + 0.5 * 800, 1310, 34, s * p(t, B.T("dois"), 0.3), 900, rgb=AM)
        if t > td - 0.1:
            et = entra(t, td - 0.1)
            txt(c, "−25%", CX + 230, 700, 110 * max(et, 0.01), s, 900, rgb=VM, glow=14)
        if t > tw - 0.2:
            pilula(c, "EM 2 SEMANAS", CX + 230, 830, 32, s * p(t, tw - 0.2, 0.3), VM, cheia=True)


def cena6(c, t, B):
    tl = B.T("licao"); tn = B.T("ninguem"); tp = B.T("promete"); tv = B.T("vendendo")
    cabeca(c, t, B, "A LIÇÃO", "NINGUÉM SABE", tn - 0.1, AM)
    s = saida(t, B)
    boneco(c, CX - 260, CHAO, 1.0, s * p(t, tl - 0.3, 0.4), AM, t=t, pose="cabeca" if t < tp else "baixo")
    for k, (dx, dy) in enumerate(((-90, -560), (0, -620), (90, -560))):
        txt(c, "?", CX - 260 + dx, CHAO + dy, 70, s * p(t, tn + k * 0.12, 0.25) * (1 - p(t, tp, 0.3)), 900, rgb=AM)
    xg = CX + 520 - 260 * ease(clamp((t - tp + 0.6) / 0.8))
    boneco(c, xg, CHAO, 1.0, s * p(t, tp - 0.6, 0.3) * 0.85, CZ, glow=False, t=t, pose="aponta")
    if t > tp - 0.1:
        balao(c, "ESSE VAI SUBIR!", xg - 40, CHAO - 470, 30, s * p(t, tp - 0.1, 0.3))
    if t > tv - 0.1:
        et = entra(t, tv - 0.1)
        pilula(c, "ESTÁ VENDENDO ALGO", xg - 20, 640, 32 * max(et, 0.01), s, VM, cheia=True)


def cena7(c, t, B):
    tc = B.T("comenta"); ta = B.T("arroz"); tb = B.T("bitcoin"); tm = B.T("manda")
    cabeca(c, t, B, "E VOCÊ?", "ARROZ OU BITCOIN", tc - 0.1, AM)
    ea = entra(t, ta - 0.2); eb = entra(t, tb - 0.2)
    if ea > 0:
        saco(c, CX - 230, 1060, 0.85 * ea, 1.0, AM)
        pilula(c, "COMENTA: ARROZ", CX - 230, 1150, 28, clamp(ea), AM, cheia=True)
    if eb > 0:
        moeda_btc(c, CX + 230, 870, 0.9 * eb, 1.0, AM)
        pilula(c, "COMENTA: BITCOIN", CX + 230, 1150, 28, clamp(eb), AM)
    boneco(c, CX, CHAO, 0.9, p(t, tc - 0.4, 0.4), BR, t=t, pose="cima")
    txt(c, "manda pro amigo que só fala de cripto", W / 2, 1400, 30, p(t, tm, 0.4) * 0.85, 700)
    txt(c, "@vetor.estrategico", W / 2, 1455, 30, p(t, tm + 0.3, 0.5) * 0.7, 600, espac=0.02)
    fim = p(t, B.dur - 0.5, 0.5)
    if fim > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(fim, (0, 0, 0)))


CENAS = [cena0, cena1, cena2, cena3, cena4, cena5, cena6, cena7]
