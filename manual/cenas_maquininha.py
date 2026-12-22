"""Cenas: '42 turistas, R$ 572 mil: o golpe da maquininha do Natal' (silhueta v2)."""
import math

import skia

from silhueta import (AM, VM, BR, CHAO, CX, W, H, boneco, balao, pilula, txt, cabeca, saida, contador, reais, paint,
                      brilho, larg, predio)
from explicado import p, ease, clamp, telefone, xis, alerta, check

# palavras que puxam pop/whoosh/impacto (som) — (palavra, efeito, ganho dB, n-ésima ocorrência)
SONS = {
    0: [("quarenta", "pop", -17), ("quinhentos", "moedas", -16), ("doze", "tique", -15), ("maquininha", "impacto", -12)],
    1: [("alerta", "riser", -16), ("atras", "whoosh_curto", -16), ("funciona", "pop", -18)],
    2: [("tela", "pop", -17), ("trincado", "estatica", -18), ("valor", "pop", -18), ("mil", "impacto", -11)],
    3: [("troca", "whoosh", -15), ("senha", "obturador", -15), ("parecido", "whoosh_curto", -15), ("embora", "pop", -18), ("fica", "caixa", -15)],
    4: [("presente", "pop", -16), ("flores", "pop", -18), ("taxa", "carimbo", -13), ("quebrada", "estatica", -18)],
    5: [("celular", "tv_liga", -16), ("falha", "estatica", -16), ("tentativa", "tique", -14), ("milhares", "impacto", -11)],
    6: [("confira", "caneta", -15), ("veja", "caneta", -15), ("passe", "caneta", -15)],
    7: [("banco", "pop", -16), ("bloqueia", "carimbo", -14), ("comenta", "pop", -17), ("manda", "whoosh_curto", -17)],
}
POPS = {}  # compat
PUNCH = {0: ["quinhentos", "maquininha"], 1: ["alerta", "voce"], 2: ["mil"], 3: ["troca", "senha"], 4: ["taxa"],
         5: ["celular", "milhares"], 6: ["sempre"], 7: ["banco", "comenta"]}
TREME = {0: ["maquininha"], 2: ["mil"], 5: ["milhares"], 4: ["taxa"]}
CHAVES = {"maquininha", "golpe", "alerta", "febraban", "senha", "cartao", "presente", "taxa", "sempre", "banco",
          "natal", "celular", "troca", "quebrada", "turistas", "reais", "mil", "trincado", "golpista", "milhares"}
REVELA = {0: "quinhentos", 2: "mil", 5: "milhares"}   # trilha some antes e volta com batida


# ---------------------------------------------------------------- ícones
def maquininha(c, x, y, s=1.0, a=1.0, valor="R$ 5,00", rachada=True, cor_valor=BR, t=0.0, glitch=0.0, ang=0.0):
    if a <= 0:
        return

    def d(cc):
        cc.save(); cc.translate(x, y); cc.rotate(ang); cc.scale(s, s)
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-110, -190, 220, 380), 34, 34), paint(a * 0.95, (0.08, 0.08, 0.09)))
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-110, -190, 220, 380), 34, 34), paint(a, BR, stroke_w=6))
        # visor
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-85, -160, 170, 110), 14, 14), paint(a, BR, stroke_w=4))
        gx = 6 * math.sin(t * 60) * glitch
        tam = 34 if len(valor) <= 8 else 22
        txt(cc, valor, gx, -95, tam, a, 900, rgb=cor_valor)
        if rachada:
            pt = paint(a * 0.9, BR, stroke_w=3)
            pth = skia.Path(); pth.moveTo(-40, -160); pth.lineTo(-10, -118); pth.lineTo(-30, -92); pth.lineTo(5, -50)
            pth.moveTo(-10, -118); pth.lineTo(35, -128); pth.lineTo(85, -150)
            pth.moveTo(-30, -92); pth.lineTo(-85, -80)
            cc.drawPath(pth, pt)
        # teclado
        for r in range(4):
            for k in range(3):
                cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-72 + k * 52, -20 + r * 44, 40, 30), 8, 8), paint(a * 0.8, BR, stroke_w=3))
        cc.restore()
    brilho(c, d, 16, 0.45 * a)


