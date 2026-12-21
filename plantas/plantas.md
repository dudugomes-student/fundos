# Plantas de composição

Cada tela de um site sai de uma planta: a geometria de onde ficam o objeto de luz, o texto, o horizonte, o caminho do olho e a zona calma. Uma planta não é uma lista de seções. Cada uma parte de um fundamento de design e vale para qualquer marca e qualquer fundo da biblioteca. Há duas famílias: **Primeira tela** (abertura) e **Seções** (o resto da página, sem cair no esqueleto genérico).

Galeria desenhada (computador e celular): `assets/plantas.html` e https://dudugomes-student.github.io/fundos/plantas/. Legenda dos desenhos: verde = caminho do olho, numerado; âmbar tracejado = zona calma; tracejado branco = guias (horizonte, terços, eixos).

## Como usar

1. Leia a mensagem: quantas palavras tem o título, se a marca aguenta uma voz editorial, que objeto de luz combina com ela.
2. Proponha 2 ou 3 plantas que sirvam para essa mensagem, com uma frase sobre o efeito de cada uma, e deixe o usuário escolher.
3. Monte a tela com as medidas da planta e com um fundo da lista dela (ou outro da biblioteca com a mesma forma). Troque as 4 cores do fundo pelas da marca.
4. Verifique no navegador, no computador e no celular, se o olho faz o caminho da planta: o primeiro ponto tem que ser o de maior contraste.
5. As seções seguintes também partem de plantas (o mesmo objeto mudando de enquadramento ajuda a página a ter unidade). Nunca preencha um esqueleto genérico de seções.

## Regras comuns a todas

- Margem lateral: clamp(20px, 5vw, 120px). Barra: 72 px (60 no celular).
- Título peso 400, −0,045em; tamanhos fluidos calculados entre 360 e 1440 px de largura.
- Um só objeto de luz por tela (a Órbita é um objeto feito de vários pequenos).
- Toda vez que o objeto passa atrás do texto, há zona calma (escurecimento de 60 a 70%), e o contraste é medido no pior ponto com `scripts/verificar.py`.
- O primeiro ponto do caminho do olho é o de maior contraste da tela (o título sobre a zona calma ou o próprio objeto). Se outro elemento chama atenção antes dele, a planta está errada.

# Primeira tela

## 1. Horizonte (`horizonte`)

**Fundamentos:** linha do horizonte, funil, simetria.

O céu vazio em cima guarda o texto; o objeto vive embaixo do horizonte. O botão pousa exatamente na linha, na fronteira entre o texto e a imagem. O vazio dos lados afunila o olho para a coluna do centro. A referência que você marcou (Savings in Full Bloom).

**Geometria**
- Horizonte a 62% da altura (66% no celular).
- Coluna de texto centrada: título de até 560 px de largura, 2 linhas; frase de até 44ch.
- Topo do título a 13% da altura.
- Centro do botão sobre a linha do horizonte.
- Objetos secundários nos terços (1/3 e 2/3 da largura), abaixo do horizonte.

**Caminho do olho:** título → frase → botão (na linha) → objeto.

**No celular:** Horizonte desce para 66%, título em 3 linhas, só um objeto secundário no terço direito.

**Fundos que combinam:** `campo-de-flores`, `dunas`, `mar`, `cordilheira`, `horizonte-neon`, `nuvens`, `crepusculo`, `camadas-de-onda`.

## 2. Centro radial (`centro-radial`)

**Fundamentos:** simetria, centro óptico, figura e fundo.

O objeto ocupa a tela inteira e o texto fica no centro óptico, um pouco acima do meio. Uma zona calma escura atrás do bloco garante a leitura. É a composição E, a da Seda. Composição E (demonstração do estilo).

**Geometria**
- Centro do bloco de texto a 47% da altura.
- Título 44 → 104 px, até 15ch, 2 linhas.
- Zona calma: elipse de min(70vw, 900px) × clamp(240px, 36svh, 340px), preto a 66%.
- Espaços título → frase 24–32 px; frase → botões 32–48 px.
- Moldura técnica opcional nas margens (5vw).

**Caminho do olho:** título → frase → botões.

**No celular:** Título em 3 linhas, botões empilhados com até 340 px de largura, moldura some.

**Fundos que combinam:** `seda`, `funil-de-fios`, `anel-de-fumaca`, `cetim`, `vortice`, `plasma`, `marmore-de-luz`, `fitas`.

## 3. Diagonal editorial (`diagonal-editorial`)

**Fundamentos:** equilíbrio assimétrico, padrão Z, contraste de escala.

O peso visual se equilibra em cantos opostos: objeto no alto à direita, título enorme em serifa itálica embaixo à esquerda. O olho faz um Z: nota, objeto, título, botão. É a composição F, a da bolha. Composição F (demonstração do estilo).

**Geometria**
- Objeto com centro a +16% da largura a partir do meio, a 45% da altura.
- Título serifa itálica 60 → 140 px, a clamp(40px, 7svh, 96px) da base; 2ª linha recuada 0,9em e a 74%.
- Nota no alto à esquerda, 48 px abaixo da barra, até 34ch.
- Botão de vidro no canto de baixo à direita, na base do título.

**Caminho do olho:** nota → objeto → título → botão (Z).

