# Fundos

Biblioteca própria de fundos animados em WebGL2, para os sites das nossas empresas. Código próprio, sem bibliotecas de terceiros.

## Como usar num site

Abra a galeria, escolha um fundo, ajuste as cores e toque em **Copiar código**. Cole antes do fim do `<body>`. O fundo fica fixo atrás da página.

Cada fundo já vem com:

- pausa quando sai da tela ou a aba fica escondida
- desenho a até 30 quadros por segundo, acima da resolução da tela (veja Resolução)
- movimento reduzido do sistema respeitado (fica parado)
- sem WebGL2, a foto do fundo (pasta `capas/`)

## Resolução

O motor desenha acima da resolução da tela e o navegador reduz a imagem, o que alisa linhas finas e bordas:

- tela comum (1x): desenha em 2x
- tela retina (2x): desenha em 2,5x
- celular 3x: desenha em 3x

Cada canvas tem um teto de pixels (5,5 milhões no computador, 2,4 milhões no celular). Se o aparelho não mantiver o ritmo, a resolução cai sozinha, até 45%, e volta quando sobra fôlego. O grão é compensado para não sumir com a redução. Para forçar outro valor: `Fundos.montar(canvas, fundo, null, {ss: 1})` (ss é o fator acima da tela).

## Onde fica o catálogo

Na tabela `fundos` do Supabase (projeto Editais, separada das tabelas dos editais). Leitura aberta, escrita só pelo painel do Supabase ou pelo Claude.

Colunas: `slug`, `nome`, `familia`, `descricao`, `glsl` (o corpo do shader), `params` (cores, velocidade, grão, escala), `ordem`.

## Como um fundo é escrito

Cada fundo é uma função GLSL `vec3 fundo(vec2 uv, vec2 p)`:

- `uv`: posição de 0 a 1 na tela
- `p`: posição centrada, com o lado menor da tela indo de -0,5 a 0,5
- disponíveis: `T` (tempo já multiplicado pela velocidade), `u_c0` a `u_c3` (as 4 cores), `u_dpr`, `ruido()`, `fbm()`, `h21()`, `paleta()`
- para os manipuláveis: `u_mouse` (cursor, já suavizado), `u_ativo` (de 0 a 1, sobe quando o cursor entra e desce devagar quando sai), `u_puxa` (velocidade do cursor) e `u_clique` (x, y e segundos desde o último toque)

O motor (`motor.js`) cuida do resto.

Fundos de partículas (`modo = pontos`) definem `void ponto(float id, out vec2 pos, out float tam, out vec4 cor)`: cada ponto calcula a própria posição, o tamanho em pixels e a cor (o brilho vai em `cor.a`). Os pontos se somam em luz sobre a primeira cor. A quantidade fica em `params.pontos`.

No Supabase, `modo` diz o tipo (`tela` ou `pontos`) e `interativo` marca os manipuláveis.

## Busca e filtros

A galeria tem busca por palavra (nome e descrição, sem precisar de acento; a tecla / leva direto para a busca) e filtro por família. O tom (texto claro ou escuro sobre a capa) vem da luz média da capa, guardada em `tons.json`: um fundo é claro quando a média passa de 50%. Fundo novo sem entrada em `tons.json` usa a luz da primeira cor. Ao incluir fundos, gere a capa e atualize `tons.json`.

## Leis de UX aplicadas na galeria

- Doherty: capas paradas e uma só peça viva por vez (sob o cursor ou, no celular, a do meio da tela quando a rolagem para)
- Fitts: alvos de toque de 44 px; no celular as famílias ficam presas no topo
- Hick: família com um fundo só não vira filtro (o fundo continua em Todos e na busca)
- Jakob: o voltar do navegador devolve a coleção no mesmo ponto
- Pico-fim: depois de copiar, a bandeja diz onde colar

## Endereço direto

`.../#vidro-liquido` abre a galeria já no fundo.

## Capas

Cada fundo tem uma foto em `capas/<slug>.webp` (640 × 400). Ela aparece na galeria enquanto o fundo carrega e fica no lugar dele quando o navegador não tem WebGL2. Fundo novo precisa de capa nova.

## Como a galeria carrega

A galeria lê só o `catalogo.json`. O Supabase guarda a mesma lista, mas o site não o consulta: ao mudar um fundo, atualize os dois e aumente o `?v=` do `catalogo.json` no `index.html`. Ao mudar `motor.js` ou `lente.js`, aumente o `?v=` em todas as páginas.

