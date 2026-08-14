# -*- coding: utf-8 -*-
"""
CARROSSEL PADRAO — referencia: referencia/carrossel-padrao/

Este e o modelo pra carrossel normal: conteudo, lancamento, autoridade.
Fotos do proprio cliente, paleta da marca, 5 slides alternando foto e fundo liso.

Roda:   py carrosseis/exemplo_padrao.py
Saida:  saida/exemplo-padrao/slide-N.png   (1080x1350)

ANATOMIA DE UM SLIDE
--------------------
{
  "foto":  "arquivo.png" ou None      None = fundo liso, texto centralizado
  "foco":  (cx, cy, zoom, alvo)       enquadramento. so quando tem foto.
                                       cx/cy 0..1 = ponto de interesse
                                       zoom 1.0 = altura inteira da foto
                                       alvo 0..1 = onde o cy cai na vertical
  "base":  112                        respiro do rodape, em px
  "regua": True                       fio vertical na cor de destaque
  "recuo": 8                          desloca o texto pra direita do fio
  "veu":   0.30                       forca o veu (print de noticia pede mais)
  "antes": 0.12                       sobe o inicio da rampa da sombra
  "blocos": [ b(...), b(...) ]
}

b(texto, tratamento, tam=, caps=, peso=, lh=, depois=, ital=)
  tratamento: "caixa" | "ouro" | "branco" | "sub"
  [[trecho]] dentro de um bloco "branco" vira caixa de destaque
  \n forca quebra de linha
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motor import engine as E                      # noqa: E402
from motor.engine import b                         # noqa: E402
from motor.paletas import NAVY_OURO                # noqa: E402


E.usar_paleta(NAVY_OURO)
E.usar_perfil("Anna Maoli", "@annamaoli",
              avatar="marca/avatar-anna.png", box=(100, 439, 187, 526))
E.usar_fotos("fotos")


SLIDES = [
 # ---- 1: capa. caixa cheia, o slide que faz parar o scroll.
 {"foto": "anna-retrato.png", "foco": (0.50, 0.50, 1.00, 0.50), "base": 112,
  "blocos": [
    b("Existem segredos", "caixa", tam=60, caps=True, lh=1.30, depois=10),
    b("sobre a sua mente", "caixa", tam=60, caps=True, lh=1.30, depois=10),
    b("que você nem imagina", "caixa", tam=60, caps=True, lh=1.30, depois=10),
    b("que existem.", "caixa", tam=60, caps=True, lh=1.30),
 ]},

 # ---- 2: texto de destaque sem caixa, com o fio a esquerda.
 # zoom 1.00: altura inteira da foto, o cenario aparece por completo.
 {"foto": "anna-templo.jpeg", "foco": (0.50, 0.50, 1.00, 0.50), "base": 118,
  "regua": True, "recuo": 8,
  "blocos": [
    b("A mente humana\né complexa.", "ouro", tam=58, lh=1.16, depois=30),
    b("Atravessei oceanos atrás de respostas que fossem além do óbvio.",
      "sub", tam=44, peso=500, lh=1.34, depois=26),
    b("Existe muito mais em nós do que aprendemos a acessar.",
      "branco", tam=46, peso=600, lh=1.34),
 ]},

 # ---- 3: sem foto. fundo liso, branco em caixa alta, trecho destacado.
 {"foto": None, "base": 0,
  "blocos": [
    b("Em um único dia,\nvou te mostrar o que\n[[ninguém te conta]]\nsobre a sua mente.",
      "branco", tam=54, caps=True, lh=1.34, depois=42),
    b("Não será uma aula.", "sub", tam=44, peso=500, lh=1.28, depois=8),
    b("Será uma experiência.", "ouro", tam=48, peso=700, lh=1.28, depois=34),
    b("Compreender, experimentar e acessar o que palavras não ensinam.",
      "sub", tam=44, peso=500, lh=1.34),
 ]},

 # ---- 4: o convite. destaque grande + caixa + dados do evento.
 {"foto": "anna-evento.png", "foco": (0.52, 0.30, 1.00, 0.26), "base": 104,
  "blocos": [
    b("MIND DAY", "ouro", tam=82, peso=800, lh=1.10, depois=14),
    b("Destrave a sua mente", "caixa", tam=48, caps=True, lh=1.26, depois=32),
    b("O poder que sua mente tem e você desconhece.",
      "sub", tam=44, peso=500, lh=1.32, depois=28),
    b("29 de agosto", "ouro", tam=50, caps=True, peso=800, lh=1.20, depois=28),
    b("Entre para a lista. As vagas são limitadas, e existe uma razão.",
      "branco", tam=42, peso=500, lh=1.34, depois=28),
    b("“Quando o discípulo está pronto, o mestre aparece.”",
      "ouro", tam=36, peso=500, lh=1.32, ital=True),
 ]},

 # ---- 5: fecho com CTA. sem foto, mesma estetica do slide 3.
 {"foto": None, "base": 0,
  "blocos": [
    b("Comenta [[MIND]]\naqui embaixo", "branco", tam=62, caps=True, lh=1.36, depois=44),
    b("E eu te envio no direct tudo que você precisa saber.",
      "sub", tam=44, peso=500, lh=1.34, depois=32),
    b("As vagas são limitadas.", "ouro", tam=46, peso=700, lh=1.28),
 ]},
]


if __name__ == "__main__":
    E.gerar(SLIDES, "saida/exemplo-padrao")
