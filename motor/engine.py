# -*- coding: utf-8 -*-
"""
MOTOR DE CARROSSEIS — 1080x1350 (4:5), pronto pra Instagram.

Este arquivo e o motor generico extraido dos scripts que geraram os carrosseis
da Anna Maoli (gerar_mind_day.py / gerar_mind_day2.py / gerar_vyvanse.py).
A matematica de render e a mesma, medida pixel a pixel contra a referencia:

  1. um veu leve e uniforme sobre a foto inteira, de cima a baixo
  2. uma rampa vertical curta que fecha quase solida atras do texto
  3. nenhuma vinheta lateral. o degrade e so vertical.

O que mudou: paleta, perfil, pasta de fotos e ancoragem da sombra agora sao
configuraveis, entao o mesmo motor serve qualquer cliente.

Uso tipico (ver carrosseis/exemplo_*.py):

    from motor import engine as E
    from motor.paletas import NAVY_OURO

    E.usar_paleta(NAVY_OURO)
    E.usar_perfil("Anna Maoli", "@annamaoli", avatar="marca/avatar.png")
    E.usar_fotos("fotos")
    E.gerar(SLIDES, "saida/meu-carrossel")

TRATAMENTOS DE TEXTO (o campo "e" de cada bloco):
    caixa    -> caixa cheia na cor de destaque, texto na cor escura, caixa alta
    ouro     -> texto na cor de destaque, sem caixa
    branco   -> texto branco; aceita [[trecho]] virando caixa de destaque
    sub      -> linha de apoio, menor, branco suave
"""
import os

from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

# ----------------------------------------------------------------- FORMATO
W, H = 1080, 1350
MARGIN = 84
BADGE_H = 58

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ------------------------------------------------------------------ FONTES
F_VAR = os.path.join(BASE, "fontes", "Montserrat[wght].ttf")
F_VAR_IT = os.path.join(BASE, "fontes", "Montserrat-Italic[wght].ttf")

# ------------------------------------------------------------------ PALETA
# Valores default = paleta HLG (navy + dourado). Troque com usar_paleta().
NAVY = (27, 19, 66)             # base da rampa e cor do texto dentro da caixa
NAVY_FUNDO = (22, 16, 54)       # topo do degrade dos slides sem foto
OURO = (231, 204, 131)          # caixa de destaque e texto de realce
OURO_CLARO = (246, 238, 180)
OURO_ESCURO = (169, 125, 85)
BRANCO = (255, 255, 255)
BRANCO_SUAVE = (226, 222, 236)

# ------------------------------------------------------------------ SOMBRA
VEU_BASE = 0.07                 # veu constante sobre a foto toda
SOMBRA_MAX = 0.74               # quase solido embaixo, foto ainda aparece atras
SOMBRA_BLUR = 30                # borra a mascara, mata qualquer emenda
SOMBRA_INI = 0.455              # inicio da rampa, em fracao da altura
SOMBRA_FIM = 0.675              # fim da rampa

# deslocamento da rampa em relacao ao topo do bloco de texto, usado pela
# ancoragem automatica. medido do layout de referencia.
SOMBRA_ANTES = 0.084
SOMBRA_DEPOIS = 0.136

# ------------------------------------------------------------------ PERFIL
PERFIL_NOME = ""
PERFIL_ARROBA = ""
AVATAR_SRC = None               # caminho de imagem; None => circulo com inicial
AVATAR_BOX = None               # (x0,y0,x1,y1) pra recortar o rosto da imagem

# ------------------------------------------------------------------- FOTOS
FOTOS = os.path.join(BASE, "fotos")


# =====================================================================
#  CONFIGURACAO
# =====================================================================
def usar_paleta(p):
    """Aplica uma paleta (dict de motor.paletas ou dict proprio)."""
    g = globals()
    for k, v in p.items():
        if k.upper() in g:
            g[k.upper()] = tuple(v)


def usar_perfil(nome, arroba, avatar=None, box=None):
    """Define o badge que aparece em cima do texto em todo slide."""
    global PERFIL_NOME, PERFIL_ARROBA, AVATAR_SRC, AVATAR_BOX
    PERFIL_NOME, PERFIL_ARROBA = nome, arroba
    AVATAR_SRC = _abs(avatar) if avatar else None
    AVATAR_BOX = box
    _av.clear()


def usar_fotos(pasta):
    """Define a pasta onde o motor procura as fotos dos slides."""
    global FOTOS
    FOTOS = _abs(pasta)