def cartao(c, x, y, s=1.0, a=1.0, rgb=AM, ang=0.0):
    if a <= 0:
        return

    def d(cc):
        cc.save(); cc.translate(x, y); cc.rotate(ang); cc.scale(s, s)
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-95, -60, 190, 120), 14, 14), paint(a * 0.9, (0.07, 0.07, 0.07)))
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-95, -60, 190, 120), 14, 14), paint(a, rgb, stroke_w=5))
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-70, -28, 40, 30), 5, 5), paint(a, rgb, stroke_w=3))
        for k in range(4):
            cc.drawLine(-70 + k * 38, 32, -46 + k * 38, 32, paint(a, rgb, stroke_w=4))
        cc.restore()
    brilho(c, d, 12, 0.5 * a)


def olho(c, x, y, s=1.0, a=1.0, rgb=VM):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    pth = skia.Path(); pth.moveTo(-70, 0); pth.quadTo(0, -60, 70, 0); pth.quadTo(0, 60, -70, 0)
    c.drawPath(pth, paint(a, rgb, stroke_w=5))
    c.drawCircle(0, 0, 18, paint(a, rgb))
    c.restore()


def presente(c, x, y, s=1.0, a=1.0, rgb=AM):
    if a <= 0:
        return

    def d(cc):
        cc.save(); cc.translate(x, y); cc.scale(s, s)
        cc.drawRect(skia.Rect.MakeXYWH(-80, -60, 160, 120), paint(a, rgb, stroke_w=5))
        cc.drawRect(skia.Rect.MakeXYWH(-92, -92, 184, 34), paint(a, rgb, stroke_w=5))
        cc.drawLine(0, -92, 0, 60, paint(a, rgb, stroke_w=5))
        for sg in (-1, 1):
            laco = skia.Path(); laco.moveTo(0, -92); laco.cubicTo(sg * 20, -140, sg * 70, -130, sg * 10, -94)
            cc.drawPath(laco, paint(a, rgb, stroke_w=5))
        cc.restore()
    brilho(c, d, 12, 0.5 * a)


def flores(c, x, y, s=1.0, a=1.0):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, (dx, dy) in enumerate(((-30, -120), (0, -150), (30, -118))):
        c.drawLine(0, 0, dx, dy, paint(a, BR, stroke_w=4))
        for j in range(5):
            ang = j / 5 * 2 * math.pi
            c.drawCircle(dx + 16 * math.cos(ang), dy + 16 * math.sin(ang), 10, paint(a, BR, stroke_w=3))
    c.restore()


def arvore(c, x, y, s=1.0, a=1.0, t=0.0):
    if a <= 0:
        return

    def d(cc):
        cc.save(); cc.translate(x, y); cc.scale(s, s)
        for k in range(3):
            tri = skia.Path(); w = 90 + k * 40; yy = -330 + k * 90
            tri.moveTo(0, yy); tri.lineTo(w, yy + 130); tri.lineTo(-w, yy + 130); tri.close()
            cc.drawPath(tri, paint(a, BR, stroke_w=5))
        cc.drawRect(skia.Rect.MakeXYWH(-22, -20, 44, 20), paint(a, BR, stroke_w=5))
        pisca = 0.5 + 0.5 * math.sin(t * 5)
        cc.drawCircle(0, -345, 16, paint(a * (0.5 + 0.5 * pisca), AM))
        for i, (bx, by) in enumerate(((-40, -200), (50, -150), (-70, -90), (60, -60), (0, -120))):
            cc.drawCircle(bx, by, 9, paint(a * (0.4 + 0.6 * ((pisca + i * 0.3) % 1)), AM))
        cc.restore()
    brilho(c, d, 14, 0.45 * a)


