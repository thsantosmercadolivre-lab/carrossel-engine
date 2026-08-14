# -*- coding: utf-8 -*-
"""
DEPRESSAO POS-PARTO — modelo noticia.

Parte de um dado: 26,3% das brasileiras apresentam sintomas de depressao no
periodo de 6 a 18 meses depois do parto. Por ser carrossel de dado, segue o
modelo noticia (paleta MARROM_TAN) e credita a fonte no ultimo slide.

FONTE DO DADO
-------------
  Theme Filha MM et al. "Factors associated with postpartum depressive
  symptomatology in Brazil: The Birth in Brazil National Research Study,
  2011/2012". Journal of Affective Disorders, abr/2016.
  Estudo Nascer no Brasil, Fiocruz/ENSP. 23.894 mulheres ouvidas de 6 a 18
  meses apos o parto, rastreio pela Escala de Edimburgo (EPDS).

  - prevalencia geral de sintomas depressivos: 26,3%
  - 6 a 9 meses: 25,7%   |   9 a 12 meses: 27,1%   (sem diferenca relevante)
  - referencia OMS para paises de baixa renda: 19,8%
  - fatores associados no estudo: renda baixa, gravidez nao planejada,
    experiencia negativa de parto, violencia por parceiro intimo, uso de
    alcool, ser solteira

ATENCAO AO RIGOR: o estudo mede SINTOMAS depressivos por rastreio, nao
diagnostico clinico fechado. A copia dos slides internos diz "sintomas",
so a capa usa a forma curta, do mesmo jeito que a propria Fiocruz titulou.

SEM FOTO: as fotos dos bancos de imagem nao puderam ser baixadas nesta
maquina (Pexels e Pixabay bloqueados na saida de rede). O carrossel roda
inteiro em fundo liso. Pra colocar foto depois, baixe pra fotos/ e troque
o "foto": None dos slides 1 e 3 pelo nome do arquivo, somando "foco" e
"base" como nos exemplos.

Roda:   py carrosseis/depressao-pos-parto.py
Saida:  saida/depressao-pos-parto/slide-N.png   (1080x1350)
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from motor import engine as E                      # noqa: E402
from motor.engine import b                         # noqa: E402
from motor.paletas import MARROM_TAN               # noqa: E402


NOME = "depressao-pos-parto"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

E.usar_paleta(MARROM_TAN)
E.usar_perfil("Anna Maoli", "@annamaoli",
              avatar="marca/avatar-anna.png", box=(100, 439, 187, 526))
E.usar_fotos("fotos")


def com_foto(nome, foco, base, blocos, **extra):
    """Monta o slide com a foto, ou cai pro fundo liso se ela ainda nao existe.

    Existe por causa do bloqueio de rede descrito no cabecalho: sem os bancos
    de imagem, o carrossel precisa rodar mesmo sem foto nenhuma. Assim que o
    arquivo aparecer em fotos/, o mesmo script passa a renderizar com foto,
    sem editar uma linha.
    """
    if os.path.isfile(os.path.join(RAIZ, "fotos", nome)):
        return {"foto": nome, "foco": foco, "base": base,
                "blocos": blocos, **extra}
    return {"foto": None, "base": 0, "blocos": blocos, **extra}


SLIDES = [
 # ---- 1: capa. o numero na frente, em caixa cheia.
 # alvo 0.36 joga o rosto pra cima e abre a metade de baixo pro texto.
 com_foto("mae-noite.png", (0.50, 0.42, 1.04, 0.36), 108, [
    b("26% das mulheres", "caixa", tam=58, caps=True, lh=1.30, depois=10),
    b("após o parto têm", "caixa", tam=58, caps=True, lh=1.30, depois=10),
    b("depressão,", "caixa", tam=58, caps=True, lh=1.30, depois=10),
    b("saiba o porquê.", "caixa", tam=58, caps=True, lh=1.30),
 ], veu=0.12),

 # ---- 2: o numero aberto. o fio segura o bloco.
 {"foto": None, "base": 0, "regua": True, "recuo": 8,
  "blocos": [
    b("1 em cada 4 mães.", "ouro", tam=58, lh=1.16, depois=30),
    b("A Fiocruz ouviu 23.894 brasileiras entre 6 e 18 meses depois do parto.",
      "sub", tam=44, peso=500, lh=1.34, depois=26),
    b("26,3% tinham sintomas de depressão. A OMS estimava 19,8%.",
      "branco", tam=46, peso=600, lh=1.34),
 ]},

 # ---- 3: o porque. o slide que responde a capa.
 # bloco alto: alvo 0.28 sobe o ponto de interesse pra sobrar altura embaixo.
 com_foto("mae-quarto.png", (0.50, 0.44, 1.12, 0.28), 112, [
    b("NÃO É FALTA DE AMOR.", "branco",
      tam=54, caps=True, lh=1.34, depois=30),
    b("POR TRÁS APARECEM\n[[RENDA BAIXA]], GRAVIDEZ\nNÃO PLANEJADA, PARTO\nTRAUMÁTICO E VIOLÊNCIA\nDO PARCEIRO.", "branco",
      tam=54, caps=True, lh=1.34),
 ], veu=0.12),

 # ---- 4: a leitura do dado. desmonta o "vai passar".
 {"foto": None, "base": 0,
  "blocos": [
    b("Não é fase.", "ouro", tam=56, peso=800, lh=1.20, depois=26),
    b("A tristeza dos primeiros dias vai embora sozinha. Isso aqui não vai.",
      "sub", tam=44, peso=500, lh=1.34, depois=28),
    b("No 6º mês eram 25,7%. No 12º, 27,1%. Um ano depois, o mesmo peso.",
      "branco", tam=46, peso=600, lh=1.34, depois=30),
    b("Pergunte como ela está.",
      "caixa", tam=46, caps=True, lh=1.26),
 ]},

 # ---- 5: fecho e a FONTE. a fonte nunca fica de fora.
 {"foto": None, "base": 0,
  "blocos": [
    b("Manda esse post\npra quem acabou", "branco", tam=58, caps=True, lh=1.36, depois=6),
    b("de ter um filho.", "branco", tam=58, caps=True, lh=1.36, depois=40),
    b("Ninguém devia descobrir isso sozinha, de madrugada, achando que é defeito.",
      "ouro", tam=46, peso=700, lh=1.30, depois=30),
    b("Fonte: estudo Nascer no Brasil, Fiocruz/ENSP, 23.894 mulheres.",
      "sub", tam=42, peso=500, lh=1.28, depois=8),
    b("Journal of Affective Disorders, 2016. Comparação: estimativa da OMS para países de baixa renda.",
      "sub", tam=42, peso=500, lh=1.28),
 ]},
]


if __name__ == "__main__":
    E.gerar(SLIDES, os.path.join("saida", NOME))
