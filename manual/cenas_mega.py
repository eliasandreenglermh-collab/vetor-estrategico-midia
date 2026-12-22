"""Cenas do vídeo 'Se você ganhar R$ 1 bilhão na Mega da Virada' (formato silhueta)."""
import math
import random

import skia

from silhueta import (AM, VM, BR, CHAO, CX, W, H, boneco, balao, bilhete, calendario, cama, predio, pilula, txt, cabeca,
                      saida, contador, reais, paint, brilho, larg)
from explicado import p, ease, clamp, telefone, xis

POPS = {0: ["bilhao", "bilhete", "seguinte"], 1: ["limpo", "receita", "quatrocentos"], 2: ["silencio", "posta", "familia"],
        3: ["noventa", "documento", "perdeu"], 4: ["poupanca", "seis", "duzentos"], 5: ["sozinho", "uma"],
        6: ["ligar", "golpe", "caixa"], 7: ["comenta", "manda"]}


def cena0(c, t, B):
    tb = B.T("bilhao")
    cabeca(c, t, B, "UM BILHÃO DE REAIS", reais(contador(1e9, t, tb - 0.4, 1.4)) if t > tb - 0.4 else "", tb - 0.4, AM)
    s = saida(t, B)
    tv = B.T("bilhete")
    boneco(c, CX, CHAO, 1.25, s * p(t, 0.3, 0.5))
    txt(c, "VOCÊ", CX, CHAO + 60, 30, s * p(t, 0.3, 0.5) * 0.8, 700, espac=0.15)
    bilhete(c, CX + 230, 880 - 20 * math.sin(t * 2), 1.0, s * p(t, tv - 0.2, 0.4))
    ts = B.T("seguinte")
    balao(c, "?", CX - 150, 820, 54, s * p(t, ts - 0.4, 0.35), AM)


def cena1(c, t, B):
    tl = B.T("limpo")
    cabeca(c, t, B, "ESSE BILHÃO JÁ VEM", "LIMPO", tl, AM)
    s = saida(t, B)
    # barra do prêmio bruto que se divide: 70% você, 30% Receita
    y = 760; x0, x1 = 120, W - 120
    a0 = s * p(t, 0.2, 0.4)
    tr = B.T("receita")
    k = p(t, tr - 0.2, 0.6)
    xm = x0 + (x1 - x0) * 0.70
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y - 45, x1, y + 45), 20, 20), paint(a0 * 0.25))
    txt(c, "PRÊMIO BRUTO · R$ 1,43 BI", W / 2, y - 70, 28, a0 * 0.8, 700, espac=0.08)
    if k > 0:
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y - 45, xm - 6, y + 45), 20, 20), paint(s * k, AM))
        c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(xm + 6, y - 45, x1, y + 45), 20, 20), paint(s * k, VM, stroke_w=4))
        txt(c, "70% · VOCÊ", (x0 + xm) / 2, y + 12, 34, s * k, 800, rgb=(0.06, 0.06, 0.06))
        txt(c, "30%", (xm + x1) / 2, y + 12, 34, s * k, 800, rgb=VM)
    tq = B.T("quatrocentos")
    predio(c, CX + 250, CHAO, 0.75, s * p(t, tr - 0.1, 0.4), rotulo="RECEITA FEDERAL")
    pilula(c, "≈ R$ 428 MI DE IMPOSTO", CX + 250, 920, 28, s * p(t, tq - 0.2, 0.4), VM)
    boneco(c, CX - 200, CHAO, 1.0, s * p(t, 0.4, 0.4))
    pilula(c, "R$ 1 BI LÍQUIDO", CX - 200, 1000, 28, s * p(t, tq + 0.6, 0.4), AM, cheia=True)


def cena2(c, t, B):
    ts = B.T("silencio")
    cabeca(c, t, B, "ETAPA 1", "SILÊNCIO", ts, BR)
    s = saida(t, B)
    boneco(c, CX - 230, CHAO, 1.15, s * p(t, 0.2, 0.4), AM)
    # grupo da família (cinza) com perguntas que somem
    tf_ = B.T("familia")
    for i, xx in enumerate((CX + 120, CX + 250, CX + 380)):
        a = s * p(t, tf_ - 0.6 + i * 0.12, 0.35) * 0.45
        boneco(c, xx, CHAO, 0.8, a, glow=False)
        balao(c, "?", xx + 10, CHAO - 330, 36, a * 1.6 * (1 - p(t, B.dur - 1.2, 0.5)))
    tp = B.T("posta")
    telefone(c, CX - 230, 860, 0.7, s * p(t, tp - 0.3, 0.35))
    xis(c, CX - 230, 860, 1.3, s * p(t, tp, 0.25))
    tm = B.T("menos")
    pilula(c, "QUANTO MENOS GENTE SOUBER, MELHOR", W / 2, 1520, 30, s * p(t, tm - 0.2, 0.4))