def usar_sombra(**kw):
    """Ajuste fino da sombra: veu, maximo, blur, antes, depois."""
    g = globals()
    mapa = {"veu": "VEU_BASE", "max": "SOMBRA_MAX", "blur": "SOMBRA_BLUR",
            "antes": "SOMBRA_ANTES", "depois": "SOMBRA_DEPOIS",
            "ini": "SOMBRA_INI", "fim": "SOMBRA_FIM"}
    for k, v in kw.items():
        g[mapa[k]] = v


def _abs(p):
    return p if os.path.isabs(p) else os.path.join(BASE, p)


def FT(n):
    """Resolve o nome de uma foto dentro da pasta configurada."""
    return n if os.path.isabs(n) else os.path.join(FOTOS, n)


def font(size, peso=700, italico=False):
    f = ImageFont.truetype(F_VAR_IT if italico else F_VAR, size)
    try:
        f.set_variation_by_axes([peso])
    except Exception:
        pass
    return f


def b(t, e, tam=46, caps=False, peso=700, lh=1.16, depois=26, ital=False):
    """Monta um bloco de texto. `e` e o tratamento: caixa|ouro|branco|sub."""
    return {"t": t, "e": e, "tam": tam, "caps": caps, "peso": peso,
            "lh": lh, "depois": depois, "ital": ital}


# =====================================================================
#  TEXTO
# =====================================================================
def tokens(texto):
    """Quebra o texto em palavras, marcando os trechos entre [[ ]]."""
    blocos = []
    for bloco in texto.split("\n"):
        out, marcado = [], False
        partes = bloco.replace("[[", "\x01").replace("]]", "\x01").split("\x01")
        for i, pedaco in enumerate(partes):
            palavras = pedaco.split()
            colado = (i > 0 and out and partes[i - 1]
                      and not partes[i - 1][-1].isspace()
                      and pedaco and not pedaco[0].isspace())
            if palavras and colado:
                out[-1] = (out[-1][0] + palavras[0], out[-1][1])
                palavras = palavras[1:]
            for p in palavras:
                out.append((p, marcado))
            marcado = not marcado
        blocos.append(out)
    return blocos


def wrap_tokens(d, texto, fnt, maxw):
    linhas = []
    esp = d.textlength(" ", font=fnt)
    for bloco in tokens(texto):
        if not bloco:
            linhas.append([])
            continue
        atual, larg = [], 0.0
        for pal, mk in bloco:
            w = d.textlength(pal, font=fnt)
            add = w if not atual else esp + w
            if larg + add <= maxw or not atual:
                atual.append((pal, mk))
                larg += add
            else:
                linhas.append(atual)
                atual, larg = [(pal, mk)], w
        if atual:
            linhas.append(atual)
    return linhas


def altura_linha(fnt, fator=1.0):
    a, dsc = fnt.getmetrics()
    return int((a + dsc) * fator)


def largura_linha(d, linha, fnt):
    esp = d.textlength(" ", font=fnt)
    return sum(d.textlength(p, font=fnt) for p, _ in linha) + esp * (len(linha) - 1)


def desenha(d, x, y, linha, fnt, estilo):
    """A caixa usa as metricas da fonte, entao acento e cedilha ficam dentro."""
    esp = d.textlength(" ", font=fnt)
    asc, dsc = fnt.getmetrics()
    topo, base = y, y + asc + dsc

    if estilo == "caixa":
        larg = largura_linha(d, linha, fnt)
        d.rectangle([x - 16, topo, x + larg + 16, base], fill=OURO)
        for p, _ in linha:
            d.text((x, y), p, font=fnt, fill=NAVY)
            x += d.textlength(p, font=fnt) + esp
        return

    cor = {"ouro": OURO, "branco": BRANCO, "sub": BRANCO_SUAVE}[estilo]
    i = 0
    while i < len(linha):
        if linha[i][1]:                       # trecho marcado vira caixa cheia
            j, larg = i, 0.0
            while j < len(linha) and linha[j][1]:
                larg += d.textlength(linha[j][0], font=fnt) + (esp if j > i else 0)
                j += 1
            d.rectangle([x - 14, topo, x + larg + 14, base], fill=OURO)
            for k in range(i, j):
                d.text((x, y), linha[k][0], font=fnt, fill=NAVY)
                x += d.textlength(linha[k][0], font=fnt) + esp
            i = j
        else:
            d.text((x, y), linha[i][0], font=fnt, fill=cor)
            x += d.textlength(linha[i][0], font=fnt) + esp
            i += 1


