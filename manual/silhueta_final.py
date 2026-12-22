"""Monta o vídeo EXPLICADO: animação sincronizada com a narração + voz + pops discretos + trilha suave original.
Uso: python3 silhueta_final.py <roteiro.md> <pasta> <narracao.json> <pasta_wavs> <modulo_cenas>"""
import json
import os
import subprocess
import sys

import numpy as np
from scipy.io import wavfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explicado as ex  # noqa
import silhueta as sh  # noqa
import importlib
import musica_rauls as mr  # noqa
import sfx as s  # noqa

SR = s.SR
SFX = "/home/claude/anim/ifood/sfx/"
POPS = {0: ["ana", "ligacao", "banco"], 1: ["nome", "cpf", "compra", "acredita"], 2: ["cinco", "nao", "coracao"],
        3: ["risco", "agora", "confere"], 4: ["transfira", "laranja"], 5: ["picado", "dificil"],
        6: ["propria", "pix", "devolve"], 7: ["um", "dois", "tres", "linha"], 8: ["conteste", "quatro", "manda"]}


def carregar(arq):
    sr, x = wavfile.read(arq)
    x = x.astype(np.float32)
    if x.dtype != np.float32 or np.abs(x).max() > 2:
        x = x / 32768.0
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    if sr != SR:
        idx = np.arange(0, len(x), sr / SR).astype(int)
        x = x[idx[idx < len(x)]]
    return x


GANHO = {"abertura": 1.5, "pergunta": 1.0, "alerta": 1.5, "frase": 0.5, "numero": 1.0, "encerramento": 1.0}


def ganho_db(tipo):
    """mesma lógica do motor (montagem.parametros_voz) com clone_intensidade 1.3: blocos fortes mais altos,
    calmos mais baixos (quase sussurro)."""
    base = tipo.split()[0]
    g = GANHO.get(base, -1.0)
    if "+forte" in tipo:
        g += 1.5
    elif "+calmo" in tipo:
        g -= 2.0
    return g * 1.3


def main(rot, pasta, nj, wavs, mod):
    M = importlib.import_module(mod)
    POPS = M.POPS
    narr = json.load(open(nj, encoding="utf-8"))
    bl = ex.montar(rot, nj)
    total = sum(B.dur for B in bl)
    os.makedirs(pasta, exist_ok=True)
    mudo = f"{pasta}/video_mudo.mp4"
    if not os.path.exists(mudo):
        sh.render(bl, mudo, M.CENAS)
    n = int((total + 1) * SR)
    voz = np.zeros((n, 2), np.float32); fx = np.zeros((n, 2), np.float32)
    tipos = [b["tipo"] for b in ex.blocos(rot)]
    for B, nb in zip(bl, narr):
        x = carregar(os.path.join(wavs, os.path.basename(nb["wav"].replace("\\", "/")))) * (10 ** (ganho_db(tipos[B.i]) / 20))
        i = int((B.t0 + 0.15) * SR); voz[i:i + len(x)] += x[:n - i]
        cues = [(0.0, "whoosh_curto", -20)] + [(B.T(w) - 0.05, "pop", -19) for w in POPS.get(B.i, [])]
        for tc, nome, g in cues:
            y = carregar(SFX + nome + ".wav") * (10 ** (g / 20))
            j = int((B.t0 + max(0, tc)) * SR); L = min(len(y), n - j)
            fx[j:j + L] += y[:L]
    d = total + 1
    mus = mr.emocao(d, ("A", "F", "C", "G")) * 0.7 + mr.tensao(d, coracao=False, pulso=True) * 0.35
    mus = mr.fade(mus, 1.0, 2.0)
    mus = mus / (np.abs(mus).max() + 1e-9) * 0.8
    vb, sb, mb = f"{pasta}/v.wav", f"{pasta}/s.wav", f"{pasta}/m.wav"
    wavfile.write(vb, SR, voz); wavfile.write(sb, SR, fx); wavfile.write(mb, SR, np.stack([mus, mus], 1).astype(np.float32))
    filt = ("[0:a]rubberband=pitch=0.95:formant=shifted,afftdn=nr=10:nf=-40,highpass=f=70,acompressor=threshold=-20dB:ratio=2:attack=10:release=200[vz];"
            "[2:a]volume=0.11[mus];[vz]asplit[v1][v2];[mus][v2]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=500[musd];"
            "[1:a]volume=0.7[fx];"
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
    main(*sys.argv[1:6])