def mini(c, x, y, a, rgb=BR):
    c.drawCircle(x, y - 46, 9, paint(a, rgb))
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 12, y - 35, 24, 35), 10, 10), paint(a, rgb))


def entra(t, t0, d=0.35):
    """escala com 'overshoot' (pulo) na entrada"""
    k = clamp((t - t0) / d)
    if k <= 0:
        return 0.0
    c1, c3 = 1.70158, 2.70158
    return 1 + c3 * (k - 1) ** 3 + c1 * (k - 1) ** 2


def anel(c, x, y, t, t0, rgb=AM, rmax=260):
    k = clamp((t - t0) / 0.7)
    if 0 < k < 1:
        c.drawCircle(x, y, 60 + rmax * ease(k), paint((1 - k) * 0.8, rgb, stroke_w=4))


# ---------------------------------------------------------------- cenas
def cena0(c, t, B):
    tq = B.T("quinhentos"); tm = B.T("maquininha")
    cab = reais(contador(572600, t, tq - 0.2, 1.0)) if t > tq - 0.2 else ""
    cabeca(c, t, B, "42 TURISTAS · 12 DIAS", cab.replace(",00", ""), tq - 0.2, AM)
    s = saida(t, B)
    # 42 mini-bonecos surgindo
    t42 = B.T("quarenta")
    for i in range(42):
        r, k = divmod(i, 14)
        ti = t42 + i * 0.035
        a = s * p(t, ti, 0.15) * (0.25 if t > tm else 0.75)
        mini(c, 150 + k * 56, 760 + r * 90, a)
    # maquininha entra com impacto
    e = entra(t, tm - 0.15)
    if e > 0:
        maquininha(c, CX + 20, CHAO - 260, 1.05 * e, s, "R$ ???", True, VM, t, 0.6)
        anel(c, CX + 20, CHAO - 260, t, tm, VM)
    boneco(c, CX - 300, CHAO, 0.9, s * p(t, 0.2, 0.4) * (1 if t < tm else 0.5), glow=False, t=t, pose="cabeca" if t > tm + 0.3 else "baixo")


def cena1(c, t, B):
    ta = B.T("alerta")
    cabeca(c, t, B, "NATAL · FEBRABAN", "ALERTA", ta, VM)
    s = saida(t, B)
    arvore(c, CX - 250, CHAO, 1.0, s * p(t, 0.1, 0.4), t)
    e = entra(t, ta - 0.1)
    if e > 0:
        alerta(c, CX + 60, 720, 1.2 * e, s)
        anel(c, CX + 60, 720, t, ta, VM)
    tv = B.T("atras")
    boneco(c, CX + 120, CHAO, 1.05, s * p(t, 0.3, 0.4), AM, t=t, pose="baixo" if t < tv else "maos")
    xg = CX + 520 - 200 * ease(clamp((t - tv + 0.4) / 1.0))
    boneco(c, xg, CHAO, 0.95, s * p(t, tv - 0.5, 0.4) * 0.7, (0.55, 0.55, 0.58), glow=False, t=t, capuz=True)
    pilula(c, "VAI ATRÁS DE VOCÊ", CX + 120, 1440, 30, s * p(t, tv, 0.4), AM)


def cena2(c, t, B):
    tt = B.T("tela")
    cabeca(c, t, B, "GOLPE 1", "TELA QUEBRADA", tt, BR)
    s = saida(t, B)
    tm = B.T("mil")
    tv = B.T("valor")
    vira = t > tm - 0.1
    val = "R$ 5.000,00" if vira else "R$ 5,00"
    e = entra(t, tt - 0.1)
    maquininha(c, CX, CHAO - 300, 1.25 * max(e, 0), s, val, True, VM if vira else BR, t, 1.0 if abs(t - tm) < 0.4 else 0.0)
    if vira:
        anel(c, CX, CHAO - 420, t, tm, VM, 320)
    boneco(c, CX - 330, CHAO, 0.95, s * p(t, 0.2, 0.4) * 0.75, (0.55, 0.55, 0.58), glow=False, t=t, capuz=True, pose="segura")
    boneco(c, CX + 330, CHAO, 1.0, s * p(t, 0.4, 0.4), AM, t=t, pose="cabeca" if vira else "baixo")
    if tv < t < tm:
        balao(c, "?", CX + 330, CHAO - 380, 44, s * p(t, tv, 0.3), AM)