# =====================================================================
#  FUNDOS
# =====================================================================
def fundo_liso():
    """Slide sem foto: degrade vertical da cor de fundo + vinheta suave."""
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = (y / H) ** 0.9
        d.line([(0, y), (W, y)],
               fill=tuple(int(NAVY_FUNDO[i] + (NAVY[i] - NAVY_FUNDO[i]) * t)
                          for i in range(3)))
    vin = Image.new("L", (W, H), 255)
    ImageDraw.Draw(vin).rectangle([80, 80, W - 80, H - 80], fill=0)
    vin = vin.filter(ImageFilter.GaussianBlur(100))
    return Image.composite(ImageEnhance.Brightness(img).enhance(0.86), img, vin)


def enquadrar(caminho, foco):
    """foco = (cx, cy, zoom, alvo). cx/cy 0..1, zoom 1.0 = altura inteira."""
    cx, cy, zoom, alvo = foco
    src = Image.open(caminho).convert("RGB")
    jh = src.height / zoom
    jw = jh * (W / H)
    if jw > src.width:
        jw = src.width
        jh = jw * (H / W)
    x0 = min(max(0, src.width * cx - jw / 2), src.width - jw)
    y0 = min(max(0, src.height * cy - jh * alvo), src.height - jh)
    return src.crop((int(x0), int(y0), int(x0 + jw), int(y0 + jh))) \
              .resize((W, H), Image.LANCZOS)


def fundo_foto(caminho, foco, ini, fim):
    img = ImageEnhance.Color(enquadrar(caminho, foco)).enhance(0.90)

    y0, y1 = H * ini, H * fim
    # mascara montada pequena e ampliada: sai lisa por natureza, sem banda
    peq = Image.new("L", (8, 180))
    d = ImageDraw.Draw(peq)
    for my in range(180):
        y = (my + 0.5) * H / 180
        u = 0.0 if y <= y0 else (1.0 if y >= y1 else (y - y0) / (y1 - y0))
        t = u * u * (3 - 2 * u)          # smoothstep, e o que bate com a medida
        a = VEU_BASE + (SOMBRA_MAX - VEU_BASE) * t
        d.line([(0, my), (8, my)], fill=int(max(0, min(255, 255 * a))))

    over = peq.resize((W, H), Image.BICUBIC) \
              .filter(ImageFilter.GaussianBlur(SOMBRA_BLUR))
    return Image.composite(fundo_liso(), img, over)


# =====================================================================
#  ELEMENTOS
# =====================================================================
_av = {}


def avatar(tam):
    if tam not in _av:
        if AVATAR_SRC and os.path.exists(AVATAR_SRC):
            face = Image.open(AVATAR_SRC).convert("RGB")
            if AVATAR_BOX:
                face = face.crop(AVATAR_BOX)
            face = face.resize((tam, tam), Image.LANCZOS)
        else:
            # sem avatar: disco na cor de destaque com a inicial do perfil
            face = Image.new("RGB", (tam, tam), OURO_ESCURO)
            dd = ImageDraw.Draw(face)
            ini = (PERFIL_NOME or "?")[0].upper()
            f = font(int(tam * 0.55), 800)
            wl = dd.textlength(ini, font=f)
            dd.text(((tam - wl) / 2, tam * 0.16), ini, font=f, fill=BRANCO)
        m = Image.new("L", (tam * 4, tam * 4), 0)
        ImageDraw.Draw(m).ellipse([0, 0, tam * 4 - 1, tam * 4 - 1], fill=255)
        _av[tam] = (face, m.resize((tam, tam), Image.LANCZOS))
    return _av[tam]


def badge(img, d, y):
    face, m = avatar(BADGE_H)
    img.paste(face, (MARGIN, y), m)
    d.ellipse([MARGIN - 2, y - 2, MARGIN + BADGE_H + 1, y + BADGE_H + 1],
              outline=OURO, width=2)
    tx = MARGIN + BADGE_H + 16
    d.text((tx, y + 8), PERFIL_NOME, font=font(23, 700), fill=BRANCO)
    d.text((tx, y + 34), PERFIL_ARROBA, font=font(21, 500), fill=OURO)
    return BADGE_H


