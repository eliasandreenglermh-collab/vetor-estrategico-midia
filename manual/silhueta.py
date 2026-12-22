"""Formato SILHUETA (vertical 9:16), aprendido das 18 referências virais (manual/formato_vencedor.md):
fundo preto, chão com reflexo, foco de luz de cima, boneco branco com brilho, UMA cor de destaque (amarelo),
título pequeno + PALAVRA-CHAVE enorme no topo, etiquetas em pílula, número grande que sobe.

Cada roteiro tem seu módulo de cenas (ex.: cenas_mega.py) com CENAS = [f(c, t, B), ...] e POPS = {bloco: [palavras]}.
Uso: python3 silhueta.py <roteiro.md> <pasta> <modulo_cenas> [narracao.json]   (QUADROS=1 para quadros de teste)"""
from __future__ import annotations

import importlib
import json
import math
import os
import subprocess
import sys

import numpy as np
import skia

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explicado as ex  # noqa
from explicado import W, H, FPS, clamp, ease, p, norm, tf  # noqa

CX = 500
CHAO = 1330
AM = (1.0, 0.80, 0.12)      # amarelo de destaque
VM = (1.0, 0.30, 0.30)      # vermelho (só perigo)
BR = (1, 1, 1)


# ---------------------------------------------------------------- base
def paint(a=1.0, rgb=BR, blur=0.0, stroke_w=0.0):
    pt = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*rgb, clamp(a)))
    if stroke_w:
        pt.setStyle(skia.Paint.kStroke_Style); pt.setStrokeWidth(stroke_w)
        pt.setStrokeCap(skia.Paint.kRound_Cap); pt.setStrokeJoin(skia.Paint.kRound_Join)
    if blur:
        pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    return pt


def fundo(c, t):
    c.clear(skia.Color4f(0.035, 0.035, 0.04, 1))
    # foco de luz vindo de cima
    sh = skia.GradientShader.MakeRadial(skia.Point(CX, 300), 900,
                                        [skia.Color4f(1, 1, 1, 0.07), skia.Color4f(1, 1, 1, 0.0)])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    cone = skia.Path(); cone.moveTo(CX - 60, 0); cone.lineTo(CX + 60, 0); cone.lineTo(CX + 260, CHAO); cone.lineTo(CX - 260, CHAO); cone.close()
    sh2 = skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, CHAO)],
                                         [skia.Color4f(1, 1, 1, 0.06), skia.Color4f(1, 1, 1, 0.015)])
    c.drawPath(cone, skia.Paint(AntiAlias=True, Shader=sh2))
    # chão
    c.drawLine(40, CHAO, W - 40, CHAO, paint(0.35, stroke_w=2))
    # leve vinheta embaixo (reflexo some)
    sh3 = skia.GradientShader.MakeLinear([skia.Point(0, CHAO), skia.Point(0, H)],
                                         [skia.Color4f(0, 0, 0, 0), skia.Color4f(0, 0, 0, 0.9)])
    c.drawRect(skia.Rect.MakeXYWH(0, CHAO, W, H - CHAO), skia.Paint(Shader=sh3))


def reflexo(c, desenho):
    """desenha `desenho(c)` espelhado abaixo do chão, apagado"""
    c.save()
    c.translate(0, 2 * CHAO); c.scale(1, -1)
    c.saveLayerAlpha(None, 40)
    desenho(c)
    c.restore(); c.restore()


def brilho(c, desenho, sigma=18, a=0.55):
    pt = skia.Paint(ImageFilter=skia.ImageFilters.Blur(sigma, sigma), Color4f=skia.Color4f(1, 1, 1, a))
    c.saveLayer(None, pt)
    desenho(c)
    c.restore()
    desenho(c)


def txt(c, s, x, y, tam, a=1.0, peso=700, rgb=BR, alinha="c", espac=0.03, glow=0.0):
    if a <= 0:
        return 0
    f = skia.Font(tf(peso), tam)
    larg = sum(f.measureText(ch) for ch in s) + espac * tam * (len(s) - 1)
    x0 = x - larg / 2 if alinha == "c" else (x - larg if alinha == "d" else x)

    def d(cc):
        xx = x0
        for ch in s:
            cc.drawString(ch, xx, y, f, paint(a, rgb))
            xx += f.measureText(ch) + espac * tam
    if glow:
        brilho(c, d, glow, 0.6)
    else:
        d(c)
    return larg


