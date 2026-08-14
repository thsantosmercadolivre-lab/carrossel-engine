# -*- coding: utf-8 -*-
"""
TEMPLATE — copie este arquivo pra criar um carrossel novo.

    cp carrosseis/_template.py carrosseis/meu-tema.py

Depois troque: paleta, perfil, fotos e os blocos.
As regras completas estao em CLAUDE.md. O resumo:

  tratamentos: "caixa" (capa/frase-chave) | "ouro" (numero, data)
               "branco" (headline, aceita [[destaque]]) | "sub" (apoio)
  corpo minimo 42. se nao coube, corte palavra, nao diminua a fonte.
  alterna foto / fundo liso. o fecho e sempre liso.
  maximo 6 slides.

Roda:   py carrosseis/meu-tema.py
Saida:  saida/meu-tema/slide-N.png
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motor import engine as E                      # noqa: E402
from motor.engine import b                         # noqa: E402
from motor.paletas import NAVY_OURO                # noqa: E402


NOME = "meu-tema"                                  # vira a pasta em saida/

E.usar_paleta(NAVY_OURO)                           # ver motor/paletas.py
E.usar_perfil("Nome do Cliente", "@arroba",
              avatar="marca/avatar-anna.png", box=(100, 439, 187, 526))
E.usar_fotos("fotos")


SLIDES = [
 # ---- 1: capa. caixa cheia, a frase que faz parar o scroll.
 {"foto": "anna-retrato.png", "foco": (0.50, 0.50, 1.00, 0.50), "base": 112,
  "blocos": [
    b("Primeira linha", "caixa", tam=58, caps=True, lh=1.30, depois=10),
    b("da capa aqui.", "caixa", tam=58, caps=True, lh=1.30),
 ]},

 # ---- 2: desenvolvimento. sem foto, com o fio a esquerda.
 {"foto": None, "base": 0, "regua": True, "recuo": 8,
  "blocos": [
    b("O gancho\nem duas linhas.", "ouro", tam=58, lh=1.16, depois=30),
    b("A linha de apoio que explica o gancho sem enrolar.",
      "sub", tam=44, peso=500, lh=1.34, depois=26),
    b("A virada, dita curta.", "branco", tam=46, peso=600, lh=1.34),
 ]},

 # ---- 3: a frase-chave sobre foto.
 {"foto": "anna-templo.jpeg", "foco": (0.50, 0.50, 1.00, 0.50), "base": 112,
  "blocos": [
    b("A frase que\nsegura o [[carrossel]]\ninteiro.", "branco",
      tam=54, caps=True, lh=1.34, depois=30),
    b("Quem disse, se for citacao.", "sub", tam=42, peso=500, lh=1.30, ital=True),
 ]},

 # ---- 4: fecho e CTA. sem foto.
 {"foto": None, "base": 0,
  "blocos": [
    b("O CTA aqui,\nem caixa alta.", "branco", tam=58, caps=True, lh=1.36, depois=44),
    b("A promessa do CTA, sem prometer resultado.",
      "ouro", tam=46, peso=700, lh=1.30, depois=32),
    b("Fonte: quem publicou, ano.", "sub", tam=42, peso=500, lh=1.28),
 ]},
]


if __name__ == "__main__":
    E.gerar(SLIDES, os.path.join("saida", NOME))
