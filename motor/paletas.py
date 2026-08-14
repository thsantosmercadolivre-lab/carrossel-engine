# -*- coding: utf-8 -*-
"""
Paletas do motor.

Cada paleta e um dict com 6 cores. O motor le assim:

  navy         base da rampa da sombra E cor do texto dentro da caixa cheia
  navy_fundo   topo do degrade nos slides sem foto
  ouro         cor de destaque: caixa cheia, fio, realce
  ouro_claro   brilho alto (elipse a mao)
  ouro_escuro  sombra do destaque / fundo do avatar sem foto
  branco_suave cor das linhas de apoio ("sub")

Os nomes ficaram do primeiro cliente. Leia como escuro / destaque.
Pra criar paleta nova: copie uma das de baixo e troque os RGB.
"""

# HLG / Anna Maoli — navy + dourado. Amostrada do PDF da marca.
NAVY_OURO = {
    "navy":         (27, 19, 66),
    "navy_fundo":   (22, 16, 54),
    "ouro":         (231, 204, 131),
    "ouro_claro":   (246, 238, 180),
    "ouro_escuro":  (169, 125, 85),
    "branco_suave": (226, 222, 236),
}

# Marrom + tan. Usada no carrossel de noticia (Vyvanse). Terrosa, seria,
# funciona bem com print de reportagem e foto de produto.
MARROM_TAN = {
    "navy":         (74, 49, 30),
    "navy_fundo":   (52, 32, 17),
    "ouro":         (206, 168, 122),
    "ouro_claro":   (228, 200, 166),
    "ouro_escuro":  (163, 115, 72),
    "branco_suave": (242, 236, 228),
}

# Preto + branco puro. Neutra, serve qualquer marca sem cor definida.
PRETO_BRANCO = {
    "navy":         (14, 14, 14),
    "navy_fundo":   (0, 0, 0),
    "ouro":         (255, 255, 255),
    "ouro_claro":   (255, 255, 255),
    "ouro_escuro":  (70, 70, 70),
    "branco_suave": (214, 214, 214),
}

# Verde escuro + verde claro. Saude, bem-estar, nutricao.
VERDE = {
    "navy":         (18, 46, 38),
    "navy_fundo":   (11, 32, 26),
    "ouro":         (168, 214, 176),
    "ouro_claro":   (206, 235, 210),
    "ouro_escuro":  (86, 130, 100),
    "branco_suave": (226, 238, 230),
}

# Vinho + rose. Estetica, moda, beleza.
VINHO = {
    "navy":         (58, 20, 32),
    "navy_fundo":   (40, 13, 22),
    "ouro":         (226, 175, 172),
    "ouro_claro":   (243, 213, 210),
    "ouro_escuro":  (150, 90, 88),
    "branco_suave": (243, 232, 231),
}

TODAS = {
    "navy_ouro": NAVY_OURO,
    "marrom_tan": MARROM_TAN,
    "preto_branco": PRETO_BRANCO,
    "verde": VERDE,
    "vinho": VINHO,
}
