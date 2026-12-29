# -*- coding: utf-8 -*-
"""Specs visuais do lote 09-13/01 (formato curto: 4 blocos, final em loop)."""
import glob, re
import icones_jan  # noqa: F401
from cenas_auto import CX, BRANCO, AMARELO, VERMELHO, PRETO
from lote_spec import BG, _tam_num, _ic

R = {}
for f in sorted(glob.glob("/home/claude/lote/lote2/*.md")):
    slug = re.sub(r"^\d{4}-\d{2}-\d{2}[a-z]-por-que-", "", f.split("/")[-1])[:-3]
    corpo = open(f, encoding="utf-8").read().split("---", 2)[2]
    bl = []
    for m in re.finditer(r"\[([^\]]+)\]\s*([^|\n]+)\|\s*([^\n]+)\n([^\n]+)", corpo):
        bl.append((m.group(1).strip(), m.group(2).strip(), m.group(3).strip(), m.group(4).strip()))
    R[slug] = bl

VIS = {
 "codigo-barras": ("CÓDIGO DE", "BARRAS", ["etiqueta:789...", "recibo:789/790/GS1 BRASIL", "x"], ["sete", "sete", "fabricado"], "por"),
 "cartao-16": ("SEU CARTÃO", "TEM 16", ["cartao", "banco", "check"], ["dezesseis", "quatro", "matematica"], "por"),
 "elevador-espelho": ("ESPELHO NO", "ELEVADOR", ["janela", "relogio", "cerebro"], ["espelho", "lento", "espelho"], "por"),
 "fatura-fecha": ("ATÉ 40 DIAS", "PRA PAGAR", ["calendario:40/DIAS", "recibo:FATURA/FECHA/VENCE", "cartao"], ["quarenta", "fecha", "logo"], "por"),
 "ir-5-mil": ("ISENTO", "DO IR?", ["moedas", "recibo:NÃO PAGA/≠/NÃO DECLARA", "lupa"], ["cinco", "declaracao", "trinta"], "por"),
 "material-890": ("MATERIAL", "ESCOLAR", ["sacola", "lupa", "calendario:JAN/2027"], ["oitocentos", "procon", "janeiro"], "por"),
 "bic-furo": ("A TAMPA", "DA CANETA", ["lupa", "cruz", "check"], ["furinho", "furo", "mil"], "por"),
 "pix-noite": ("PIX", "À NOITE", ["celular:PIX", "banco", "relogio"], ["mil", "golpes", "dez"], "por"),
 "altura-olhos": ("NA ALTURA", "DOS OLHOS", ["sacola", "etiqueta:LUGAR VIP", "seta_desce"], ["altura", "ali", "pagam"], "por"),
 "iof-exterior": ("COMPRA", "DE FORA", ["cartao", "porcento:3,5%", "caixa"], ["tres", "iof", "cem"], "por"),
 "centavo": ("A MOEDA DE", "1 CENTAVO", ["moedas", "x", "check"], ["centavo", "caro", "valendo"], "por"),
 "janela-aviao": ("JANELA", "DO AVIÃO", ["aviao", "x", "check"], ["redonda", "cinquenta", "curva"], "por"),
 "preco-ancora": ("DE R$ 199", "POR R$ 99", ["etiqueta:DE R$ 199", "cerebro", "sacola"], ["noventa", "primeiro", "pergunta"], "por"),
 "lupa-rotulo": ("A LUPA", "PRETA", ["lupa", "recibo:ALTO EM/AÇÚCAR/SÓDIO", "check"], ["lupa", "anvisa", "comparar"], "por"),
 "impressora": ("A TINTA", "CARA", ["caixa", "etiqueta:ISCA", "moedas"], ["cartucho", "impressora", "tinta"], "por"),
 "nota-200": ("A NOTA", "DE R$ 200", ["moedas", "check", "calendario:2020/NOTA"], ["lobo", "pesquisa", "duzentos"], "por"),
 "cerveja-marrom": ("GARRAFA", "MARROM", ["sol", "x", "check"], ["marrom", "luz", "vidro"], "por"),
 "jeans-bolsinho": ("O BOLSINHO", "DO JEANS", ["camiseta", "relogio", "check"], ["minusculo", "relogio", "sumiu"], "serve"),
 "caixa-impulso": ("NA FILA", "DO CAIXA", ["chocolate", "fila", "moedas"], ["chocolate", "fila", "cinco"], "por"),
 "tomada-3-pinos": ("TOMADA", "DE 3 PINOS", ["raio", "calendario:2011/LEI", "check"], ["tres", "padrao", "terceiro"], "por"),
 "pneu-preto": ("O PNEU", "É PRETO", ["carro", "engrenagem", "check"], ["brancos", "carbono", "resistente"], "por"),
 "qwerty": ("SEU TECLADO", "QWERTY", ["celular:QWERTY", "engrenagem", "x"], ["teclado", "maquinas", "sumiu"], "por"),
 "garrafa-pet": ("O FUNDO", "DA GARRAFA", ["etiqueta:5 PÉS", "seta_sobe", "check"], ["cinco", "gas", "pezinhos"], "por"),
 "queijo-buracos": ("QUEIJO", "SUÍÇO", ["prato", "lixo_ar", "check"], ["buracos", "gas", "feno"], "por"),
 "tenis-furo": ("O FURO", "DO TÊNIS", ["etiqueta:+1 FURO", "check", "check"], ["furo", "travar", "escorregar"], "serve"),
}