def cena3(c, t, B):
    tr = B.T("troca"); ts = B.T("senha"); tp = B.T("parecido"); te = B.T("embora"); tf = B.T("fica")
    cabeca(c, t, B, "GOLPE 2", "TROCA DO CARTÃO", tr - 0.2, BR)
    s = saida(t, B)
    xg, xv = CX - 260, CX + 230 + 260 * ease(clamp((t - te) / 1.2))
    boneco(c, xg, CHAO, 1.0, s * p(t, 0.2, 0.4) * 0.8, (0.55, 0.55, 0.58), glow=False, t=t, capuz=True,
           pose="cima" if t > tf else ("aponta" if t > tp else "baixo"))
    boneco(c, xv, CHAO, 1.0, s * p(t, 0.3, 0.4), AM, t=t, pose="segura")
    olho(c, xg, CHAO - 640, 1.0, s * p(t, B.T("olha") - 0.1, 0.3) * (1 - p(t, tp, 0.3)))
    pilula(c, "SENHA: ••••", xg, CHAO - 720, 30, s * p(t, ts - 0.1, 0.3) * (1 - p(t, tp, 0.3)), VM)
    # dois cartões trocando de mão
    k = ease(clamp((t - tp + 0.2) / 0.7))
    meio = (xg + xv) / 2
    cartao(c, meio + 120 - 360 * k, CHAO - 470 - 80 * math.sin(k * math.pi), 0.9, s * p(t, tr - 0.2, 0.3), AM, ang=-20 * k)
    cartao(c, meio - 120 + 360 * k, CHAO - 470 + 80 * math.sin(k * math.pi), 0.9, s * p(t, tp - 0.3, 0.3), (0.6, 0.6, 0.62), ang=20 * k)
    if t > tf:
        pilula(c, "CARTÃO + SENHA", xg, CHAO - 640, 32, s * p(t, tf, 0.3), VM, cheia=True)


def cena4(c, t, B):
    tpz = B.T("presente"); tx = B.T("taxa")
    cabeca(c, t, B, "GOLPE 3", "O PRESENTE", tpz - 0.2, AM)
    s = saida(t, B)
    xe = CX + 520 - 330 * ease(clamp(t / 1.2))
    boneco(c, xe, CHAO, 1.0, s * p(t, 0.1, 0.4) * 0.8, (0.55, 0.55, 0.58), glow=False, t=t, pose="segura")
    flores(c, xe - 70, CHAO - 170, 0.9, s * p(t, B.T("flores") - 0.2, 0.3))
    e = entra(t, tpz - 0.1)
    if e > 0:
        presente(c, xe + 20, CHAO - 420, 0.8 * e, s * (1 - p(t, tx, 0.3) * 0.7))
    boneco(c, CX - 260, CHAO, 1.0, s * p(t, 0.3, 0.4), AM, t=t, pose="maos" if t < tx else "cabeca")
    et = entra(t, tx - 0.1)
    if et > 0:
        pilula(c, "TAXA DE ENTREGA", CX + 60, 640, 36 * et, s, VM, cheia=True)
        maquininha(c, CX + 20, CHAO - 520, 0.6 * min(1, et), s * p(t, B.T("quebrada") - 0.4, 0.3), "R$ ???", True, VM, t)