def regua(d, y0, y1):
    """Fio vertical na cor de destaque, a esquerda do bloco."""
    d.rectangle([MARGIN - 26, y0, MARGIN - 21, y1], fill=OURO)


def elipse_mao(d, x, y, larg, alt):
    """Elipse desenhada a mao, pra circular uma palavra."""
    for i, (dx, dy, w) in enumerate([(0, 0, 4), (3, -2, 3), (-2, 3, 2)]):
        d.ellipse([x - 22 + dx, y - 10 + dy, x + larg + 22 + dx, y + alt + 10 + dy],
                  outline=OURO_CLARO if i == 0 else OURO, width=w)


# =====================================================================
#  MONTAGEM
# =====================================================================
def preparar(d, slide, maxw):
    """Quebra todos os blocos e devolve as linhas com fonte e estilo."""
    linhas = []
    for bl in slide["blocos"]:
        txt = bl["t"].upper() if bl.get("caps") else bl["t"]
        f = font(bl.get("tam", 46), bl.get("peso", 700), bl.get("ital", False))
        for ln in wrap_tokens(d, txt, f, maxw):
            linhas.append({"ln": ln, "f": f, "e": bl["e"],
                           "lh": altura_linha(f, bl.get("lh", 1.16))})
        linhas.append({"ln": None, "lh": bl.get("depois", 26)})
    while linhas and linhas[-1]["ln"] is None:
        linhas.pop()
    return linhas


def altura(linhas):
    return sum(l["lh"] for l in linhas)


def ancorar(slide):
    """Calcula onde a sombra comeca e fecha, a partir do topo do bloco.

    Sem isso a rampa fica fixa e o texto pode cair fora dela quando o bloco
    muda de altura. Com isso, a sombra segue o texto.
    """
    if not slide.get("foto"):
        return None
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    maxw = W - MARGIN * 2 - slide.get("recuo", 0)
    alt = BADGE_H + 34 + altura(preparar(d, slide, maxw))
    topo = (H - slide.get("base", 120) - alt) / H
    antes = slide.get("antes", SOMBRA_ANTES)
    slide["ini"] = round(topo - antes, 3)
    slide["fim"] = round(topo + SOMBRA_DEPOIS, 3)
    return topo, alt


def montar(slide, destino, idx):
    global VEU_BASE
    maxw = W - MARGIN * 2 - slide.get("recuo", 0)
    regua_d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    linhas = preparar(regua_d, slide, maxw)
    alt = BADGE_H + 34 + altura(linhas)

    y = H - slide.get("base", 120) - alt
    if slide.get("foto"):
        veu = VEU_BASE
        VEU_BASE = slide.get("veu", veu)          # print de noticia pede mais veu
        img = fundo_foto(FT(slide["foto"]), slide["foco"],
                         slide.get("ini", SOMBRA_INI),
                         slide.get("fim", SOMBRA_FIM))
        VEU_BASE = veu
    else:
        img = fundo_liso()
        y = max(150, (H - alt) // 2)
    d = ImageDraw.Draw(img)

    y += badge(img, d, y) + 34
    topo_texto = y

    for l in linhas:
        if l["ln"] is None:
            y += l["lh"]
            continue
        desenha(d, MARGIN + slide.get("recuo", 0), y, l["ln"], l["f"], l["e"])
        if l.get("circular"):
            elipse_mao(d, MARGIN, y, largura_linha(d, l["ln"], l["f"]),
                       altura_linha(l["f"], 1.0))
        y += l["lh"]

    if slide.get("regua"):
        regua(d, topo_texto + 6, y - 20)

    caminho = os.path.join(destino, "slide-%d.png" % idx)
    img.save(caminho, quality=95)
    return caminho


def gerar(slides, destino, verbose=True):
    """Renderiza a lista de slides. Devolve os caminhos gerados."""
    destino = _abs(destino)
    os.makedirs(destino, exist_ok=True)
    saidas = []
    for i, sl in enumerate(slides, 1):
        if sl.get("foto") and not os.path.exists(FT(sl["foto"])):
            print("!! foto nao encontrada:", FT(sl["foto"]))
            continue
        r = ancorar(sl)
        if r and verbose:
            print("slide %d  bloco em %.3f  altura %d  sombra %.3f -> %.3f"
                  % (i, r[0], r[1], sl["ini"], sl["fim"]))
        saidas.append(montar(sl, destino, i))
    if verbose:
        print("\nok, %d slides em: %s" % (len(saidas), destino))
    return saidas