def cena3(c, t, B):
    tn = B.T("noventa")
    cabeca(c, t, B, "ETAPA 2 · O RELÓGIO", "90 DIAS", tn, AM)
    s = saida(t, B)
    tp = B.T("perdeu")
    n = 90 if t < tn else max(0, int(round(90 - 89 * clamp((t - tn) / max(0.5, tp - tn - 0.3)))))
    calendario(c, CX - 200, 960, 1.0, s * p(t, tn - 0.3, 0.4), str(n), AM if n > 0 else VM)
    td = B.T("documento")
    predio(c, CX + 230, CHAO, 0.7, s * p(t, B.T("agencia") - 0.2, 0.4), rotulo="AGÊNCIA DA CAIXA")
    pilula(c, "DOCUMENTO + BILHETE", CX + 230, 880, 28, s * p(t, td - 0.1, 0.4))
    a = s * p(t, tp - 0.3, 0.4)
    boneco(c, CX - 200, CHAO, 0.85, a * 0.5, glow=False)
    pilula(c, "− R$ 1,4 MILHÃO", CX - 200, 1520, 34, a, VM, cheia=True)
    txt(c, "NÃO FOI BUSCAR", CX - 200, 1600, 26, a * 0.8, 700, espac=0.1)


def cena4(c, t, B):
    tsx = B.T("seis")
    cabeca(c, t, B, "ETAPA 3 · NA POUPANÇA", "R$ 6 MI / MÊS", tsx - 0.1, AM)
    s = saida(t, B)
    td = B.T("duzentos")
    cama(c, CX, CHAO, s * p(t, 0.2, 0.4))
    # boneco deitado na cama
    boneco(c, CX + 120, CHAO - 150, 0.75, s * p(t, 0.3, 0.4), refl=False, deitado=True)
    if t > td - 0.3:
        dia = contador(200000, t, td - 0.3, 1.2)
        txt(c, reais(dia), W / 2, 900, 96, s, 900, rgb=AM, glow=12)
        txt(c, "POR DIA", W / 2, 960, 34, s * 0.85, 700, espac=0.15)
    tz = B.T("cama")
    balao(c, "Z z z", CX - 120, CHAO - 260, 30, s * p(t, tz - 0.3, 0.4) * (0.6 + 0.4 * math.sin(t * 3)))
    # moedinhas subindo
    if t > tsx:
        for i in range(6):
            f = ((t - tsx) * 0.5 + i / 6) % 1
            x = CX - 250 + i * 100
            c.drawCircle(x, CHAO - 40 - 500 * f, 14, paint(s * (1 - f) * 0.8, AM, stroke_w=4))


def cena5(c, t, B):
    tu = B.T("uma")
    cabeca(c, t, B, "A CHANCE É DE", "1 EM 50 MILHÕES", tu - 0.1, AM)
    s = saida(t, B)
    tsz = B.T("sozinho")
    pilula(c, "17 EDIÇÕES · NINGUÉM LEVOU SOZINHO", W / 2, 560, 28, s * p(t, tsz - 0.4, 0.4))
    # multidão de pontos com 1 destacado
    random.seed(7)
    k = p(t, B.T("dezessete") - 0.2, 2.5)
    cols, rows = 26, 16
    for r in range(rows):
        for cc in range(cols):
            i = r * cols + cc
            if i / (cols * rows) > k:
                continue
            x = 90 + cc * 35; y = 700 + r * 38
            dest = (r, cc) == (9, 17)
            if dest:
                brilho(c, lambda cv: cv.drawCircle(x, y, 11, paint(s, AM)), 10, 0.9)
            else:
                c.drawCircle(x, y, 7, paint(s * 0.28))
    txt(c, "UMA APOSTA SIMPLES", W / 2, 1400, 30, s * p(t, tu, 0.4) * 0.8, 700, espac=0.1)


def cena6(c, t, B):
    tg = B.T("golpe")
    cabeca(c, t, B, "\"VOCÊ GANHOU\"?", "É GOLPE", tg - 0.1, VM)
    s = saida(t, B)
    tl = B.T("ligar")
    telefone(c, CX - 140, 950, 1.15, s * p(t, tl - 0.3, 0.4), t, toca=t < tg)
    balao(c, "VOCÊ GANHOU!", CX + 160, 760, 34, s * p(t, B.T("ganhou") - 0.2, 0.35) * (1 - p(t, tg, 0.3) * 0.6), AM)
    xis(c, CX - 140, 950, 2.6, s * p(t, tg, 0.25))
    boneco(c, CX + 260, CHAO, 0.9, s * p(t, 0.3, 0.4) * 0.6, glow=False)
    tc = B.T("caixa")
    pilula(c, "A CAIXA NÃO LIGA PRA GANHADOR", W / 2, 1520, 32, s * p(t, tc - 0.2, 0.4), AM, cheia=True)


def cena7(c, t, B):
    cabeca(c, t, B, "E A PRIMEIRA COISA", "QUE VOCÊ FARIA?", 0.4, AM)
    s = 1.0
    boneco(c, CX, CHAO, 1.2, p(t, 0.3, 0.5), AM)
    tcm = B.T("comenta")
    balao(c, "COMENTA AQUI", CX + 230, 830, 34, p(t, tcm - 0.3, 0.4))
    tm = B.T("manda")
    pilula(c, "MANDA PRA QUEM JÁ ESCOLHEU OS NÚMEROS", W / 2, 1520, 28, p(t, tm - 0.3, 0.4))
    txt(c, "@vetor.estrategico", W / 2, 1620, 30, p(t, tm, 0.5) * 0.6, 500, espac=0.02)
    fim = p(t, B.dur - 0.5, 0.5)
    if fim > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), paint(fim, (0, 0, 0)))


CENAS = [cena0, cena1, cena2, cena3, cena4, cena5, cena6, cena7]
