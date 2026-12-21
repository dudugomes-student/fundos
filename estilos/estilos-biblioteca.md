# Biblioteca de estilos

31 estilos e misturas, com exemplos vivos (card, botões, campo, interruptor, ícone) e CSS para copiar em https://dudugomes-student.github.io/fundos/estilos/ (cópia em `assets/estilos.html`).

Como usar: proponha 2 ou 3 estilos que combinem com a marca (o Objeto de luz + Vidro líquido é o padrão da casa), mostre a página para o usuário escolher, e copie o CSS do estilo escolhido como ponto de partida, trocando as cores pelas do sistema calculado (`tokens.py`). Um estilo decide superfície, sombra, raio, cor e voz tipográfica; a composição vem de uma planta (`plantas.md`) e o fundo, da biblioteca de fundos.

Misturar: um estilo manda na estrutura (cards, campos) e o outro entra só nos controles ou num detalhe. Nunca três estilos na mesma tela.

## Luz e vidro

### Objeto de luz (`objeto-de-luz`)

Escuro, calmo e caro: um objeto de luz grande atrás do texto e quase nada mais.

- Fundo quase preto; um único objeto de luz (fundo da biblioteca) atrás.
- Título enorme, peso 400, −0,045em; texto de apoio a 90%.
- Botões de vidro líquido, sem borda.
- Separação por linha de 1 px a 10%, nunca por caixa.

**Usar em:** marcas de tecnologia, saúde premium, serviços de alto valor. **Evitar em:** formulários longos e tabelas na mesma tela do objeto. **Combina com:** Centro radial, Diagonal editorial, Horizonte · seda, bolha-de-vidro, funil-de-fios.

### Vidro líquido (`vidro-liquido`)

Controles de vidro de verdade: refração na beirada, prisma de cor, brilho que segue a luz.

- Vidro só em controles (botões, barra, chips); conteúdo fica em superfície normal.
- Sem borda: a forma vem da luz e da refração (vidro.js da biblioteca).
- Principal tingido de branco; secundário claro; vizinhos se fundem como gotas.
- Tom adaptativo: sobre fundo claro o texto escurece sozinho.

**Usar em:** barras e botões sobre fundos ricos, fotos e vídeo. **Evitar em:** blocos de texto e cards de conteúdo em vidro. **Combina com:** todas as plantas de primeira tela · qualquer fundo.

### Glassmorfismo clássico (`glassmorfismo`)

Vidro fosco sobre cores vivas: painéis translúcidos, desfoque e um fio de luz na borda.

- Painel com fundo branco a 10–20% e backdrop-filter: blur(16 a 24px).
- Borda de 1 px branca a 25–35% (aqui a borda faz parte do estilo).
- Atrás, sempre algo colorido para o desfoque ter o que mostrar.
- Texto branco com contraste medido; nunca sobre fundo claro.

**Usar em:** dashboards leves, cartões sobre fotos, telas de app. **Evitar em:** fundo liso (o vidro some) e textos longos. **Combina com:** Bento, Díptico · aurora, nebulosa-reticulada, crepusculo.

## Superfícies macias

### Neumorfismo (`neumorfismo`)

Tudo parece moldado na mesma massa: relevo suave com luz de um lado e sombra do outro.

