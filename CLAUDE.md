# Motor de carrosséis — regras de operação

Este repositório gera carrosséis 1080x1350 (4:5) prontos pro Instagram, em PNG.
Leia este arquivo inteiro antes de gerar qualquer coisa.

---

## 1. O que você faz quando pedem um carrossel

Nesta ordem, sem pular etapa:

1. **Descubra o tipo.** Notícia/dado/estatística → modelo notícia. Qualquer
   outra coisa (conteúdo, autoridade, lançamento, oferta) → modelo padrão.
2. **Escreva a copy antes do código.** Slide a slide, em texto puro, e mostre
   pro usuário. Só depois vire arquivo Python.
3. **Resolva as fotos** (seção 4). Nenhum slide com foto renderiza sem o arquivo
   dentro de `fotos/`.
4. **Crie `carrosseis/<nome>.py`** copiando `carrosseis/_template.py`.
5. **Rode** `py carrosseis/<nome>.py`.
6. **Olhe os PNGs gerados**, um por um, com a ferramenta de leitura de imagem.
   Não entregue sem ter visto. Texto estourando a margem, texto em cima de
   ponto claro da foto e rosto cortado só aparecem olhando.
7. **Corrija e rode de novo** até ficar limpo. Aí sim entregue.

---

## 2. Os dois modelos

| | **Padrão** | **Notícia** |
|---|---|---|
| Exemplo | `carrosseis/exemplo_padrao.py` | `carrosseis/exemplo_noticia.py` |
| Referência visual | `referencia/carrossel-padrao/` | `referencia/carrossel-noticia/` |
| Paleta | `NAVY_OURO` (ou a da marca) | `MARROM_TAN` |
| Fotos | do próprio cliente | recorte da reportagem, ou banco de imagem |
| Corpo mínimo | 42 | 42 |
| Fonte do dado | não se aplica | **obrigatória no último slide** |

Os dois exemplos reproduzem as referências byte a byte. Se algo quebrar, rode
os exemplos: eles são o teste de regressão do motor.

---

## 3. Anatomia de um slide

```python
{
  "foto":  "arquivo.png",       # ou None = fundo liso, texto centralizado
  "foco":  (0.50, 0.42, 1.02, 0.40),
  "base":  112,
  "regua": True,
  "recuo": 8,
  "veu":   0.30,
  "antes": 0.12,
  "blocos": [ b("texto", "caixa", tam=58, caps=True, lh=1.30, depois=10) ],
}
```

**`foco` = (cx, cy, zoom, alvo)** — só quando tem foto.
- `cx`, `cy` (0..1): o ponto de interesse da foto original.
- `zoom`: `1.00` usa a altura inteira; `1.30` aproxima 30%.
- `alvo` (0..1): onde o `cy` cai na vertical do slide. `0.50` centraliza;
  `0.30` joga o ponto pra cima, o que abre espaço embaixo pro texto.

**`base`** — respiro do rodapé em px. 104 a 118 é a faixa usual. Só em slide
com foto; slide sem foto centraliza sozinho e ignora esse valor (use `0`).

**`regua` + `recuo`** — fio vertical na cor de destaque à esquerda. Sempre em
par: `"regua": True, "recuo": 8`.

**`veu`** — força do véu sobre a foto inteira. Padrão `0.07`. Print de notícia
com página branca precisa de `0.25`–`0.40`, senão a foto estoura e come o badge
(que também é branco).

**`antes`** — sobe o início da rampa da sombra. Use quando a foto for clara na
região do badge. Padrão `0.084`.

A sombra é **ancorada automaticamente** no topo do bloco de texto. Não fixe
`ini`/`fim` na mão a não ser que saiba exatamente o que está fazendo.

### Blocos de texto

```python
b(texto, tratamento, tam=46, caps=False, peso=700, lh=1.16, depois=26, ital=False)
```

Os quatro tratamentos, e quando usar cada um:

| Tratamento | Aparência | Uso |
|---|---|---|
| `"caixa"` | caixa cheia na cor de destaque, texto escuro, caixa alta | capa e frase-chave. É o que faz parar o scroll. |
| `"ouro"` | texto na cor de destaque, sem caixa | número, data, nome do evento, remate |
| `"branco"` | texto branco; aceita `[[trecho]]` virando caixa | headline dos slides internos |
| `"sub"` | menor, branco suave | linha de apoio, assinatura, fonte do dado |

- `\n` força quebra de linha. Use pra controlar onde a linha quebra na capa.
- `[[trecho]]` dentro de um bloco `"branco"` vira caixa de destaque. Só funciona
  em `"branco"`.
