#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Busca e baixa imagens livres (uso comercial liberado) no Pexels ou Pixabay.

Este e o jeito padrao de conseguir a foto de um slide quando nao existe foto
propria do cliente. Sempre baixe pra pasta fotos/ e use o nome do arquivo no
campo "foto" do slide.

USO NA LINHA DE COMANDO
-----------------------
    py -m motor.buscar_imagem "mulher lendo livro"
        -> 4 candidatas do Pexels, so as URLs

    py -m motor.buscar_imagem "mulher lendo livro" 6 --thumbs
        -> 6 candidatas + baixa as miniaturas em fotos/_candidatas/
           (olhe as miniaturas antes de escolher, nao chute pelo texto)

    py -m motor.buscar_imagem "mulher lendo livro" 1 --salvar capa.jpg
        -> baixa a 1a em resolucao cheia como fotos/capa.jpg

    py -m motor.buscar_imagem "gym" 4 --fonte pixabay
        -> troca o banco

FLAGS
    --vertical      pede orientacao retrato (melhor pro 4:5)
    --fonte X       pexels (padrao) ou pixabay
    --thumbs        baixa miniaturas pra conferir visualmente
    --salvar NOME   baixa a 1a candidata em alta como fotos/NOME

USO DENTRO DO PYTHON
--------------------
    from motor.buscar_imagem import buscar, baixar
    res = buscar("comprimidos remedio", 5, vertical=True)
    baixar(res[0]["full"], "remedio.jpg")
"""
import json
import os
import sys
import urllib.parse
import urllib.request

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOTOS = os.path.join(BASE, "fotos")

# Chaves. Vem de variavel de ambiente se existir; senao usa as embutidas
# (Thiago autorizou o uso pela equipe). Pra trocar, exporte PEXELS_KEY.
PEXELS_KEY = os.environ.get(
    "PEXELS_KEY", "UCfPGnnSSfXxCGq7ny6NyuOhSVqQwZYYylOTL9aMEhCYQayHmgttsz5W")
PIXABAY_KEY = os.environ.get(
    "PIXABAY_KEY", "56267310-5781528f088c1655eb2d94d8d")

UA = {"User-Agent": "Mozilla/5.0"}


def _get(url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode())


def busca_pexels(q, n, vertical=False):
    url = "https://api.pexels.com/v1/search?" + urllib.parse.urlencode({
        "query": q, "per_page": n,
        "orientation": "portrait" if vertical else "landscape"})
    data = _get(url, {"Authorization": PEXELS_KEY})
    return [{
        "url": p["src"]["large2x"],
        "full": p["src"]["original"],
        "thumb": p["src"]["small"],
        "alt": p.get("alt", "") or q,
        "credito": "Foto por %s (Pexels)" % p["photographer"],
    } for p in data.get("photos", [])]


def busca_pixabay(q, n, vertical=False):
    url = "https://pixabay.com/api/?" + urllib.parse.urlencode({
        "key": PIXABAY_KEY, "q": q, "per_page": max(n, 3),
        "image_type": "photo", "safesearch": "true",
        "orientation": "vertical" if vertical else "horizontal"})
    data = _get(url)
    return [{
        "url": h["largeImageURL"],
        "full": h["largeImageURL"],
        "thumb": h["previewURL"],
        "alt": h.get("tags", "") or q,
        "credito": "Imagem por %s (Pixabay)" % h["user"],
    } for h in data.get("hits", [])[:n]]


def buscar(q, n=4, fonte="pexels", vertical=False):
    """Devolve a lista de candidatas. Cada item tem url, full, thumb, alt, credito."""
    f = busca_pixabay if fonte == "pixabay" else busca_pexels
    return f(q, n, vertical)


def baixar(url, nome, pasta=None):
    """Baixa uma imagem pra pasta fotos/ e devolve o caminho local."""
    pasta = pasta or FOTOS
    os.makedirs(pasta, exist_ok=True)
    dest = os.path.join(pasta, nome)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as src, open(dest, "wb") as f:
        f.write(src.read())
    return dest


def baixar_thumbs(res, pasta=None):
    """Baixa as miniaturas pra conferir visualmente qual combina antes de usar."""
    pasta = pasta or os.path.join(FOTOS, "_candidatas")
    os.makedirs(pasta, exist_ok=True)
    for i, r in enumerate(res, 1):
        try:
            r["thumb_local"] = baixar(r["thumb"], "cand_%d.jpg" % i, pasta)
        except Exception as e:
            r["thumb_local"] = "(falha: %s)" % e
    return res


def main():
    args = [a for a in sys.argv[1:]]
    if not args:
        print(__doc__)
        sys.exit(1)

    def flag(nome, default=None):
        if nome in args:
            i = args.index(nome)
            v = args[i + 1] if len(args) > i + 1 else default
            del args[i:i + 2]
            return v
        return default

    def switch(nome):
        if nome in args:
            args.remove(nome)
            return True
        return False

    fonte = (flag("--fonte", "pexels") or "pexels").lower()
    salvar = flag("--salvar")
    thumbs = switch("--thumbs")
    vertical = switch("--vertical")

    q = args[0]
    n = int(args[1]) if len(args) > 1 else 4

    try:
        res = buscar(q, n, fonte, vertical)
    except Exception as e:
        print("Erro na busca (%s): %s" % (fonte, e))
        sys.exit(2)

    if not res:
        print('Nenhuma imagem para "%s" em %s.' % (q, fonte))
        return

    if thumbs:
        baixar_thumbs(res)

    print('%d candidata(s) para "%s" via %s:\n' % (len(res), q, fonte))
    for i, r in enumerate(res, 1):
        print("[%d] %s" % (i, r["url"]))
        print("    descricao: %s" % r["alt"])
        if thumbs:
            print("    thumb local p/ conferir: %s" % r["thumb_local"])
        print("    %s\n" % r["credito"])

    if thumbs:
        print("-> Abra as miniaturas em fotos/_candidatas/ e escolha pela imagem,")
        print("   nao pelo texto da descricao.")

    if salvar:
        p = baixar(res[0]["full"], salvar)
        print("-> salvo em: %s" % p)
        print("   use no slide:  \"foto\": \"%s\"" % salvar)


if __name__ == "__main__":
    main()