- Fundo e elementos da MESMA cor (ex.: #e6e9ef).
- Duas sombras: clara em cima à esquerda, escura embaixo à direita; afundado = sombras internas.
- Raio grande (16–28 px), nada de borda.
- O relevo sozinho não basta para acessibilidade: a ação principal ganha cor de acento e o foco tem anel visível.

**Usar em:** controles (interruptores, botões de player, painéis de aparelho). **Evitar em:** páginas inteiras e texto: contraste baixo cansa. **Combina com:** Pódio, Quatro cantos · fundos claros e lisos.

### Claymorfismo (`claymorfismo`)

Massinha de modelar: formas fofas, infladas, com volume por dentro e sombra colorida.

- Raio muito grande (24–36 px) e formas infladas.
- Volume com duas sombras INTERNAS (luz em cima, escuro embaixo) + sombra externa colorida e macia.
- Cores pastel saturadas; cada elemento com a sua cor.
- Tipografia redonda e pesada (700).

**Usar em:** produtos para famílias, educação, apps amigáveis, ilustração. **Evitar em:** marcas sérias de saúde ou finanças tradicionais. **Combina com:** Repetição, Pódio, Bento · fundos pastel e claros.

### Material realista (`material-realista`)

Objetos que parecem de verdade: metal escovado, vidro, couro, luz de estúdio.

- Gradientes que imitam luz real (cima clara, base escura) e um brilho especular fino.
- Bisel de 1 px claro em cima e escuro embaixo, em vez de borda.
- Texturas sutis (ruído, escovado) abaixo de 6% de opacidade.
- Use num ponto (um controle, um card-herói), não em tudo.

**Usar em:** produtos físicos, áudio, relógios, ferramentas. **Evitar em:** interfaces densas de dados. **Combina com:** Pódio, Prancheta · metal, metal-escovado, cromo-holografico.

## Planos e limpos

### Plano sofisticado (`plano-sofisticado`)

Cores chapadas bem escolhidas, cantos precisos e nenhum enfeite: clareza.

- Cores sólidas, 1 acento forte e neutros quentes ou frios.
- Raio pequeno e consistente (8–12 px).
- Sombra quase nenhuma; hierarquia por cor e tamanho.
- Ícones de traço fino, alinhamento rígido.

**Usar em:** SaaS, institucional, serviços públicos e de saúde. **Evitar em:** marcas que precisam de emoção forte. **Combina com:** Terços, Díptico, Cinco e sete · fundos lisos.

## Tipográficos

### Editorial (`editorial`)

Revista impressa: serifa grande, colunas, fios finos e muito branco.

- Títulos em serifa (Instrument Serif, Gloock, Lora), texto em sans ou serifa de texto.
- Fios de 1 px separam blocos; números e legendas em versalete pequeno.
- Colunas assimétricas, capitular opcional.
- Imagem como foto de revista, sem moldura de card.

**Usar em:** conteúdo, consultorias, marcas de autor, gastronomia. **Evitar em:** apps de muitas ações. **Combina com:** Diagonal editorial, Coluna de leitura, Citação, Índice · fundos claros.

### Suíço (`suico`)

Estilo Internacional: grade rígida, grotesca, alinhado à esquerda, vermelho e preto.

- Grade de 12 colunas visível na composição; tudo alinhado à esquerda.
- Uma grotesca (Helvetica, Inter Tight, Neue Haas) em 2 pesos.
- Preto, branco e um vermelho; sem sombras, sem raios.
- Tamanhos com saltos grandes; números enormes.

**Usar em:** arquitetura, engenharia, eventos, marcas técnicas. **Evitar em:** marcas infantis ou muito afetivas. **Combina com:** Prancheta, Lombada, Número · fundos lisos.

## Crus e ousados

### Brutalismo (`brutalismo`)

Cru de propósito: fonte do sistema, bordas duras, nada polido, tudo à mostra.

- Fonte do sistema ou mono; tamanhos grandes e quebras bruscas.
- Bordas pretas de 2–3 px, zero raio, zero sombra suave.
- Cores primárias ou só preto e branco.
- Layout que parece HTML puro, mas com hierarquia firme.

**Usar em:** estúdios, arte, moda, manifestos. **Evitar em:** saúde, finanças, público mais velho. **Combina com:** Lombada, Faixa de letreiro · fundos lisos.

### Neo-brutalismo (`neo-brutalismo`)

Brutalismo simpático: cores vivas, bordas pretas grossas e sombras duras deslocadas.

- Borda preta de 2–3 px em tudo e sombra dura deslocada (4–8 px, sem desfoque).
- Cores saturadas e alegres em blocos.
- Raio pequeno ou médio (6–14 px); grotesca pesada.
- Ao pressionar, o elemento 'afunda' na sombra (translate).

**Usar em:** startups, produtos jovens, criadores, eventos. **Evitar em:** marcas de luxo e saúde clínica. **Combina com:** Repetição, Bento, Escada · fundos lisos e claros.

## Planos e limpos

### Minimal monocromático (`minimal-mono`)

Quase nada: tons de cinza, um único acento, espaço enorme.

- Paleta de cinzas em 12 degraus + 1 acento usado só na ação principal.
- Tipografia em um peso e dois tamanhos.
- Linhas de 1 px; nada de sombras.
- Muito espaço; poucos elementos por tela.

**Usar em:** portfólios, arquitetura, marcas de produto premium. **Evitar em:** conteúdo que precisa de muitas cores para categorizar. **Combina com:** Ponto, Coluna de leitura, Quatro cantos · neblina, concreto.

## Luz e vidro

### Luxo escuro (`luxo-escuro`)

Chocolate, couro e ouro: fundo marrom-preto, serifa clássica com dourado em degradê.

- Fundo quase preto quente (#140b07) com luz âmbar.
- Serifa clássica de alto contraste em caixa alta ou itálico; dourado em degradê só no título.
- Botões de vidro escuro tingido de âmbar ou contorno dourado fino.
- Foto ou objeto rico (líquido, metal, tecido) passando pelo título.

**Usar em:** gastronomia, joias, bebidas, cosméticos premium. **Evitar em:** serviços técnicos e saúde pública. **Combina com:** Letreiro atrás do objeto, Espelho, Pódio · fogo, oleo, cetim, marmore-de-luz.

## Gradientes vivos

### Aurora (`aurora`)

Luz colorida e macia escorrendo pelo fundo, como aurora boreal; superfícies claras por cima.

- Fundo com 3–4 manchas de cor desfocadas que se mexem devagar (fundo da biblioteca).
- Superfícies brancas ou de vidro com sombra longa e suave.
- Tipografia limpa, peso médio.
- Cor nas manchas; interface quase neutra.

**Usar em:** apps de bem-estar, IA, fintechs modernas. **Evitar em:** temas sérios e solenes. **Combina com:** Coluna de leitura, Bento, Horizonte · aurora, neblina, vazamento-de-luz.

### Holográfico (`holografico`)

Iridescente como um holograma: cromo com arco-íris que muda com o ângulo.

- Degradê cônico de muitas cores com brilho metálico, em áreas pequenas (botão, selo, borda de foto).
- Base neutra (branco gelo ou preto) para o holograma brilhar.
- Animar o ângulo do degradê com o cursor.
- Texto nunca em cima do holográfico forte.

**Usar em:** lançamentos, música, moda, eventos. **Evitar em:** conteúdo longo. **Combina com:** Selo, Pódio · cromo-holografico, azulejo-holografico, prisma.

## Crus e ousados

### Retrô Y2K (`y2k`)

Virada dos anos 2000: cromo azul, botões de gel brilhantes, estrelinhas.

- Botões de gel: degradê vertical forte com reflexo branco na metade de cima.
- Azul-cromo, prata e um rosa elétrico.
- Raio grande, formas infladas, ícones com brilho.
- Use com humor e moderação.

**Usar em:** música, moda jovem, eventos, campanhas. **Evitar em:** marcas institucionais. **Combina com:** Selo, Repetição · cromo-holografico, bolhas, campo-estrelas.

## Técnicos

### Terminal (`terminal`)

Tela de computador: fonte mono, preto, verde ou âmbar, cursor piscando.

- Uma fonte mono em tudo; tamanhos poucos.
- Preto e uma cor de fósforo (verde #3dff8a ou âmbar #ffb000).
- Caixas com borda de 1 px e títulos entre colchetes.
- Animação de digitação só no título.

**Usar em:** dev tools, segurança, dados, produtos técnicos. **Evitar em:** público leigo. **Combina com:** Prancheta, Corredor · chuva-de-dados, campo-ascii, grade-iluminada.

## Táteis

### Papel (`papel`)

Feito à mão: papel com textura, recortes, fita adesiva e anotações.

- Fundo de papel (bege, ruído fino); cartões como recortes levemente girados.
- Sombras curtas e duras de papel sobre papel.
- Uma fonte manuscrita só para anotações curtas.
- Fita adesiva ou clipe como detalhe, não em tudo.

**Usar em:** educação, artesanato, alimentação caseira, ONGs. **Evitar em:** produtos digitais técnicos. **Combina com:** Quatro cantos, Alternância · papel-dobrado, linho, aquarela.

### Orgânico (`organico`)

Natureza: formas de gota, cores de terra e folha, tudo arredondado e irregular.

- Formas de blob (border-radius assimétrico) em vez de retângulos.
- Paleta de terra: verde-musgo, argila, areia, creme.
- Serifa suave ou sans humanista.
- Fotos de matéria-prima (folha, pedra, água).

**Usar em:** bem-estar, alimentação natural, cosméticos, clínicas integrativas. **Evitar em:** tecnologia pesada. **Combina com:** Curva S, Camadas · dunas, aquarela, oleo.

## Crus e ousados

### Memphis (`memphis`)

Pós-moderno dos anos 80: formas geométricas soltas, padrões, cores primárias alegres.

- Formas geométricas (triângulo, ziguezague, bolinha) espalhadas no fundo.
- Cores primárias e pastéis juntos; preto para contorno.
- Tipografia geométrica pesada.
- Padrões de bolinhas e listras em áreas pequenas.

**Usar em:** eventos, educação infantil, marcas criativas. **Evitar em:** saúde e serviços sérios. **Combina com:** Quatro cantos, Repetição · confete, ladrilho-hidraulico, terrazzo.

## Planos e limpos

### Nórdico calmo (`nordico`)

Casa escandinava: tons quentes neutros, madeira clara, tudo calmo e acolhedor.

- Neutros quentes (areia, aveia, carvalho) e um verde ou azul fosco.
- Raio médio (14–20 px), sombras muito leves.
- Sans humanista em peso regular; serifa para títulos opcional.
- Fotos com luz natural.

**Usar em:** clínicas, consultórios, imóveis, hotelaria. **Evitar em:** marcas que precisam de energia e urgência. **Combina com:** Horizonte alto, Coluna de leitura, Cinco e sete · linho, neblina.

## Técnicos

### Néon (`neon`)

Noite da cidade: fundo escuro e linhas de luz colorida que brilham.

- Fundo preto azulado; 1 ou 2 cores néon (magenta, ciano).
- Brilho com text-shadow e box-shadow em camadas, só em títulos e bordas.
- Texto corrido sempre branco, sem brilho.
- Pouco movimento: piscar só como acento.

**Usar em:** games, música, eventos noturnos, bares. **Evitar em:** saúde, finanças, conteúdo longo. **Combina com:** Corredor, Faixa de letreiro · neon, horizonte-neon, aneis-neon.

## Tipográficos

### Art déco (`art-deco`)

Anos 20: simetria, linhas douradas geométricas, leques e letra alta e estreita.

- Simetria forte e molduras com linhas paralelas e cantos chanfrados.
- Preto, verde-garrafa ou azul-noite com dourado.
- Tipografia alta e estreita em caixa alta, bem espaçada.
- Ornamentos geométricos (leque, raios) só nas molduras.

**Usar em:** hotelaria, bebidas, eventos de gala, joalheria. **Evitar em:** produtos digitais do dia a dia. **Combina com:** Espelho, Tríptico, Leque · raios-de-sol, guilhoche.

## Táteis

### Aquarela (`aquarela`)

Pintado à mão: manchas de tinta com bordas irregulares e cores que se misturam.

- Manchas de aquarela (fundo da biblioteca ou imagem) atrás de áreas brancas limpas.
- Serifa delicada ou manuscrita leve.
- Cores suaves e translúcidas; texto sempre em área limpa.
- Bordas imperfeitas só nas manchas, nunca nos controles.

**Usar em:** casamentos, arte, bem-estar, gastronomia afetiva. **Evitar em:** produtos técnicos. **Combina com:** Texto-janela, Coluna de leitura · aquarela, nanquim, oleo.

## Misturas

### Objeto de luz + Vidro líquido (`mix-luz-vidro`)

O padrão da casa: objeto de luz atrás, controles de vidro de verdade na frente.

- Objeto de luz e fundo escuro do primeiro estilo.
- Botões, barra e chips do vidro líquido.
- Cards de conteúdo continuam lisos (vidro só em controle).

**Usar em:** a direção principal dos sites. **Evitar em:** telas sem objeto (o vidro não tem o que refratar). **Combina com:** todas as de primeira tela · seda, bolha-de-vidro, funil-de-fios.

### Clay + Vidro (`mix-clay-vidro`)

Cartões fofos de massinha com botões de vidro por cima: brincalhão e moderno.

- Cartões e ilustrações no claymorfismo.
- Ações em vidro líquido (refrata as cores do clay).
- Fundo pastel com uma mancha de cor forte atrás dos botões.

**Usar em:** apps de família, educação, bem-estar. **Evitar em:** marcas corporativas sérias. **Combina com:** Bento, Pódio · fundos pastel.

### Neumorfismo + Vidro (`mix-neo-vidro`)

Relevo macio com transparência: o neumorfismo ganha luz e cor passando por dentro.

- Base neumórfica clara (mesma cor, duas sombras).
- Controles principais em vidro sobre uma faixa de cor.
- Resolve o maior defeito do neumorfismo: o contraste baixo da ação principal.

**Usar em:** painéis de aparelho, apps de saúde, controle de casa. **Evitar em:** páginas de leitura. **Combina com:** Quatro cantos, Pódio · fundos claros.

### Editorial + Brutalismo (`mix-editorial-brutal`)

Revista punk: serifa elegante num grid cru de bordas grossas.

- Títulos em serifa itálica grande (editorial).
- Estrutura, botões e campos brutalistas (bordas de 3 px, zero raio).
- Preto, papel e um acento forte.

**Usar em:** estúdios, moda, publicações independentes. **Evitar em:** saúde e finanças. **Combina com:** Índice, Lombada, Citação · fundos lisos.

### Luxo escuro + Objeto de luz (`mix-luxo-luz`)

A referência do chocolate: letreiro dourado gigante com um objeto rico passando na frente.

- Planta Letreiro atrás do objeto.
- Título em serifa clássica com dourado em degradê.
- Objeto da biblioteca com cores quentes (óleo, fogo, cetim âmbar).
- Botão de vidro tingido de âmbar.

**Usar em:** gastronomia, cafés, chocolates, vinhos, cosméticos. **Evitar em:** serviços técnicos. **Combina com:** Letreiro atrás do objeto, Espelho · oleo, fogo, cetim.

### Aurora + Glassmorfismo (`mix-aurora-glass`)

Luz colorida e macia com painéis de vidro fosco por cima: leve e tecnológico.

- Fundo aurora (manchas de cor lentas).
- Cards em glassmorfismo clássico (fosco, borda de luz).
- Botão principal sólido escuro para não sumir no vidro.

**Usar em:** IA, apps de produtividade, fintechs. **Evitar em:** temas sóbrios. **Combina com:** Bento, Coluna de leitura · aurora, nebulosa-reticulada.

### Papel + Clay (`mix-papel-clay`)

Ateliê: cartões de papel recortado com botões de massinha.

- Fundo e cartões de papel (textura, giro leve, fita).
- Botões e ícones em claymorfismo, cores vivas.
- Anotações manuscritas em pontos-chave.

**Usar em:** educação, artesanato, alimentação, ONGs. **Evitar em:** tecnologia corporativa. **Combina com:** Alternância, Quatro cantos · papel-dobrado, linho.