def larg(s, tam, peso=700, espac=0.03):
    f = skia.Font(tf(peso), tam)
    return sum(f.measureText(ch) for ch in s) + espac * tam * (len(s) - 1)


def caber(s, tam, maxw, peso=800, espac=0.03):
    while larg(s, tam, peso, espac) > maxw and tam > 30:
        tam -= 4
    return tam


def pilula(c, s, x, y, tam=30, a=1.0, rgb=BR, cheia=False):
    if a <= 0:
        return
    w = larg(s, tam, 700) + tam * 1.2; h = tam * 1.7
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), h / 2, h / 2)
    if cheia:
        c.drawRRect(r, paint(a, rgb))
        txt(c, s, x, y + tam * 0.36, tam, a, 800, rgb=(0.05, 0.05, 0.05))
    else:
        c.drawRRect(r, paint(a * 0.9, (0.06, 0.06, 0.06)))
        c.drawRRect(r, paint(a, rgb, stroke_w=3))
        txt(c, s, x, y + tam * 0.36, tam, a, 700, rgb=rgb)


def cabeca(c, t, B, pequeno, grande, t_grande=0.0, rgb_grande=BR, y=300):
    """título pequeno + PALAVRA-CHAVE enorme (aparece quando é dita)"""
    s = 1 - p(t, B.dur - 0.3, 0.3)
    txt(c, pequeno, W / 2, y - 95, 40, s * p(t, 0.0, 0.35), 700, espac=0.08)
    k = p(t, t_grande, 0.3)
    if k > 0:
        tam = caber(grande, 132, W - 120, 900)
        esc = 1.0 + 0.18 * (1 - k)
        c.save(); c.translate(W / 2, y + 40); c.scale(esc, esc)
        txt(c, grande, 0, 0, tam, s * k, 900, rgb=rgb_grande, glow=14, espac=0.01)
        c.restore()


def saida(t, B):
    return 1 - p(t, B.dur - 0.3, 0.3)


# ---------------------------------------------------------------- personagens e ícones (silhueta com brilho)
def boneco(c, x, y=CHAO, s=1.0, a=1.0, rgb=BR, refl=True, deitado=False, glow=True):
    """boneco 'pílula' sem rosto; y = chão (pés)"""
    if a <= 0:
        return

    def d(cc):
        cc.save(); cc.translate(x, y); cc.scale(s, s)
        if deitado:
            cc.rotate(-90); cc.translate(-0, -0)
        pt = paint(a, rgb)
        cc.drawCircle(0, -255, 38, pt)
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-52, -205, 104, 135), 46, 46), pt)
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-44, -95, 38, 95), 16, 16), pt)
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(6, -95, 38, 95), 16, 16), pt)
        cc.restore()
    if glow:
        brilho(c, d, 20, 0.5 * a)
    else:
        d(c)
    if refl and not deitado:
        reflexo(c, d)


def balao(c, s, x, y, tam=30, a=1.0, rgb=BR):
    if a <= 0:
        return
    w = max(larg(s, tam) + 50, 90); h = tam * 2.0
    r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - w / 2, y - h / 2, w, h), 18, 18)
    c.drawRRect(r, paint(a * 0.95, (0.07, 0.07, 0.07)))
    c.drawRRect(r, paint(a, rgb, stroke_w=3))
    cauda = skia.Path(); cauda.moveTo(x - 14, y + h / 2 - 1); cauda.lineTo(x - 30, y + h / 2 + 26); cauda.lineTo(x + 6, y + h / 2 - 1)
    c.drawPath(cauda, paint(a, rgb, stroke_w=3))
    txt(c, s, x, y + tam * 0.36, tam, a, 800, rgb=rgb)


