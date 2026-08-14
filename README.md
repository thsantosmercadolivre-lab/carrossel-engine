# Carrosséis — motor de geração

Gera carrosséis 1080x1350 (4:5) em PNG, prontos pro Instagram.
Foto tratada com véu e sombra, texto por cima, badge do perfil.

Feito pra rodar no **Claude Code no navegador**: abra este repo, peça o
carrossel em português, o agente lê o `CLAUDE.md` e monta.

![referência](referencia/carrossel-noticia/slide-1.png)

---

## Instalar

```bash
pip install -r requirements.txt
```

Só precisa de Pillow. Python 3.9+.

## Testar

```bash
py carrosseis/exemplo_padrao.py
py carrosseis/exemplo_noticia.py
```

Os PNGs saem em `saida/`. Eles reproduzem `referencia/` byte a byte — se
divergirem, o motor quebrou.

## Criar um carrossel

```bash
cp carrosseis/_template.py carrosseis/meu-tema.py
# edita o arquivo
py carrosseis/meu-tema.py
```

## Buscar foto na internet

```bash
py -m motor.buscar_imagem "mulher lendo livro" 6 --vertical --thumbs
py -m motor.buscar_imagem "mulher lendo livro" 1 --vertical --salvar capa.jpg
```

Pexels e Pixabay, uso comercial liberado. Chaves já embutidas.
Olhe as miniaturas em `fotos/_candidatas/` antes de escolher.

---

## Estrutura

```
CLAUDE.md              regras de operação — leia isto primeiro
motor/engine.py        o motor. render, sombra, tipografia
motor/paletas.py       5 paletas prontas
motor/buscar_imagem.py Pexels + Pixabay
carrosseis/            um arquivo .py por carrossel
  _template.py         ponto de partida
  exemplo_padrao.py    modelo conteúdo/autoridade/lançamento
  exemplo_noticia.py   modelo notícia/dado/estatística
fotos/                 fotos dos slides
marca/                 avatar do badge
fontes/                Montserrat variável
referencia/            como os dois modelos têm que sair
saida/                 PNGs gerados (fora do Git)
```

## As regras, em uma linha cada

- Corpo mínimo **42**. Não coube? Corte palavra, não diminua a fonte.
- Foto **nunca** aparece limpa. Sempre com véu + rampa.
- Texto brigando com a foto? Aumente o `veu`, não mexa no tamanho.
- Máximo **6 slides**. Alterna foto / fundo liso. O fecho é liso.
- Não repete a mesma foto em slides seguidos.
- Tem número? A **fonte** vai no último slide.
- **Olhe os PNGs** antes de entregar.

O detalhe completo está em [CLAUDE.md](CLAUDE.md).