- `depois` é o respiro **depois** do bloco, em px.
- `lh` é a entrelinha. 1.16 pra título grande, 1.30–1.36 pra texto corrido.
- `peso` 500 pra apoio, 700 padrão, 800 pra número e data.

---

## 4. Fotos — de onde vêm

**Sempre nesta ordem de preferência:**

1. **Foto do cliente**, se já estiver em `fotos/`. Olhe a pasta antes de sair
   buscando na internet.
2. **Recorte da própria reportagem**, no modelo notícia. Corte **fora da
   manchete**: manchete dentro da foto briga com o texto do slide.
3. **Banco de imagem** (Pexels/Pixabay), quando não há nenhuma das duas.

### Buscando no banco de imagem

```bash
py -m motor.buscar_imagem "mulher lendo livro" 6 --vertical --thumbs
```

Isso lista 6 candidatas e baixa as miniaturas em `fotos/_candidatas/`.
**Abra as miniaturas e escolha pela imagem, nunca pelo texto da descrição.**
A descrição do Pexels mente com frequência.

Depois de escolher, baixe em alta:

```bash
py -m motor.buscar_imagem "mulher lendo livro" 1 --vertical --salvar capa.jpg
```

E use `"foto": "capa.jpg"` no slide.

Flags: `--vertical` (retrato, melhor pro 4:5), `--fonte pixabay`,
`--salvar NOME`, `--thumbs`.

A chave do Pexels já está embutida em `motor/buscar_imagem.py`. Pra trocar,
exporte `PEXELS_KEY` no ambiente.

### Critério de escolha da foto

- Precisa ter **área escura ou lisa na metade de baixo**, que é onde o texto cai.
- Rosto, se houver, tem que sobrar acima da rampa da sombra.
- Foto muito ruidosa embaixo derruba a legibilidade. Descarte, não compense
  diminuindo a fonte.

---

## 5. Regras que não se negociam

1. **Nada de letra pequena.** Corpo mínimo 42. Se não coube, **corte palavra**,
   não diminua a fonte. Texto enxuto libera corpo pra fonte crescer.
2. **Foto nunca aparece limpa.** Sempre com véu + rampa.
3. **Se o texto brigar com a foto, aumente o `veu`** antes de mexer no tamanho.
4. **Máximo 6 slides.** 5 é o ponto ideal.
5. **Não repita a mesma foto em slides seguidos.** Se a capa já carregou a
   imagem, o slide 2 vai de fundo liso. Repetir achata o carrossel.
6. **Alternância.** Foto, liso, foto, liso. O fecho é sempre liso.
7. **Fonte do dado no último slide**, em `"sub"`, sempre que houver número.
8. **Um assunto por carrossel.** Se tem dois, são dois carrosséis.

---

## 6. Regras de escrita (PT-BR)

- Nunca usar a palavra "sobre".
- Nada de travessão longo.
- Vírgula no lugar de ponto, pra dar fluxo.
- Frases curtas e variadas. Sem "regra de três" forçada.
- Sem fechamento filosófico vazio.
- Sem CTA manso: o fecho é afirmação ou provocação.
- Sem inflação verbal: alavancar, nortear, tecer, transcender, jornada.
- Conversacional. Se soa a IA, reescreva.

---

## 7. Paletas

Em `motor/paletas.py`: `NAVY_OURO`, `MARROM_TAN`, `PRETO_BRANCO`, `VERDE`,
`VINHO`.

Pra cliente novo, copie um dict e troque os RGB. As seis chaves:

- `navy` — base da rampa **e** cor do texto dentro da caixa cheia
- `navy_fundo` — topo do degradê nos slides sem foto
- `ouro` — cor de destaque (caixa, fio, realce)
- `ouro_claro` — brilho alto
- `ouro_escuro` — sombra do destaque, fundo do avatar sem foto
- `branco_suave` — cor das linhas de apoio

Os nomes ficaram do primeiro cliente. Leia como *escuro* / *destaque*.

---

## 8. Perfil (o badge)

```python
E.usar_perfil("Anna Maoli", "@annamaoli",
              avatar="marca/avatar-anna.png", box=(100, 439, 187, 526))
```

`box` recorta o rosto de dentro de uma imagem maior; omita se o arquivo já for
só o avatar. Sem `avatar`, o motor desenha um disco com a inicial do nome.

---

## 9. Comandos

```bash
pip install -r requirements.txt          # uma vez
py carrosseis/exemplo_padrao.py          # testa o motor (modelo padrão)
py carrosseis/exemplo_noticia.py         # testa o motor (modelo notícia)
py carrosseis/<seu-arquivo>.py           # gera o seu
py -m motor.buscar_imagem "busca" 6 --vertical --thumbs
```

Saída em `saida/<nome>/slide-N.png`. A pasta `saida/` não vai pro Git.