**No celular:** Objeto centrado no alto; título embaixo à esquerda; botão vai para baixo do título.

**Fundos que combinam:** `bolha-de-vidro`, `buraco-negro`, `eclipse`, `lua`, `orbes-vidro`, `galaxia`.

## 4. Terços (`tercos`)

**Fundamentos:** regra dos terços, ponto forte, alinhamento à esquerda.

O centro do objeto cai no cruzamento dos terços da direita (um ponto forte). O texto ocupa o terço da esquerda, alinhado à margem, e o vazio entre os dois liga um ao outro.

**Geometria**
- Centro do objeto em (2/3 da largura, 1/3 da altura).
- Raio do objeto ≈ 40% da altura; pode sair pela borda de cima.
- Coluna de texto da margem até 1/3 da largura + 110 px.
- Título 3 linhas, 44 → 88 px; botão alinhado à esquerda com o título.

**Caminho do olho:** objeto (ponto forte) → título → frase → botão.

**No celular:** Objeto em cima, cortado pela borda; texto embaixo, alinhado à esquerda.

**Fundos que combinam:** `lua`, `orbes-vidro`, `globo-de-pontos`, `buraco-negro`, `eclipse`, `bolha-de-vidro`, `galaxia`.

## 5. Áurea (`aurea`)

**Fundamentos:** razão áurea, espiral, alinhamento.

O objeto fica no polo da espiral áurea, (0,618 da largura, 0,382 da altura). O título começa abaixo da linha áurea horizontal e o botão se alinha na vertical áurea, sob o objeto.

**Geometria**
- Centro do objeto em (61,8% L, 38,2% A); raio ≈ 29% da altura.
- Topo do título na linha de 61,8% da altura, alinhado à margem.
- Botão com a borda esquerda na vertical de 61,8%.
- Frase sob o título, até 40ch.

**Caminho do olho:** objeto → título → frase → botão.

**No celular:** Mantém o objeto no ponto áureo do retrato; texto todo à esquerda abaixo de 62%.

**Fundos que combinam:** `bolha-de-vidro`, `galaxia`, `eclipse`, `buraco-negro`, `lua`, `vortice`.

## 6. Ponto de fuga (`ponto-de-fuga`)

**Fundamentos:** perspectiva, linhas condutoras, convergência.

Todas as linhas do objeto correm para um ponto, e o título mora nesse ponto. O olho entra por qualquer borda e é levado ao texto sem esforço.

**Geometria**
- Ponto de fuga no centro óptico (50%, 47%).
- Título médio: 44 → 72 px (menor que no centro radial, para não tapar o ponto).
- Zona calma elíptica em volta do ponto, preto a 66%.
- Nada de elementos nas bordas: elas são a entrada do olho.

**Caminho do olho:** borda → linhas → título → frase → botão.

**No celular:** Ponto de fuga sobe para 47% do retrato; mesmo fluxo.

**Fundos que combinam:** `tunel-grade`, `hiperespaco`, `funil-de-fios`, `feixes`, `raios-de-sol`, `horizonte-neon`, `vortice`.

## 7. Moldura (`moldura`)

**Fundamentos:** fechamento (Gestalt), enquadramento, simetria radial.

O objeto é um anel e o título fica dentro dele. A forma fechada isola o texto do resto da tela e funciona como uma moldura de luz.

**Geometria**
- Anel centrado (50%, 50%), raio ≈ 40% da altura.
- Bloco de texto inteiro dentro de 70% do raio.
- Título 38 → 80 px, 2 linhas.
- Botão dentro do anel no computador; logo abaixo dele no celular.

**Caminho do olho:** anel → título → frase → botão.

**No celular:** Anel menor, título em 3 linhas dentro; botão sai para baixo do anel.

**Fundos que combinam:** `eclipse`, `aneis-neon`, `anel-de-fumaca`, `buraco-negro`, `ondas-concentricas`, `aneis-oceano`, `orbitas`.

## 8. Banda (`banda`)

**Fundamentos:** continuidade, ritmo horizontal, terços.

O objeto atravessa a tela de ponta a ponta numa faixa, no terço do meio. O título fica acima e a frase com o botão abaixo, como um sanduíche. A faixa dá movimento sem disputar com o texto.

**Geometria**
- Faixa entre 1/3 e 2/3 da altura, de borda a borda.
- Título acima de 1/3, topo a 13%.
- Frase e botão abaixo de 2/3.
- Nenhum texto em cima da faixa.

**Caminho do olho:** título → faixa (esquerda → direita) → frase → botão.

**No celular:** Faixa mais fina (13% da altura); mesmo empilhamento.

**Fundos que combinam:** `onda-de-voz`, `fitas`, `onda-de-pontos`, `camadas-de-onda`, `cristas`, `pulso`, `equalizador`, `seda`.

## 9. Céu (`ceu`)

**Fundamentos:** peso visual, hierarquia vertical, corte.

O horizonte invertido: o objeto grande nasce da borda de cima, cortado, como um sol ou uma lua. O texto ancora a metade de baixo. O olho desce do objeto para o texto.

