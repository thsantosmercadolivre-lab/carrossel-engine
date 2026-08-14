# -*- coding: utf-8 -*-
"""
CARROSSEL DE NOTICIA — referencia: referencia/carrossel-noticia/

Modelo pra carrossel que parte de uma reportagem, dado ou estatistica.
Muda em relacao ao padrao:

  1. paleta terrosa (marrom + tan), que aguenta print de materia sem estourar
  2. as fotos sao recortes das imagens da reportagem, cortadas FORA da manchete
     (manchete dentro da foto briga com o texto do slide)
  3. corpo minimo 42. nada de letra pequena em cima de foto ruidosa.
  4. a fonte do dado aparece no ultimo slide, sempre

Roda:   py carrosseis/exemplo_noticia.py
Saida:  saida/exemplo-noticia/slide-N.png   (1080x1350)

DE ONDE VEM A FOTO
------------------
  a) recorte da propria materia (print/playwright), cortado sem o texto
  b) banco de imagem, quando a materia nao tem foto usavel:
        py -m motor.buscar_imagem "comprimidos remedio" 5 --vertical --thumbs
        py -m motor.buscar_imagem "comprimidos remedio" 1 --vertical --salvar remedio.jpg
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motor import engine as E                      # noqa: E402
from motor.engine import b                         # noqa: E402
from motor.paletas import MARROM_TAN               # noqa: E402


E.usar_paleta(MARROM_TAN)
E.usar_perfil("Anna Maoli", "@annamaoli",
              avatar="marca/avatar-anna.png", box=(100, 439, 187, 526))
E.usar_fotos("fotos")


SLIDES = [
 # ---- 1: capa. o dado que faz parar, em caixa cheia sobre o produto.
 {"foto": "remedio-caixa.png", "foco": (0.50, 0.42, 1.02, 0.40), "base": 108,
  "blocos": [
    b("O Brasil é o", "caixa", tam=58, caps=True, lh=1.30, depois=10),
    b("2º país que mais", "caixa", tam=58, caps=True, lh=1.30, depois=10),
    b("consome o remédio", "caixa", tam=58, caps=True, lh=1.30, depois=10),
    b("do foco no mundo.", "caixa", tam=58, caps=True, lh=1.30),
 ]},

 # ---- 2: o numero. sem foto: a capa ja carregou a imagem, e repetir aqui so
 # achataria o carrossel. o fio segura o bloco.
 {"foto": None, "base": 0, "regua": True, "recuo": 8,
  "blocos": [
    b("5,8 toneladas\nem um ano.", "ouro", tam=58, lh=1.16, depois=30),
    b("Foi o que o Brasil consumiu de lisdexanfetamina, o Venvanse, em 2023.",
      "sub", tam=44, peso=500, lh=1.34, depois=26),
    b("E o genérico chegou em 2024, mais barato e mais fácil de conseguir.",
      "branco", tam=46, peso=600, lh=1.34),
 ]},

 # ---- 3: a citacao que vira a chave, sobre o recorte da reportagem.
 {"foto": "foto-receitas.png", "foco": (0.56, 0.72, 1.28, 0.45), "base": 112,
  "blocos": [
    b("Não estamos diante\nde uma epidemia\nde TDAH.", "branco",
      tam=54, caps=True, lh=1.34, depois=30),
    b("E sim de uma epidemia de\n[[sofrimento não escutado]].", "branco",
      tam=54, caps=True, lh=1.34, depois=34),
    b("Dra. Ana Beatriz Barbosa Silva, psiquiatra",
      "sub", tam=42, peso=500, lh=1.30, ital=True),
 ]},

 # ---- 4: a leitura do especialista sobre o dado.
 {"foto": "foto-comprimidos.png", "foco": (0.42, 0.50, 1.00, 0.50), "base": 104,
  "blocos": [
    b("O remédio tem lugar.", "ouro", tam=56, peso=800, lh=1.20, depois=26),
    b("O que ele não faz é escutar o que está por trás do sintoma.",
      "sub", tam=44, peso=500, lh=1.34, depois=28),
    b("Pressa, excesso e uma vida sem pausa também tiram o foco.",
      "branco", tam=46, peso=600, lh=1.34, depois=30),
    b("Antes de medicar, vale escutar.", "caixa", tam=46, caps=True, lh=1.26),
 ]},

 # ---- 5: fecho, CTA e a FONTE do dado. a fonte nunca fica de fora.
 {"foto": None, "base": 0,
  "blocos": [
    b("Salva esse post\ne manda pra quem", "branco", tam=58, caps=True, lh=1.36, depois=6),
    b("vive dizendo que\nnão consegue focar.", "branco", tam=58, caps=True, lh=1.36, depois=44),
    b("Antes de virar diagnóstico, cansaço é recado.",
      "ouro", tam=46, peso=700, lh=1.30, depois=32),
    b("Fonte: IQVIA, 2023.", "sub", tam=42, peso=500, lh=1.28),
 ]},
]


if __name__ == "__main__":
    E.gerar(SLIDES, "saida/exemplo-noticia")
