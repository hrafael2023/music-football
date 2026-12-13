#!/usr/bin/env python3
"""Gera disco/<slug>/index.html para cada disco da lista DISCOS do index.html.

Cada página só leva a prévia (título, gravadora, código, ano e capa) para quem compartilha o link
e redireciona para a ficha do disco na home (#<slug>). Rode de novo ao incluir ou mudar discos:
    python3 scripts/paginas.py
"""
import html, re, shutil, unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://hrafael2023.github.io/music-football/"
NOME = "Discografia do Futebol Brasileiro"

def slug(t):
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", t))

def campo(linha, k):
    m = re.search(rf'\b{k}:\s*(?:"((?:[^"\\]|\\.)*)"|\'((?:[^\'\\]|\\.)*)\'|null)', linha)
    return (m.group(1) if m.group(1) is not None else m.group(2)) if m and (m.group(1) or m.group(2)) else None

src = (RAIZ / "index.html").read_text(encoding="utf-8")
bloco = src[src.index("const DISCOS = ["):src.index("];", src.index("const DISCOS = ["))]
saida = RAIZ / "disco"
shutil.rmtree(saida, ignore_errors=True)
n = 0
for linha in bloco.splitlines():
    if "img:" not in linha:
        continue
    d = {k: campo(linha, k) for k in ("img", "nome", "titulo", "ano", "fmt", "grav", "cod")}
    s = slug(d["cod"] or f'{d["nome"]} {d["titulo"]}')
    tit = f'{d["titulo"]} — {d["nome"]}'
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
<meta property="og:image" content="{SITE}covers/{d['img']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}#{s}">
<meta http-equiv="refresh" content="0; url=../../#{s}">
<script>location.replace("../../#{s}");</script>
</head>
<body><p><a href="../../#{s}">{e(tit)}</a></p></body>
</html>
""", encoding="utf-8")
    n += 1
print(f"{n} páginas em disco/")