**Geometria**
- Centro do objeto acima da tela (≈ 7% da altura), raio ≈ 40% da altura.
- Bloco de texto inteiro abaixo de 52%.
- Título 44 → 96 px, 2 linhas.
- Zona calma: retângulo suave atrás do texto.

**Caminho do olho:** objeto → título → frase → botão.

**No celular:** Objeto ocupa o terço de cima; texto começa em 50%.

**Fundos que combinam:** `lua`, `eclipse`, `crepusculo`, `raios-de-sol`, `vazamento-de-luz`, `nebulosa-reticulada`.

## 10. Diagonal ascendente (`diagonal-ascendente`)

**Fundamentos:** direção, movimento, vazio triangular.

O objeto sobe em diagonal de baixo à esquerda para cima à direita, dividindo a tela em dois triângulos vazios. O texto ocupa o de cima e o botão o de baixo; a diagonal leva o olho de um ao outro e transmite avanço.

**Geometria**
- Diagonal da tela (≈ 32° no 16:10), faixa com ≈ 20% da largura medida na horizontal.
- Texto no triângulo de cima, alinhado à margem esquerda, topo a 15%.
- Botão no triângulo de baixo, alinhado à margem direita.
- Nada cruza a faixa.

**Caminho do olho:** título → frase → faixa → botão.

**No celular:** Diagonal mais íngreme; texto em cima à esquerda, botão embaixo à direita.

**Fundos que combinam:** `seda`, `fitas`, `feixes`, `relampago`, `vento`, `listras-dobradas`, `fibra-otica`.

## 11. Tipografia como objeto (`tipografia-objeto`)

**Fundamentos:** escala extrema, figura e fundo, alinhamento à margem.

O título é o objeto: enorme, de margem a margem, com a luz passando por trás das letras. Frase e botão ficam pequenos, quase como legenda, na base.

**Geometria**
- Título ocupa a largura útil inteira: ≈ 17vw, 2 linhas, peso 400, −0,05em.
- Luz atrás do título, deslocada para a direita.
- Frase e botão abaixo da linha de base do título, em extremos opostos.
- Usar só com mensagem de 2 a 4 palavras.

**Caminho do olho:** título → luz → frase → botão.

**No celular:** Título em 3 linhas a 24vw; botão em largura total.

**Fundos que combinam:** `seda`, `metal`, `cromo-holografico`, `marmore-de-luz`, `plasma`, `vazamento-de-luz`.

## 12. Janela (`janela`)

**Fundamentos:** enquadramento, profundidade, contraste de área.

O fundo fica liso e o objeto só aparece dentro de um recorte em arco, como uma janela. A tela fica muito calma e o recorte vira o ponto focal; dá sensação de profundidade.

