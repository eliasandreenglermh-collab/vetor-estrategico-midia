"""Monta o vídeo SILHUETA v2: animação + voz (já preparada por prep_voz.py) + efeitos por ação + trilha dinâmica
(sobe ao longo do vídeo, some antes das revelações e volta com batida grave).
Uso: python3 silhueta_final2.py <roteiro.md> <pasta> <narracao_prep.json> <modulo_cenas>"""
import importlib
import json
import os
import subprocess
import sys

import numpy as np
from scipy.io import wavfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import silhueta as sh  # noqa
import musica_rauls as mr  # noqa
import sfx as s  # noqa
import explicado as ex  # noqa

SR = s.SR
SFX = "/home/claude/anim/ifood/sfx/"
GANHO = {"abertura": 1.5, "alerta": 1.5, "frase": 0.5, "numero": 1.0, "encerramento": 1.0, "lista": 0.0}


def carregar(arq):
    sr, x = wavfile.read(arq)
    x = x.astype(np.float32)
    if np.abs(x).max() > 2:
        x = x / 32768.0
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    if sr != SR:
        idx = np.arange(0, len(x), sr / SR).astype(int)
        x = x[idx[idx < len(x)]]
    return x


def ganho_db(tipo):
    base = tipo.split()[0]
    g = GANHO.get(base, -0.5)
    if "+forte" in tipo:
        g += 1.5
    elif "+calmo" in tipo:
        g -= 2.0
    return g * 1.3


def poe(buf, x, t, g_db, n):
    j = int(max(0, t) * SR)
    if j >= n:
        return
    L = min(len(x), n - j)
    buf[j:j + L] += x[:L] * (10 ** (g_db / 20))


def main(rot, pasta, nj, mod):
    M = importlib.import_module(mod)
    narr = json.load(open(nj, encoding="utf-8"))
    bl = sh.montar(rot, nj)
    total = sum(B.dur for B in bl)
    os.makedirs(pasta, exist_ok=True)
    mudo = f"{pasta}/video_mudo.mp4"
    if not os.path.exists(mudo):
        sh.render_paralelo(rot, nj, mod, bl, mudo)
    n = int((total + 1) * SR)
    voz = np.zeros((n, 2), np.float32); fx = np.zeros((n, 2), np.float32)
    tipos = [b["tipo"] for b in ex.blocos(rot)]
    revs = []
    for B, nb in zip(bl, narr):
        x = carregar(nb["wav"]) * (10 ** (ganho_db(tipos[B.i]) / 20))
        poe(voz, x, B.t0 + 0.15, 0, n)
        if B.i > 0:
            poe(fx, carregar(SFX + "whoosh.wav"), B.t0 - 0.12, -19, n)
        for w, nome, g in getattr(M, "SONS", {}).get(B.i, []):
            poe(fx, carregar(SFX + nome + ".wav"), B.t0 + B.T(w) - 0.04, g, n)
        # tique suave em cada troca de legenda (textura de ritmo)
        for gr in sh.grupos_legenda(B):
            poe(fx, carregar(SFX + "tique.wav"), B.t0 + gr[0][0], -33, n)
        rv = getattr(M, "REVELA", {}).get(B.i)
        if rv:
            tr = B.t0 + B.T(rv)
            revs.append(tr)
            poe(fx, carregar(SFX + "riser.wav"), tr - 1.6, -20, n)
            hit = mr.kick808(48, 1.2)
            poe(fx, np.stack([hit, hit], 1), tr, -9, n)
            poe(fx, carregar(SFX + "impacto.wav"), tr, -16, n)
    d = total + 1
    mus = mr.emocao(d, ("A", "F", "C", "G")) * 0.6 + mr.tensao(d, coracao=True, pulso=True) * 0.45
    mus = mus / (np.abs(mus).max() + 1e-9)
    tt = np.arange(len(mus)) / SR
    env = 0.75 + 0.35 * np.clip(tt / total, 0, 1)            # intensidade sobe
    for tr in revs:                                            # some antes da revelação e volta
        env *= 1 - 0.85 * np.clip(1 - np.abs(tt - (tr - 0.35)) / 0.45, 0, 1)
    mus = mr.fade(mus * env, 0.6, 2.0) * 0.8
    vb, sb, mb = f"{pasta}/v.wav", f"{pasta}/s.wav", f"{pasta}/m.wav"
    wavfile.write(vb, SR, voz); wavfile.write(sb, SR, fx); wavfile.write(mb, SR, np.stack([mus, mus], 1).astype(np.float32))
    filt = ("[0:a]highpass=f=80,arnndn=m=/home/claude/models/sh.rnnn:mix=0.8,afftdn=nr=6:nf=-55:tn=1,"
            "agate=threshold=0.012:ratio=3:attack=5:release=150:range=0.06,"
            "bass=g=2:f=160,equalizer=f=3000:t=q:w=1.5:g=1,"
            "acompressor=threshold=-18dB:ratio=1.8:attack=15:release=250[vz];"
            "[2:a]volume=0.16[mus];[vz]asplit[v1][v2];[mus][v2]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=400[musd];"
            "[1:a]volume=0.85[fx];"
            f"[v1][fx][musd]amix=inputs=3:normalize=0:duration=first,atrim=0:{total:.2f},loudnorm=I=-14:TP=-1.2:LRA=11[a]")
    mix = f"{pasta}/mix.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", vb, "-i", sb, "-i", mb, "-filter_complex", filt, "-map", "[a]",
                    "-ar", str(SR), mix], check=True)
    final = f"{pasta}/final.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mudo, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", final], check=True)
    for f in (vb, sb, mb):
        os.remove(f)
    print("ok", final, round(total, 1))


if __name__ == "__main__":
    main(*sys.argv[1:5])