## Vidro

## Visual do site

- Identidade: Seda em azul e azul-marinho. Abertura na planta Diagonal ascendente; a coleção é uma plataforma branca que sobe por cima dela.
- Equilíbrio: um vidro por tela (a seta, a lente da silhueta, a placa do Glassmorfismo). O resto é sólido; o neomorfismo aparece só na bandeja de controles, na busca e no menu da coleção.
- `tema.css` e `tema.js` vestem as páginas internas. `.../#eclipse` abre a página já no fundo.

`glassmorfismo/` traz o glassmorfismo real: vidro sem borda desenhado no mesmo shader do fundo, que dobra a imagem e reage à luz do cursor.

- Uso: `glassmorfismo/lente.css` + `glassmorfismo/lente.js`, um `<canvas data-lente>` logo depois da fonte (`<canvas>`, `<img>` ou `<video>` do mesmo site) e as classes `.lente` ou `.lente.fosca`. `data-solta` deixa arrastar.
- Na galeria, "Glassmorfismo real por cima" põe o vidro sobre qualquer fundo e o inclui no código copiado. `.../#seda+vidro` abre direto assim.
- Sobre texto comum da página, use o `vidro/` abaixo. Até umas 6 lentes por tela.

`vidro/` traz o vidro líquido para botões e controles (sem borda), com a galeria em `vidro/index.html`.

- Uso: `vidro/vidro.css` + `vidro/vidro.js`, e as classes `.vidro`, `.vidro.forte` e `.vidro-grupo` (formas que se fundem).
- Óptica: perfil de bisel convexo, refração pela lei de Snell (índice 1,5), dispersão por cor e reflexo de Fresnel com a luz parada (não segue o cursor). Os mesmos parâmetros valem nos dois motores.
- Degrau 1 (Chrome, Edge, Android): `backdrop-filter` com filtro SVG gerado para a forma, refratando qualquer conteúdo.
- Degrau 2 (Safari, Firefox): WebGL sobre o que dá para ler atrás (fundos do `motor.js`, canvas, img e vídeo da mesma origem).
- Degrau 3: desfoque, brilho e tom. Transparência reduzida: botão sólido.
- Teste dos degraus: `?vidro=1`, `?vidro=2` ou `?vidro=3` no endereço.
- Vidro 3: beirada nítida com contorno escuro fino, miolo difuso, espessura conforme o tamanho, sombra e tinta que reagem ao fundo, luz que nasce sob o dedo e chega aos vidros vizinhos, esticada de gel por molas.
- `Vidro.mostrar(el)` e `Vidro.esconder(el)`: o vidro entra e sai pela lente (menus, painéis). O elemento começa com `hidden`; as duas devolvem uma promessa.
- Não anime `opacity` nem `filter` no vidro ou em quem o contém: o navegador desliga a refração enquanto isso. Use as duas funções acima.
- Peças com 120 px ou mais no menor lado guardam o tom em que nasceram e só reforçam a tinta.
- `Vidro.ajustar({...})` muda os parâmetros; `Vidro.atualizar(el)` remonta um vidro que se mexe (arrastar, morph).

## Plantas e estilos

- `plantas/`: plantas de composição (geometria de cada tela: objeto, texto, horizonte, caminho do olho, zona calma), de primeira tela e de seções, desenhadas para computador e celular. Gerada por `gera.py` (fora do repositório).
- `estilos/`: biblioteca de estilos de interface com exemplos vivos (card, botões, campo, interruptor, ícone) e CSS para copiar, incluindo misturas (ex.: Objeto de luz + Vidro líquido, Clay + Vidro).

## Ferramentas (`ferramentas/`)

- `plantas/gera.py`: gera `plantas/index.html` e `plantas/plantas.md` (`extra.py` traz as plantas 17 a 48).
- `estilos/gera.py`: gera `estilos/index.html` e o `.md` a partir de `dados.py`.
- `estilos/contraste.py`: mede o contraste de cada texto dos estilos pelos pixels. Rode depois de mexer em `dados.py`; tem que dar 0 falhas.
- `fundos/repo_lote.sh lote.json ordem "mensagem"`: põe um lote de fundos no catálogo, em `src/`, `capas/` e `tons.json`; `mksql.py` gera o INSERT do Supabase.