**Geometria**
- Arco centrado, largura 32% da tela, topo a 43% da altura, até a base.
- Título e frase acima do arco, centrados.
- Botão dentro da janela, na base.
- Fundo liso fora da janela (#05050a).

**Caminho do olho:** título → frase → janela → botão.

**No celular:** Janela com 74% da largura, começando em 47%.

**Fundos que combinam:** `ceu`, `nuvens`, `mar`, `crepusculo`, `vitral`, `aquarela`, `seda`.

## 13. Órbita (`orbita`)

**Fundamentos:** convergência, simetria radial, ritmo.

Vários objetos pequenos giram numa elipse em volta do texto. Nenhum deles ganha do título: juntos, eles apontam para o centro.

**Geometria**
- Elipse centrada, 78% da largura × 67% da altura.
- 5 a 7 objetos de tamanhos diferentes (raio de 2 a 7% da altura).
- Texto centrado no meio da elipse.
- Nenhum objeto a menos de 80 px do bloco de texto.

**Caminho do olho:** objeto → objeto → título → frase → botão.

**No celular:** Elipse vertical; 5 objetos menores.

**Fundos que combinam:** `orbitas`, `bokeh`, `vaga-lumes`, `orbes-vidro`, `campo-estrelas`, `bolhas`, `champanhe`.

## 14. Ponto (`ponto`)

**Fundamentos:** espaço negativo, isolamento, minimalismo.

Um objeto pequeno no centro óptico e quase nada em volta. O vazio é que dá importância ao ponto. Título curto e médio, botão discreto.

**Geometria**
- Objeto com raio de 9% da altura, centro a 38%.
- Título de uma linha, 34 → 56 px.
- Pelo menos 85% da tela sem nada.
- Botão de vidro claro e pequeno (44 px).

**Caminho do olho:** ponto → título → frase → botão.

**No celular:** Mesma estrutura; título pode ir a 2 linhas.

**Fundos que combinam:** `bolha-de-vidro`, `orbes-vidro`, `lua`, `eclipse`, `buraco-negro`, `globo-de-pontos`.

## 15. Pouso (`pouso`)

**Fundamentos:** linha de base comum, estabilidade, alinhamento.

Título e objeto pousam na mesma linha, como uma escultura num chão. A linha comum dá estabilidade e liga os dois sem precisar de caixa nenhuma.

**Geometria**
- Linha de chão a 82% da altura.
- Base do título e base do objeto sobre a mesma linha.
- Título à esquerda (até 45% da largura); objeto à direita, vertical, com reflexo fraco abaixo.
- Frase e botão abaixo do chão, em extremos opostos.

**Caminho do olho:** objeto → título → frase → botão.

**No celular:** Objeto pousa no chão a 56%; texto abaixo dele.

**Fundos que combinam:** `pilares-fundidos`, `cubos-isometricos`, `orbes-vidro`, `metal`, `metal-escovado`, `cromo-holografico`.

## 16. Pilar (`pilar`)

**Fundamentos:** simetria bilateral, eixo, tensão.

Um feixe vertical de luz corta a tela no meio e o título se divide em volta dele: uma palavra de cada lado. O eixo cria tensão e simetria; frase e botão fecham embaixo.

**Geometria**
- Feixe vertical centrado, ≈ 10% da largura, de borda a borda.
- Título de 2 palavras: uma alinhada à direita até 7% antes do eixo, outra à esquerda a partir de 7% depois.
- Frase e botão centrados abaixo, sobre zona calma.
- Só funciona com título de 2 palavras de tamanho parecido.

**Caminho do olho:** feixe → palavra 1 → palavra 2 → frase → botão.

**No celular:** Feixe mais fino; as duas palavras menores, uma de cada lado.

**Fundos que combinam:** `feixes`, `pilares-fundidos`, `raios-de-sol`, `fibra-otica`, `relampago`, `cortina`.

## 17. Letreiro atrás do objeto (`letreiro-atras`)

**Fundamentos:** sobreposição, profundidade, escala extrema.

Uma palavra gigante ocupa o alto da tela e o objeto passa na frente da parte de baixo das letras. A sobreposição cria três planos (fundo, letras, objeto) e dá profundidade sem 3D. A frase em serifa itálica e o botão fecham os cantos de baixo. A referência que você mandou (Cacau Origem).

**Geometria**
- Uma palavra só, de margem a margem: ≈ 17vw (250 px em 1440), 86% da largura.
- O objeto cobre de 25 a 35% da altura das letras, pela base.
- Frase em serifa itálica no canto de baixo à esquerda, 2 linhas.
- Botão no canto de baixo à direita, na mesma linha de base da frase.

**Caminho do olho:** palavra → objeto → frase → botão.

**No celular:** Palavra a 24vw no topo; o objeto cruza logo abaixo; frase e botão empilhados embaixo.

**Fundos que combinam:** `seda`, `fitas`, `cetim`, `oleo`, `marmore-de-luz`, `fogo`.

## 18. Texto-janela (`texto-janela`)

**Fundamentos:** figura e fundo, recorte, contraste de área.

As letras são janelas: o fundo é liso e o objeto de luz só aparece dentro do desenho das letras. O título vira a imagem. Funciona com palavras curtas e letra pesada.

**Geometria**
- Título em 2 linhas de ≈ 15vw, peso 700 a 900 (exceção à regra do peso 400: aqui a letra é a janela).
- Fundo fora das letras liso e escuro.
- Frase e botão centrados abaixo, pequenos.
- Implementação: background-clip: text com o canvas do fundo, ou máscara SVG com o texto.

**Caminho do olho:** letras (o objeto) → frase → botão.

**No celular:** Três linhas de letra cheia; mesmo princípio.

**Fundos que combinam:** `seda`, `plasma`, `galaxia`, `marmore-de-luz`, `crepusculo`, `aquarela`.

## 19. Pódio (`podio`)

**Fundamentos:** base e estabilidade, palco, simetria.

O objeto pousa num pódio de luz (elipse e degrau), como um produto em vitrine. O título fica acima como uma marquise; frase e botão nas laterais, na altura do objeto.

**Geometria**
- Elipse da base a 84% da altura, 50% da largura.
- Objeto centrado logo acima da base, ≈ 42% da altura.
- Título centrado no topo, 2 linhas.
- Frase à esquerda e botão à direita, alinhados ao centro do objeto.

**Caminho do olho:** título → objeto → frase → botão.

**No celular:** Título em cima, objeto no pódio, texto embaixo.

**Fundos que combinam:** `orbes-vidro`, `bolha-de-vidro`, `lua`, `eclipse`, `metal`, `cromo-holografico`.

## 20. Coluna de leitura (`coluna-de-leitura`)

**Fundamentos:** medida de linha, eixo central, calma.

Um manifesto: uma coluna estreita de texto no centro, com o objeto de luz desfocado atrás da tela inteira. Serve para marcas que vendem pelo texto (consultoria, método).

**Geometria**
- Coluna de 52 a 62 caracteres por linha, centrada.
- Título alinhado à esquerda dentro da coluna.
- Objeto muito desfocado e a 45% de opacidade.
- Zona calma retangular atrás da coluna, preto a 55%.

**Caminho do olho:** título → primeiro parágrafo → texto → botão.

**No celular:** A coluna vira a largura da tela; o objeto fica.

**Fundos que combinam:** `neblina`, `nuvens`, `aurora`, `vazamento-de-luz`, `seda`, `respiracao`.

## 21. Em L (`em-l`)

**Fundamentos:** assimetria, enquadramento parcial, peso visual.

O objeto ocupa um L (faixa de cima e coluna da direita) e abraça o texto, que fica no quadrado de baixo à esquerda. O texto ganha um canto protegido e a tela fica assimétrica mas equilibrada.

**Geometria**
- Faixa de cima até 47% da altura; coluna da direita a partir de 68% da largura.
- Texto alinhado à margem, no quadrado vazio.
- Título 2 linhas, 44 → 96 px.

**Caminho do olho:** objeto → título → frase → botão.

**No celular:** A coluna do L fica estreita (23% da largura).

**Fundos que combinam:** `arcos-cromados`, `seda`, `pilares-fundidos`, `cortina`, `listras-dobradas`, `fitas`.

## 22. Escala dramática (`escala-dramatica`)

**Fundamentos:** contraste de escala, ponto de entrada, corte.

O objeto é enorme e sai da tela; o texto é pequeno e fica num canto calmo. O contraste de tamanho dá impacto e o canto pequeno vira a porta de entrada.

**Geometria**
- Objeto com raio de 70% da altura, centro deslocado para a direita, cortado pela borda.
- Título pequeno (30 → 40 px), no canto de baixo à esquerda.
- Zona calma retangular só no canto do texto.

**Caminho do olho:** objeto → título → frase → botão.

**No celular:** Objeto ocupa o alto e vaza pelas bordas; texto pequeno no pé.

**Fundos que combinam:** `buraco-negro`, `lua`, `galaxia`, `bolha-de-vidro`, `eclipse`, `globo-de-pontos`.

## 23. Díptico (`diptico`)

**Fundamentos:** divisão, contraste, equilíbrio simétrico.

A tela se divide em duas metades: texto de um lado, objeto do outro, cada uma com seu tom. Para não virar modelo pronto, o objeto invade a metade do texto em 8%, costurando as duas.

**Geometria**
- Divisão exata em 50%.
- Metade do objeto com tom 1 degrau acima do fundo.
- Objeto com raio de 31% da altura, invadindo 8% da outra metade.
- Texto centrado na vertical da metade dele.

**Caminho do olho:** título → objeto → frase → botão.

**No celular:** As metades viram em cima e embaixo (objeto em cima).

**Fundos que combinam:** `bolha-de-vidro`, `orbes-vidro`, `metal`, `anel-de-fumaca`, `seda`, `cromo-holografico`.

## 24. Tríptico (`triptico`)

**Fundamentos:** ritmo de três, simetria, eixo.

Três painéis verticais iguais; o objeto sobe no painel do meio e o título atravessa os três, amarrando tudo. Os painéis laterais seguram texto e botão.

**Geometria**
- Três colunas de 1/3, linhas de 1 px a 10%.
- Objeto vertical no painel central, da base até 25% da altura.
- Título de uma linha cruzando os três painéis, 64 → 120 px.

**Caminho do olho:** título → objeto → frase → botão.

**No celular:** As linhas ficam como guias finas; título ocupa a largura.

**Fundos que combinam:** `feixes`, `pilares-fundidos`, `raios-de-sol`, `fogo`, `incenso`, `anel-de-fumaca`.

## 25. Horizonte alto (`horizonte-alto`)

**Fundamentos:** linha do horizonte, terços, peso embaixo.

O horizonte sobe para o terço de cima. No céu fica um objeto pequeno (sol, lua, orbe); o texto grande vive no chão, embaixo. É o inverso do Horizonte e passa sensação de amplidão.

**Geometria**
- Horizonte a 33% da altura.
- Objeto pequeno (raio 10% da altura) no ponto forte de cima à direita.
- Texto alinhado à margem, a partir de 42%.
- O chão pode ter textura leve; o céu fica vazio.

**Caminho do olho:** objeto → título → frase → botão.

**No celular:** Horizonte a 31%; mesmo princípio.

**Fundos que combinam:** `dunas`, `mar`, `crepusculo`, `lua`, `cordilheira`, `horizonte-neon`.

## 26. Curva S (`curva-s`)

**Fundamentos:** linha sinuosa (Hogarth), movimento, bolsões.

O objeto desenha um S pela tela e cria dois bolsões vazios: o título fica no de cima à direita, frase e botão no de baixo à esquerda. A curva leva o olho de um ao outro.

**Geometria**
- S de canto a canto, faixa com 14% da altura.
- Título alinhado à direita no bolsão de cima.
- Frase e botão alinhados à esquerda no bolsão de baixo.
- Nada cruza a curva.

**Caminho do olho:** título → curva → frase → botão.

**No celular:** O S fica vertical; bolsões em cima à direita e embaixo à esquerda.

**Fundos que combinam:** `fitas`, `seda`, `correnteza`, `vento`, `fumaca`, `cetim`.

## 27. Leque (`leque`)

**Fundamentos:** radiação, direção, contrapeso.

A luz nasce num canto de baixo e se abre em raios; o texto fica no canto oposto, alinhado à direita. Os raios apontam para o texto.

**Geometria**
- Fonte de luz no canto (0, 100%), raio de brilho 24% da altura.
- 8 a 10 raios finos, de 11° em 11°.
- Bloco de texto no quadrante oposto, alinhado à direita.

**Caminho do olho:** fonte de luz → raios → título → frase → botão.

**No celular:** Mesmo canto; menos raios.

**Fundos que combinam:** `raios-de-sol`, `feixes`, `vazamento-de-luz`, `fibra-otica`, `hiperespaco`, `cone-de-cor`.

## 28. Camadas (`camadas`)

**Fundamentos:** profundidade por escala, desfoque, paralaxe.

Três versões do objeto em três distâncias: a de trás grande e desfocada, a do meio, a da frente pequena e nítida. Na rolagem, cada camada anda numa velocidade (paralaxe leve).

**Geometria**
- Plano de trás: raio 42% da altura, opacidade 25%, muito desfocado.
- Plano do meio: raio 22%, opacidade 55%.
- Plano da frente: raio 10%, nítido.
- Paralaxe máxima de 40 px; nada com movimento reduzido.

**Caminho do olho:** objeto da frente → título → frase → botão.

**No celular:** Camadas empilhadas no alto; texto embaixo.

**Fundos que combinam:** `bokeh`, `orbes-vidro`, `bolhas`, `campo-estrelas`, `vaga-lumes`, `champanhe`.

## 29. Repetição (`repeticao`)

**Fundamentos:** ritmo, progressão, semelhança (Gestalt).

O mesmo objeto repetido numa fila, diminuindo de tamanho: vira uma sequência, uma história (fases, etapas, crescimento). O título fica acima.

**Geometria**
- 5 objetos em fila horizontal, raio caindo em ≈ 20% a cada um.
- Espaço entre centros constante.
- Título em cima à esquerda; botão em cima à direita.
- Pode animar em sequência na entrada (100 ms entre um e outro).

**Caminho do olho:** título → primeiro objeto → fila → botão.

**No celular:** A fila fica vertical.

**Fundos que combinam:** `orbes-vidro`, `bolhas`, `lua`, `orbitas`, `aneis-neon`, `pulso`.

## 30. Espelho (`espelho`)

**Fundamentos:** simetria de reflexo, eixo horizontal, calma.

O objeto e o reflexo dele, mais fraco, dos dois lados de uma linha d'água; o título fica exatamente sobre o eixo. Muito calmo e luxuoso.

**Geometria**
- Eixo do reflexo a 56% da altura.
- Reflexo com 35% da opacidade e um pouco mais desfocado.
- Título de uma linha centrado no eixo.
- Frase e botão abaixo, dentro do reflexo.

**Caminho do olho:** objeto → título no eixo → frase → botão.

**No celular:** Eixo a 51%.

**Fundos que combinam:** `lua`, `eclipse`, `mar`, `piscina`, `anel-de-fumaca`, `orbes-vidro`.

## 31. Corredor (`corredor`)

**Fundamentos:** perspectiva de um ponto, profundidade, destino.

Um corredor em perspectiva com o ponto de fuga no terço direito, onde está a luz (o destino). O texto fica à esquerda, na parede mais próxima.

**Geometria**
- Ponto de fuga em (73%, 48%).
- Linhas de fuga dos cantos e das bordas.
- Luz retangular no fim do corredor.
- Texto alinhado à margem, entre 36% e 72% da altura.

**Caminho do olho:** título → corredor → luz → botão.

**No celular:** Ponto de fuga em cima; texto embaixo.

**Fundos que combinam:** `tunel-grade`, `hiperespaco`, `horizonte-neon`, `feixes`, `grade-iluminada`, `chuva-de-dados`.

## 32. Lombada (`lombada`)

**Fundamentos:** eixo vertical, surpresa de leitura, margem ativa.

O título corre na vertical pela margem esquerda, como a lombada de um livro, e deixa o resto da tela para o objeto. Funciona com uma palavra só (o nome da marca, por exemplo).

**Geometria**
- Título de uma palavra girado 90°, da barra até 88% da altura, ≈ 150 px de corpo.
- Objeto centrado no espaço que sobra.
- Frase e botão alinhados à direita, embaixo.
- Leitores de tela leem normal (o giro é só visual).

**Caminho do olho:** título vertical → objeto → frase → botão.

**No celular:** Mantém a lombada mais fina (70 px).

**Fundos que combinam:** `bolha-de-vidro`, `anel-de-fumaca`, `seda`, `eclipse`, `metal`, `galaxia`.

## 33. Faixa de letreiro (`faixa-de-letreiro`)

**Fundamentos:** sobreposição, continuidade, contraste.

O inverso do Letreiro atrás: o título corre numa faixa de ponta a ponta POR CIMA do objeto, cortado nas bordas (pode andar devagar, como letreiro). Uma faixa escura atrás garante a leitura.

**Geometria**
- Título de uma linha, maior que a tela (cortado nas bordas), 64 → 130 px.
- Faixa escura de 45% atrás do texto.
- Objeto centrado atrás da faixa.
- Se andar: 20 a 40 px/s, para com movimento reduzido.

**Caminho do olho:** objeto → faixa → frase → botão.

**No celular:** Faixa mais baixa; mesmo princípio.

**Fundos que combinam:** `eclipse`, `anel-de-fumaca`, `bolha-de-vidro`, `buraco-negro`, `aneis-neon`, `lua`.

## 34. Quatro cantos (`quatro-cantos`)

**Fundamentos:** enquadramento, tensão nos cantos, centro vazio.

O objeto no centro e quatro blocos pequenos de informação presos nos cantos, com cantoneiras finas. Tem cara de catálogo técnico ou de exposição.

**Geometria**
- Objeto centrado, raio 26% da altura.
- Quatro blocos de 2 linhas pequenas nos cantos, a 1 margem das bordas.
- Cantoneiras de 16 px nos quatro cantos.
- Título curto logo abaixo do objeto.

**Caminho do olho:** objeto → título → cantos → botão.

**No celular:** Blocos dos cantos ficam menores; título embaixo do objeto.

**Fundos que combinam:** `globo-de-pontos`, `orbitas`, `lua`, `bolha-de-vidro`, `prisma`, `microscopio`.

## 35. Selo (`selo`)

**Fundamentos:** fechamento, radial, rotação.

Uma frase curta corre em círculo em volta do objeto, como um selo ou um carimbo (pode girar devagar). O título de verdade fica embaixo.

**Geometria**
- Anel de texto com raio 1,35× o do objeto.
- Frase do anel em maiúsculas espaçadas (+0,2em), é a única exceção para maiúsculas.
- Giro: uma volta a cada 30 a 60 s; parado com movimento reduzido.
- Título abaixo do selo.

**Caminho do olho:** anel → objeto → título → botão.

**No celular:** Mesmo selo, menor.

**Fundos que combinam:** `orbes-vidro`, `eclipse`, `bolha-de-vidro`, `lua`, `globo-de-pontos`, `aneis-oceano`.

## 36. Prancheta (`prancheta`)

**Fundamentos:** grade, precisão, anotação.

O objeto apresentado como desenho técnico: grade fina ao fundo, cotas com medidas e uma nota puxada por uma linha. Passa engenharia, rigor, produto bem feito.

**Geometria**
- Grade de 48 px a 5% de opacidade.
- Cotas de 1,5 px com terminais; números em fonte mono.
- Uma ou duas notas com linha de chamada.
- Título no alto à esquerda, pequeno (56 px).

**Caminho do olho:** título → objeto → nota → botão.

**No celular:** Grade de 30 px; uma cota só.

**Fundos que combinam:** `prisma`, `cubos-isometricos`, `malha-triangular`, `guilhoche`, `geada`, `contornos`.

# Seções

## 37. Alternância (`alternancia`)

**Fundamentos:** ritmo, padrão Z, variação.

Blocos de texto e objeto que trocam de lado a cada linha, desenhando um Z na rolagem. O objeto muda de enquadramento a cada vez (perto, longe, cortado), para não virar repetição.

**Geometria**
- Cada bloco ocupa 50 a 70% da altura da tela.
- Texto alinhado para fora (à esquerda no bloco da esquerda, à direita no da direita).
- No máximo 3 blocos seguidos; depois mude de planta.

**Caminho do olho:** texto → objeto → objeto → texto (Z).

**No celular:** Tudo empilhado: texto, objeto, texto, objeto.

**Fundos que combinam:** `orbes-vidro`, `bolha-de-vidro`, `seda`, `lua`.

## 38. Rolagem presa (`rolagem-presa`)

**Fundamentos:** âncora, sequência, continuidade.

O objeto fica preso de um lado enquanto os passos ou argumentos rolam do outro, e ele muda de estado a cada passo (gira, troca de cor, acende uma parte). É o jeito de contar um processo sem cards.

**Geometria**
- Coluna presa com 5 de 12 colunas, position: sticky a 12% do topo.
- Cada passo ocupa ≈ 70% da altura da tela.
- O objeto reage ao passo visível (IntersectionObserver).

**Caminho do olho:** objeto → passo 1 → passo 2 → passo 3.

**No celular:** O objeto fica preso no alto, menor; os passos rolam embaixo.

**Fundos que combinam:** `seda`, `anel-de-fumaca`, `globo-de-pontos`, `orbitas`.

## 39. Citação (`citacao`)

**Fundamentos:** hierarquia, respiro, voz.

Uma frase forte (de cliente real, do fundador ou do método) em serifa itálica enorme, com aspas grandes e muito espaço em volta. Uma pessoa falando vale mais que três depoimentos pequenos.

**Geometria**
- Frase de no máximo 20 palavras, 40 → 76 px.
- Aspas com o dobro do corpo, penduradas para fora da margem.
- Autor em texto pequeno, com cargo; nunca inventado.

**Caminho do olho:** aspas → frase → autor.

**No celular:** Aspas em cima, frase em 4 linhas.

**Fundos que combinam:** `neblina`, `seda`, `vazamento-de-luz`.

## 40. Número (`numero`)

**Fundamentos:** contraste de escala, foco, contexto.

Um único número enorme, com uma frase que diz o que ele significa. É o contrário da fileira de três números: um dado forte, explicado, em vez de três soltos.

**Geometria**
- Número com 300 px no computador (tabular, peso 400).
- Frase ao lado, 3 linhas, dizendo de onde vem o número.
- Fonte do dado em texto pequeno, sempre.

**Caminho do olho:** número → frase → fonte.

**No celular:** Número em cima, frase embaixo.

**Fundos que combinam:** `pulso`, `equalizador`, `onda-de-voz`.

## 41. Comparação (`comparacao`)

**Fundamentos:** contraste, interação, prova.

Antes e depois na mesma moldura, com um divisor que a pessoa arrasta. Mostra a transformação (a escala bagunçada virando escala limpa) em vez de prometer.

**Geometria**
- Moldura com 83% da largura, raio 24 px.
- Divisor de 2 px com alça redonda de 52 px (área de toque).
- Teclado: setas movem o divisor; tem rótulo para leitor de tela.

**Caminho do olho:** antes → divisor → depois → título.

**No celular:** Mesma moldura, vertical.

**Fundos que combinam:** `seda`, `grade-iluminada`.

## 42. Índice (`indice`)

**Fundamentos:** lista, ritmo vertical, descoberta.

Serviços ou produtos como um índice de revista: número grande, nome, linha fina entre eles. Ao passar o mouse, a imagem do item aparece flutuando perto do cursor.

**Geometria**
- Linhas de 1 px a 18%; cada item com 140 px de altura.
- Número em 64 px, nome em 40 px.
- Imagem flutuante de 180 px, só com mouse (no toque, a imagem fica fixa na linha).

**Caminho do olho:** número → nome → imagem.

**No celular:** Lista sem imagem flutuante; a imagem aparece ao tocar.

**Fundos que combinam:** `seda`, `neblina`.

## 43. Trilho (`trilho`)

**Fundamentos:** continuidade, descoberta, corte na borda.

Itens numa fila horizontal que passa da borda da tela, convidando a arrastar. O corte na borda mostra que tem mais. Bom para portfólio, cases, produtos.

**Geometria**
- Itens de 340 px com 40 px de espaço; o último visível cortado pela metade.
- Rolagem com scroll-snap; setas de vidro no canto.
- No toque, arrasta com o dedo; no teclado, Tab passa item a item.

**Caminho do olho:** título → primeiro item → os seguintes.

**No celular:** Um item e meio por tela.

**Fundos que combinam:** `seda`, `orbes-vidro`.

## 44. Bento (`bento`)

**Fundamentos:** grade modular, proximidade, hierarquia por área.

Uma grade de caixas de tamanhos diferentes, como uma marmita japonesa: a caixa maior tem o principal, as menores completam. A área de cada caixa diz a importância.

**Geometria**
- Grade de 12 colunas, espaço de 24 px, raio 26 px.
- Uma caixa domina (≈ 40% da área).
- Nunca caixas todas iguais; no máximo 6 caixas.
- Superfície da caixa no estilo escolhido (vidro, clay, plano).

**Caminho do olho:** caixa maior → a do lado → a de baixo.

**No celular:** Caixa grande em cima; as outras em pares.

**Fundos que combinam:** `seda`, `aurora`, `neblina`.

## 45. Escada (`escada`)

**Fundamentos:** diagonal, progressão, chegada.

Os passos descem em diagonal, cada um um degrau abaixo e à direita do anterior, e terminam no objeto (o resultado). A forma já conta que é um caminho.

**Geometria**
- 4 passos no máximo, cada degrau a 1/4 da largura e 1/5 da altura.
- Número grande, título curto, uma frase.
- O objeto no fim da escada, embaixo à direita.

**Caminho do olho:** passo 1 → 2 → 3 → 4 → resultado.

**No celular:** Escada mais íngreme, com recuo de 50 px por passo.

**Fundos que combinam:** `orbes-vidro`, `lua`, `bolha-de-vidro`.

## 46. Retorno (`retorno`)

**Fundamentos:** fechamento, repetição do tema, peso embaixo.

A chamada final traz de volta o objeto da primeira tela, agora nascendo da base como um sol. A página fecha onde começou; o convite fica acima.

**Geometria**
- Objeto com centro abaixo da tela (≈ 110% da altura), raio 47% da altura.
- Título e botões centrados no terço de cima.
- Mesmo fundo e mesmas cores da abertura.

**Caminho do olho:** título → botões → objeto.

**No celular:** Mesmo princípio, objeto menor.

**Fundos que combinam:** `seda`, `lua`, `eclipse`, `crepusculo`.

## 47. Cinco e sete (`cinco-sete`)

**Fundamentos:** assimetria, coluna presa, leitura.

Título e contexto numa coluna presa à esquerda (5 de 12 colunas), perguntas ou detalhes em lista aberta à direita (7 colunas). A assimetria 5/7 é mais viva que 6/6.

**Geometria**
- Coluna da esquerda com position: sticky.
- Lista com linhas de 1 px e itens que abrem (details/summary).
- Seta de 20 px; área de toque da linha inteira.

**Caminho do olho:** título → primeira pergunta → resposta aberta.

**No celular:** Coluna vira cabeçalho; lista embaixo.

**Fundos que combinam:** `neblina`, `seda`.

## 48. Voz (`voz`)

**Fundamentos:** foco único, rosto, confiança.

Um depoimento só, em tela cheia: a fala em serifa grande à esquerda e o rosto da pessoa à direita, dentro da luz. Só com cliente real e autorizado; sem foto, fica só a fala.

**Geometria**
- Fala de até 35 palavras, 34 → 64 px, serifa itálica.
- Foto circular de 380 px com a luz atrás.
- Nome, cargo e empresa em texto pequeno.

**Caminho do olho:** fala → rosto → nome.

**No celular:** Rosto em cima, menor; fala embaixo.

**Fundos que combinam:** `seda`, `neblina`, `vazamento-de-luz`.
