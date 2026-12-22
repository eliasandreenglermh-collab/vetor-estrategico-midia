"""Deixa a narração mais 'viva' antes da animação: encurta pausas longas, acelera levemente (sem mudar o tom)
e deixa a voz um pouco mais grave. Reescreve os tempos das palavras para a animação continuar sincronizada.
Uso: python3 prep_voz.py <narracao.json> <pasta_wavs> <saida_json> <saida_wavs> [tempo=1.07] [pitch=0.95]"""
import json
import os
import subprocess
import sys

import numpy as np
from scipy.io import wavfile

PAUSA_MAX = float(os.environ.get("PAUSA_MAX", 0.32))
PAUSA_NOVA = float(os.environ.get("PAUSA_NOVA", 0.20))


def main(nj, pw, oj, ow, tempo=1.07, pitch=0.95):
    os.makedirs(ow, exist_ok=True)
    narr = json.load(open(nj, encoding="utf-8"))
    for b in narr:
        arq = os.path.join(pw, os.path.basename(b["wav"].replace("\\", "/")))
        sr, x = wavfile.read(arq)
        x = x.astype(np.float32)
        if x.ndim > 1:
            x = x.mean(1)
        if np.abs(x).max() > 2:
            x /= 32768.0
        hop = int(sr * 0.01)
        n = len(x) // hop
        e = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-7
        db = 20 * np.log10(e)
        thr = np.percentile(db, 95) - 38
        sil = db < thr
        # trechos de silêncio longos (não no começo/fim do bloco)
        cortes = []  # (ini_s, fim_s) removidos
        i = 0
        while i < n:
            if sil[i]:
                j = i
                while j < n and sil[j]:
                    j += 1
                dur = (j - i) * 0.01
                if dur > PAUSA_MAX and i > 5 and j < n - 5:
                    meio = (i + j) / 2 * 0.01
                    rem = dur - PAUSA_NOVA
                    cortes.append((meio - rem / 2, meio + rem / 2))
                i = j
            else:
                i += 1
        partes, ult = [], 0
        for a, f in cortes:
            partes.append(x[ult:int(a * sr)]); ult = int(f * sr)
        partes.append(x[ult:])
        y = np.concatenate(partes)

        def mapa(t):
            d = 0.0
            for a, f in cortes:
                if t >= f:
                    d += f - a
                elif t > a:
                    d += t - a
            return (t - d) / tempo
        tmp = os.path.join(ow, "_tmp.wav")
        wavfile.write(tmp, sr, y.astype(np.float32))
        saida = os.path.join(ow, os.path.basename(arq))
        af = (f"rubberband=tempo={tempo}:pitch={pitch}:formant=shifted"
              if (tempo != 1 or pitch != 1) else "anull")  # 1/1 = voz natural, sem processamento
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-af", af, saida], check=True)
        os.remove(tmp)
        sr2, z = wavfile.read(saida)
        b["palavras"] = [[round(mapa(a), 4), round(mapa(f), 4), w] for a, f, w in b["palavras"]]
        b["duracao"] = len(z) / sr2
        b["wav"] = saida
        print(b["bloco"] if "bloco" in b else "", f"{len(x)/sr:.1f}s -> {b['duracao']:.1f}s ({len(cortes)} pausas encurtadas)")
    json.dump(narr, open(oj, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], a[2], a[3], *(float(v) for v in a[4:6]))