def cena5(c, t, B):
    tc = B.T("celular"); tf = B.T("falha"); tn = B.T("tentativa"); tm = B.T("milhares")
    cabeca(c, t, B, "NO RIO, ELE USAVA ATÉ UM", "CELULAR", tc - 0.1, AM)
    s = saida(t, B)
    inclina = -28 * ease(clamp((t - B.T("inclinada") + 0.2) / 0.5))
    e = entra(t, tc - 0.15)
    if e > 0:
        c.save(); c.translate(CX + 120, 980); c.rotate(inclina); c.scale(e, e)
        telefone(c, 0, 0, 1.4, s)
        if t > tf - 0.1:
            txt(c, "FALHA" if t < tn else ("TENTE DE NOVO" if t < tm - 0.2 else "APROVADO"), 0, 10, 30 if t < tm - 0.2 else 34,
                s, 900, rgb=VM if t < tm - 0.2 else AM)
        c.restore()
    boneco(c, CX - 260, CHAO, 1.0, s * p(t, 0.2, 0.4), AM, t=t, pose="cabeca" if t > tm else "baixo")
    if t > tm - 0.2:
        v = contador(3000, t, tm - 0.2, 0.8)
        txt(c, reais(v) + "+", CX + 120, 1280, 70, s, 900, rgb=VM, glow=10)
    if tf < t < tm:
        xis(c, CX + 120, 980, 1.3, s * (0.5 + 0.5 * math.sin(t * 12)))


def cena6(c, t, B):
    cabeca(c, t, B, "GRAVA OS 3 SEMPRES DA", "FEBRABAN", B.T("febraban") - 0.1, AM)
    s = saida(t, B)
    itens = [("confira", "CONFIRA O VALOR NA TELA"), ("veja", "VEJA SE O CARTÃO É O SEU"), ("passe", "PASSE VOCÊ MESMO")]
    for i, (w, rot) in enumerate(itens):
        ti = B.T(w) - 0.4
        y = 640 + i * 230
        e = entra(t, ti)
        a = s * clamp(e)
        if a <= 0:
            continue
        c.save(); c.translate(140, y); c.scale(max(e, 0.01), max(e, 0.01))
        c.drawCircle(0, 0, 58, paint(a, AM, stroke_w=5))
        check(c, 0, 0, 1.5, a * p(t, ti + 0.4, 0.2))
        c.restore()
        txt(c, "SEMPRE", 230, y - 20, 34, a, 900, rgb=AM, alinha="e")
        txt(c, rot, 230, y + 32, 38, a, 800, alinha="e")
        if i == 0:
            maquininha(c, W - 140, y + 10, 0.35, a, "R$ 50", False, AM, t)
        elif i == 1:
            cartao(c, W - 140, y, 0.6, a, AM)
        else:
            boneco(c, W - 140, y + 110, 0.45, a, AM, refl=False, t=t, pose="segura")


def cena7(c, t, B):
    tb = B.T("banco")
    cabeca(c, t, B, "CAIU?", "AVISA O BANCO", tb - 0.1, AM)
    s = 1.0
    e = entra(t, tb - 0.1)
    if e > 0:
        predio(c, CX - 250, CHAO, 0.8 * e, s, AM, rotulo="BANCO")
    tbl = B.T("bloqueia")
    cartao(c, CX + 220, 760, 1.0, p(t, tbl - 0.2, 0.3), AM)
    xis(c, CX + 220, 760, 1.4, p(t, tbl, 0.2))
    pilula(c, "CONTESTA A COMPRA", CX + 220, 900, 30, p(t, B.T("contesta") - 0.2, 0.3))
    tcm = B.T("comenta")
    boneco(c, CX + 220, CHAO, 1.0, p(t, tcm - 0.4, 0.4), AM, t=t, pose="cima")
    balao(c, "JÁ TENTARAM COM VOCÊ?", CX + 150, 1060, 30, p(t, tcm - 0.2, 0.35))
    tm = B.T("manda")
    txt(c, "@vetor.estrategico", W / 2, 1440, 32, p(t, tm, 0.5) * 0.7, 600, espac=0.02)
    fim = p(t, B.dur - 0.5, 0.5)
    if fim > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(fim, (0, 0, 0)))


CENAS = [cena0, cena1, cena2, cena3, cena4, cena5, cena6, cena7]