def spec_for(slug):
    bl = R[slug]
    l1, l2, ic0, g, gq = VIS[slug]
    ics = [_ic(x) for x in ic0]
    ic = [x[0] for x in ics]; kw = [x[1] for x in ics]
    B = []
    big0 = bl[0][2]
    from explicado import norm
    w0 = norm(bl[0][3].split()[0])[:4]
    B.append({"tipo": "numero", "bg": BG[0], "gatilho": w0, "numero": big0, "tam_num": _tam_num(big0), "ny": 560,
              "icone": ic[0], "ikw": kw[0], "ix": CX + 230, "iy": 1080, "is": 0.8,
              "titulo": [[(l1, BRANCO)], [(l2, AMARELO)]],
              "etiquetas": [(gq, "POR QUÊ?", BRANCO, CX + 200, 1330)],
              "expr": [(g[0], "susto"), (gq, "duvida")], "bracos_em": [(g[0], "cabeca")],
              "px": CX - 270, "treme": [g[0]], "chaves": [g[0]]})
    t, rot, big, txt = bl[1]
    B.append({"tipo": "objeto", "bg": BG[1], "gatilho": norm(txt.split()[0])[:4], "icone": ic[1], "ikw": kw[1], "tam_etq": min(62, int(980 / max(len(big), 1))),
              "titulo": [[(rot.upper(), BRANCO)]], "ix": CX + 170, "iy": 790, "is": 1.25,
              "etiquetas": [(g[1], big, AMARELO, CX + 150, 1160)],
              "expr": [(g[1], "esperto")], "bracos_em": [(g[1], "aponta")], "px": CX - 340, "ps": 0.85, "chaves": [g[1]]})
    t, rot, big, txt = bl[2]
    B.append({"tipo": "objeto", "bg": BG[3], "gatilho": norm(txt.split()[0])[:4], "icone": ic[2], "ikw": kw[2], "tam_etq": min(72, int(1000 / max(len(big), 1))),
              "titulo": [[(rot.upper(), BRANCO)]], "ix": CX + 170, "iy": 790, "is": 1.25,
              "etiquetas": [(g[2], big, VERMELHO, CX + 150, 1180)],
              "expr": [(g[2], "bravo")], "bracos_em": [(g[2], "aponta")],
              "px": CX - 340, "ps": 0.85, "treme": [g[2]], "chaves": [g[2]]})
    B.append({"tipo": "fechamento", "bg": BG[4], "gatilho": "segue", "icone": "segue",
              "titulo": [[("SEGUE O VETOR", BRANCO)]], "ix": CX + 120, "iy": 760, "is": 1.0,
              "etiquetas": [("vetor", "TODO DIA UM", AMARELO, CX + 170, 1060),
                            ("vetor", "NOVO POR QUÊ?", BRANCO, CX + 170, 1190)],
              "expr": [("segue", "feliz")], "bracos_em": [("segue", "aponta")], "px": CX - 340, "ps": 0.85,
              "chaves": ["segue", "vetor"]})
    return {"fundo": (0.12, 0.1, 0.2), "blocos": B}


def checar():
    from explicado import norm
    from cenas_auto import ICONES
    ruins = []
    for slug, bl in R.items():
        if len(bl) != 4:
            ruins.append((slug, "blocos", len(bl))); continue
        l1, l2, ic, g, gq = VIS[slug]
        for x in ic:
            if x.split(":")[0] not in ICONES:
                ruins.append((slug, "icone", x))
        pal = [[norm(w) for w in b[3].split()] for b in bl]
        for i, w in enumerate(g):
            if not any(p.startswith(w) for p in pal[i]):
                ruins.append((slug, i, w))
        if not any(p.startswith(gq) for p in pal[0]):
            ruins.append((slug, "q", gq))
        for w in ("segue", "vetor"):
            if not any(p.startswith(w) for p in pal[3]):
                ruins.append((slug, 3, w))
    return ruins, len(R)


if __name__ == "__main__":
    print(checar())
