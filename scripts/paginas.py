#!/usr/bin/env python3
"""Gera disco/<slug>/index.html para cada disco da lista DISCOS do index.html, e as imagens de
compartilhamento (og/<slug>.jpg, 1200x630, e og/site.jpg para a home).

Cada página só leva a prévia (título, gravadora, código, ano e imagem) para quem compartilha o link
e redireciona para a ficha do disco na home (#<slug>). Rode de novo ao incluir ou mudar discos:
    python3 scripts/paginas.py
As imagens precisam do Pillow (pip install pillow); usam a Avenir Next do macOS e, sem ela, a Helvetica.
"""
import html, re, shutil, unicodedata
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://hrafael2023.github.io/music-football/"
NOME = "Discografia do Futebol Brasileiro"
NOME_EN = "Brazilian Football Discography"

def slug(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", t))

def campo(linha, k):
    m = re.search(rf'\b{k}:\s*(?:"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\'|null)', linha)
    return (m.group(1) if m.group(1) is not None else m.group(2)) if m and (m.group(1) or m.group(2)) else None

def jogadores(linha):
    m = re.search(r'jogadores:\s*\[(.*?)\]', linha)
    return re.findall(r'"([^"]+)"', m.group(1)) if m else [campo(linha, "nome")]

def junta(l):
    return l[0] if len(l) == 1 else ", ".join(l[:-1]) + " & " + l[-1]

# ---------- imagens de compartilhamento ----------
W, H = 1200, 630
TILE, INK, INK2, MUTED, ACCENT, LINE = "#f3f4f1", "#16201e", "#3a4542", "#6d7673", "#0e6b4f", "#e2e5e1"
AVENIR = "/System/Library/Fonts/Avenir Next.ttc"
def fonte(peso, tam):
    idx = {"bold": 2, "medium": 5, "regular": 7}[peso]
    try: return ImageFont.truetype(AVENIR, tam, index=idx)
    except OSError: return ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", tam, index=1 if peso == "bold" else 0)

def quebra(dr, txt, f, larg, maxl):
    linhas, atual = [], ""
    for p in txt.split():
        t = (atual + " " + p).strip()
        if dr.textlength(t, font=f) <= larg: atual = t
        else: linhas.append(atual); atual = p
    linhas.append(atual)
    if len(linhas) > maxl:
        linhas = linhas[:maxl]
        while dr.textlength(linhas[-1] + "…", font=f) > larg: linhas[-1] = linhas[-1].rsplit(" ", 1)[0]
        linhas[-1] = linhas[-1].rstrip(",;:-–— ") + "…"
    return linhas

def capa_com_sombra(fundo, arq, x, y, lado):
    im = Image.open(RAIZ / "covers" / arq).convert("RGB"); im.thumbnail((lado, lado), Image.LANCZOS)
    px, py = x + (lado - im.width) // 2, y + (lado - im.height) // 2
    sombra = Image.new("L", fundo.size, 0)
    ImageDraw.Draw(sombra).rectangle((px, py + 14, px + im.width, py + im.height + 14), fill=70)
    sombra = sombra.filter(ImageFilter.GaussianBlur(18))
    fundo.paste(Image.new("RGB", fundo.size, "#000000"), (0, 0), sombra)
    fundo.paste(im, (px, py))

def og_disco(d, nomes, destino):
    img = Image.new("RGB", (W, H), TILE); dr = ImageDraw.Draw(img)
    capa_com_sombra(img, d["img"], 60, 60, 510)
    x, larg = 630, W - 630 - 60
    dr.text((x, 78), "DISCOGRAFIA DO FUTEBOL BRASILEIRO", font=fonte("bold", 19), fill=ACCENT)
    quem = junta(nomes) if len(nomes) <= 3 else f"{', '.join(nomes[:2])} & mais {len(nomes) - 2} jogadores"
    fj = fonte("bold", 54 if len(quem) <= 22 else 44)
    y = 128
    for l in quebra(dr, quem, fj, larg, 2):
        dr.text((x, y), l, font=fj, fill=INK); y += int(fj.size * 1.18)
    y += 14
    ft = fonte("medium", 30)
    for l in quebra(dr, d["titulo"], ft, larg, 5 if y < 260 else 4):
        dr.text((x, y), l, font=ft, fill=INK2); y += 42
    fmt = (d["fmt"] or "").replace('"', "”")
    meta = " · ".join(v for v in (d["grav"], d["cod"], d["ano"] or "ano desconhecido", fmt) if v)
    dr.line((x, 512, W - 60, 512), fill=LINE, width=2)
    fm = fonte("regular", 22)
    dr.text((x, 530), quebra(dr, meta, fm, larg, 1)[0], font=fm, fill=MUTED)
    img.save(destino, quality=86, optimize=True)

def og_site(capas, total, destino, en=False):
    img = Image.new("RGB", (W, H), TILE); dr = ImageDraw.Draw(img)
    lado, gap, x0, y0 = 160, 18, 640, 54
    for i, arq in enumerate(capas[:9]):
        im = Image.open(RAIZ / "covers" / arq).convert("RGB"); im = im.resize((lado, lado), Image.LANCZOS) if abs(im.width - im.height) < 8 else (im.thumbnail((lado, lado)) or im)
        cx, cy = x0 + (i % 3) * (lado + gap), y0 + (i // 3) * (lado + gap)
        img.paste(im, (cx + (lado - im.width) // 2, cy + (lado - im.height) // 2))
    x = 60
    rot, l1, l2, sub, nd = (("7” AND 12” RECORDS", "Brazilian Football", "Discography",
        "Recordings by players, songs they wrote and albums in which artists celebrate their idols.", "records") if en else
        ("DISCOS DE 7” E 12”", "Discografia do", "Futebol Brasileiro",
        "Gravações de jogadores, faixas compostas por eles e álbuns em que artistas celebram seus ídolos.", "discos"))
    dr.text((x, 120), rot, font=fonte("bold", 19), fill=ACCENT)
    fj = fonte("bold", 62)
    dr.text((x, 160), l1, font=fj, fill=INK); dr.text((x, 236), l2, font=fj, fill=INK)
    ft = fonte("medium", 26); y = 342
    for l in quebra(dr, sub, ft, 520, 3):
        dr.text((x, y), l, font=ft, fill=INK2); y += 38
    dr.text((x, 520), f"{total} {nd}", font=fonte("regular", 22), fill=MUTED)
    img.save(destino, quality=86, optimize=True)

src = (RAIZ / "index.html").read_text(encoding="utf-8")
bloco = src[src.index("const DISCOS = ["):src.index("];", src.index("const DISCOS = ["))]
saida = RAIZ / "disco"
shutil.rmtree(saida, ignore_errors=True)
saida_en = RAIZ / "en" / "disco"
shutil.rmtree(saida_en, ignore_errors=True)
pasta_og = RAIZ / "og"
shutil.rmtree(pasta_og, ignore_errors=True); pasta_og.mkdir()
n, capas = 0, []
for linha in bloco.splitlines():
    if "img:" not in linha:
        continue
    d = {k: campo(linha, k) for k in ("img", "nome", "titulo", "ano", "fmt", "grav", "cod")}
    nomes = jogadores(linha); d["nome"] = junta(nomes)
    s = slug(d["cod"] or f'{d["nome"]} {d["titulo"]}')
    tit = f'{d["titulo"]} — {d["nome"] if len(nomes) <= 3 else nomes[0] + " e outros " + str(len(nomes) - 1) + " jogadores"}'
    desc = " · ".join(x for x in (d["grav"], d["cod"], d["ano"]) if x) or NOME
    e = lambda x: html.escape(x, quote=True)
    (saida / s).mkdir(parents=True)
    (saida / s / "index.html").write_text(f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tit)} · {NOME}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="music.album">
<meta property="og:site_name" content="{NOME}">
<meta property="og:title" content="{e(tit)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}disco/{s}/">
<meta property="og:image" content="{SITE}og/{s}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(tit)}">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}#{s}">
<meta http-equiv="refresh" content="0; url=../../#{s}">
<script>location.replace("../../#{s}");</script>
</head>
<body><p><a href="../../#{s}">{e(tit)}</a></p></body>
</html>
""", encoding="utf-8")
    # a mesma página em inglês (en/disco/<slug>/), que leva à ficha na home em inglês
    tit_en = f'{d["titulo"]} — {d["nome"] if len(nomes) <= 3 else nomes[0] + " and " + str(len(nomes) - 1) + " other players"}'
    desc_en = " · ".join(x for x in (d["grav"], d["cod"], d["ano"]) if x) or NOME_EN
    (saida_en / s).mkdir(parents=True)
    (saida_en / s / "index.html").write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(tit_en)} · {NOME_EN}</title>
<meta name="description" content="{e(desc_en)}">
<meta property="og:type" content="music.album">
<meta property="og:site_name" content="{NOME_EN}">
<meta property="og:title" content="{e(tit_en)}">
<meta property="og:description" content="{e(desc_en)}">
<meta property="og:url" content="{SITE}en/disco/{s}/">
<meta property="og:image" content="{SITE}og/{s}.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(tit_en)}">
<meta property="og:locale" content="en_US">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}en/#{s}">
<meta http-equiv="refresh" content="0; url=../../#{s}">
<script>location.replace("../../#{s}");</script>
</head>
<body><p><a href="../../#{s}">{e(tit_en)}</a></p></body>
</html>
""", encoding="utf-8")
    og_disco(d, nomes, pasta_og / f"{s}.jpg")
    if "extra:" not in linha and len(capas) < 9: capas.append(d["img"])
    n += 1
og_site(capas, n, pasta_og / "site.jpg")
og_site(capas, n, pasta_og / "site-en.jpg", en=True)
print(f"{n} páginas em disco/ e em en/disco/, {n + 2} imagens em og/")
