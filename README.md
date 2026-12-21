# Fundos

Biblioteca própria de fundos animados em WebGL2, para os sites das nossas empresas. Código próprio, sem bibliotecas de terceiros.

## Como usar num site

Abra a galeria, escolha um fundo, ajuste as cores e toque em **Copiar código**. Cole antes do fim do `<body>`. O fundo fica fixo atrás da página.

Cada fundo já vem com:

- pausa quando sai da tela ou a aba fica escondida
- desenho a até 30 quadros por segundo, com densidade de pixels limitada a 2
- movimento reduzido do sistema respeitado (fica parado)
- sem WebGL2, a foto do fundo (pasta `capas/`)

## Onde fica o catálogo

Na tabela `fundos` do Supabase (projeto Editais, separada das tabelas dos editais). Leitura aberta, escrita só pelo painel do Supabase ou pelo Claude. Se o Supabase não responder, a galeria usa `catalogo.json`.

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

## Endereço direto

`.../#vidro-liquido` abre a galeria já no fundo.

## Capas

Cada fundo tem uma foto em `capas/<slug>.webp` (640 × 400). Ela aparece na galeria enquanto o fundo carrega e fica no lugar dele quando o navegador não tem WebGL2. Fundo novo precisa de capa nova.

## Como a galeria carrega

Primeiro abre com a cópia local (`catalogo.json`), na hora. Em seguida confere o Supabase, que é a fonte oficial; se houver diferença, troca pela versão do Supabase.