def bilhete(c, x, y, s=1.0, a=1.0, rgb=AM):
    if a <= 0:
        return

    def d(cc):
        cc.save(); cc.translate(x, y); cc.scale(s, s); cc.rotate(-8)
        cc.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-110, -65, 220, 130), 10, 10), paint(a, rgb, stroke_w=5))
        for i in range(6):
            cc.drawCircle(-70 + i * 28, -15, 10, paint(a, rgb, stroke_w=3))
        cc.drawLine(-80, 30, 80, 30, paint(a * 0.7, rgb, stroke_w=4))
        cc.restore()
    brilho(c, d, 14, 0.6 * a)


def calendario(c, x, y, s=1.0, a=1.0, num="90", rgb=BR):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-120, -110, 240, 230), 22, 22), paint(a, rgb, stroke_w=5))
    c.drawLine(-120, -50, 120, -50, paint(a, rgb, stroke_w=5))
    for xx in (-60, 60):
        c.drawLine(xx, -130, xx, -90, paint(a, rgb, stroke_w=8))
    txt(c, num, 0, 70, 110, a, 900, rgb=rgb)
    c.restore()


def cama(c, x, y=CHAO, a=1.0):
    if a <= 0:
        return
    pt = paint(a * 0.85, stroke_w=5)
    c.drawLine(x - 230, y - 90, x + 230, y - 90, pt)
    c.drawLine(x - 230, y - 160, x - 230, y, pt)
    c.drawLine(x + 230, y - 110, x + 230, y, pt)
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 215, y - 125, 90, 35), 14, 14), pt)


def predio(c, x, y=CHAO, s=1.0, a=1.0, rgb=BR, rotulo=None):
    if a <= 0:
        return
    c.save(); c.translate(x, y); c.scale(s, s)
    pt = paint(a, rgb, stroke_w=5)
    tri = skia.Path(); tri.moveTo(-150, -260); tri.lineTo(0, -330); tri.lineTo(150, -260); tri.close()
    c.drawPath(tri, pt)
    for k in range(4):
        xx = -105 + k * 70
        c.drawRect(skia.Rect.MakeXYWH(xx - 14, -240, 28, 220), pt)
    c.drawLine(-165, -10, 165, -10, pt); c.drawLine(-150, -255, 150, -255, pt)
    c.restore()
    if rotulo:
        txt(c, rotulo, x, y + 50, 26, a * 0.8, 700, rgb=rgb, espac=0.1)


def contador(valor, t, t0, dur=1.2):
    return valor * ease((t - t0) / dur) if t > t0 else 0.0


def reais(v, casas=0):
    s = f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return "R$ " + s


# ---------------------------------------------------------------- montagem e render
def carregar_cenas(nome):
    return importlib.import_module(nome)


def quadro(blocos_, tg, CENAS):
    surf = skia.Surface(W, H); c = surf.getCanvas()
    fundo(c, tg)
    for B, f in zip(blocos_, CENAS):
        if B.t0 <= tg < B.t0 + B.dur:
            f(c, tg - B.t0, B)
            break
    return surf


def render(blocos_, saida_mp4, CENAS):
    total = sum(B.dur for B in blocos_)
    n = int(total * FPS)
    proc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
                             "-pix_fmt", "yuv420p", saida_mp4 + ".part.mp4"], stdin=subprocess.PIPE)
    for k in range(n):
        img = quadro(blocos_, k / FPS, CENAS).makeImageSnapshot()
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    os.replace(saida_mp4 + ".part.mp4", saida_mp4)
    return total


if __name__ == "__main__":
    rot, pasta, mod = sys.argv[1], sys.argv[2], sys.argv[3]
    nj = sys.argv[4] if len(sys.argv) > 4 else None
    os.makedirs(pasta, exist_ok=True)
    M = carregar_cenas(mod)
    bl = ex.montar(rot, nj)
    if os.environ.get("QUADROS"):
        fr = [float(x) for x in os.environ.get("FR", "0.45,0.9").split(",")]
        for B in bl:
            for f in fr:
                quadro(bl, B.t0 + B.dur * f, M.CENAS).makeImageSnapshot().save(f"{pasta}/q{B.i}_{int(f*100)}.png")
        print("quadros ok", round(sum(B.dur for B in bl), 1))
    else:
        print("video", render(bl, f"{pasta}/video_mudo.mp4", M.CENAS))
