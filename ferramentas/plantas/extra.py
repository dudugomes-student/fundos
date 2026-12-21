# Plantas novas (carregado pelo gera.py antes do render). Coordenadas: computador 1440×900, celular 390×844.

def cel(s, x, y, w, h, r=18, rot=None):
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="rgba(255,255,255,.03)" stroke="rgba(255,255,255,.22)" stroke-width="1.5"/>')
    if rot: s.rot(x+14, y+26, rot)

def vert(s, x, y, h, larg, tam, op=.95):
    # título girado 90° (barras verticais)
    s.add(f'<rect x="{x}" y="{y}" width="{tam*.58:.0f}" height="{h:.0f}" rx="5" fill="#fff" opacity="{op}"/>')

# 17 Letreiro atrás do objeto (referência Cacau Origem)
def d17(s):
    s.titulo(720, 96, 1260, 1, 250)
    s.linha(0, 306, 1440, 306, "base das letras", 1250, 296)
    s.path("M-40 330 L560 300 Q640 300 700 380 L760 470 Q820 520 900 420 L960 330 Q1010 285 1100 290 L1480 300 L1480 640 L1100 620 Q980 600 900 560 Q800 520 720 560 Q640 610 560 640 L-40 690Z", op=.8)
    s.rot(560, 690, "o objeto passa NA FRENTE das letras")
    s.titulo(72, 690, 460, 2, 58, al="e", serif=True)
    s.botao(1368, 722, 240, 58, "s", "d")
    s.nav(); s.olho([(720, 200), (720, 470), (260, 740), (1248, 751)])
def m17(s):
    s.titulo(195, 96, 360, 1, 96)
    s.path("M-20 200 L170 190 Q195 230 220 190 L410 200 L410 380 L220 370 Q195 400 170 370 L-20 380Z", op=.8)
    s.titulo(24, 560, 300, 2, 34, al="e", serif=True)
    s.botao(24, 700, 342, 48, "s")
    s.nav(); s.olho([(195, 135), (195, 290), (120, 590), (195, 724)])
planta(slug="letreiro-atras", nome="Letreiro atrás do objeto", d=d17, m=m17,
  fund=["sobreposição", "profundidade", "escala extrema"],
  ideia="Uma palavra gigante ocupa o alto da tela e o objeto passa na frente da parte de baixo das letras. A sobreposição cria três planos (fundo, letras, objeto) e dá profundidade sem 3D. A frase em serifa itálica e o botão fecham os cantos de baixo.",
  geo=["Uma palavra só, de margem a margem: ≈ 17vw (250 px em 1440), 86% da largura.", "O objeto cobre de 25 a 35% da altura das letras, pela base.", "Frase em serifa itálica no canto de baixo à esquerda, 2 linhas.", "Botão no canto de baixo à direita, na mesma linha de base da frase."],
  olho="palavra → objeto → frase → botão", cel="Palavra a 24vw no topo; o objeto cruza logo abaixo; frase e botão empilhados embaixo.",
  fundos=["seda", "fitas", "cetim", "oleo", "marmore-de-luz", "fogo"], ref="A referência que você mandou (Cacau Origem).")

# 18 Texto-janela
def d18(s):
    W, H = 1440, 900
    s.add('<clipPath id="tj18"><rect x="96" y="210" width="1248" height="150" rx="6"/><rect x="96" y="390" width="1000" height="150" rx="6"/></clipPath>')
    s.add('<g clip-path="url(#tj18)">'); s.path("M0 150 C500 120 900 260 1440 150 L1440 600 L0 600Z", borda=False, op=.95); s.add('</g>')
    s.rot(100, 200, "o objeto só aparece DENTRO das letras")
    s.frase(720, 640, 460, 2, 20); s.botao(720, 730, 190, 52, "s", "c")
    s.nav(); s.olho([(720, 290), (600, 460), (720, 655), (720, 756)])
def m18(s):
    s.add('<clipPath id="tj18m"><rect x="24" y="200" width="342" height="90" rx="4"/><rect x="24" y="310" width="280" height="90" rx="4"/><rect x="24" y="420" width="320" height="90" rx="4"/></clipPath>')
    s.add('<g clip-path="url(#tj18m)">'); s.path("M0 180 C120 260 260 160 390 300 L390 520 L0 520Z", borda=False, op=.95); s.add('</g>')
    s.frase(195, 580, 300, 2, 16); s.botao(195, 680, 220, 48, "s", "c")
    s.nav(); s.olho([(195, 245), (160, 360), (195, 592), (195, 704)])
planta(slug="texto-janela", nome="Texto-janela", d=d18, m=m18,
  fund=["figura e fundo", "recorte", "contraste de área"],
  ideia="As letras são janelas: o fundo é liso e o objeto de luz só aparece dentro do desenho das letras. O título vira a imagem. Funciona com palavras curtas e letra pesada.",
  geo=["Título em 2 linhas de ≈ 15vw, peso 700 a 900 (exceção à regra do peso 400: aqui a letra é a janela).", "Fundo fora das letras liso e escuro.", "Frase e botão centrados abaixo, pequenos.", "Implementação: background-clip: text com o canvas do fundo, ou máscara SVG com o texto."],
  olho="letras (o objeto) → frase → botão", cel="Três linhas de letra cheia; mesmo princípio.",
  fundos=["seda", "plasma", "galaxia", "marmore-de-luz", "crepusculo", "aquarela"], ref="")

# 19 Pódio
def d19(s):
    s.add('<ellipse cx="720" cy="760" rx="360" ry="54" fill="rgba(255,255,255,.05)" stroke="rgba(255,255,255,.25)" stroke-width="1.5"/>')
    s.add('<path d="M360 760 L360 900 L1080 900 L1080 760" fill="rgba(255,255,255,.03)" stroke="rgba(255,255,255,.18)" stroke-width="1.5"/>')
    s.circ(720, 560, 190)
    s.linha(300, 760, 1140, 760, "base (palco)", 1150, 750)
    s.titulo(720, 120, 620, 2, 84); s.frase(140, 560, 300, 3, 18, al="e"); s.botao(1300, 600, 190, 52, "s", "d")
    s.nav(); s.olho([(720, 170), (720, 560), (290, 580), (1205, 626)])
def m19(s):
    s.add('<ellipse cx="195" cy="640" rx="150" ry="26" fill="rgba(255,255,255,.05)" stroke="rgba(255,255,255,.25)" stroke-width="1.2"/>')
    s.circ(195, 520, 100)
    s.titulo(195, 100, 320, 3, 40); s.frase(195, 700, 300, 2, 15); s.botao(195, 770, 220, 48, "s", "c")
    s.nav(); s.olho([(195, 150), (195, 520), (195, 712), (195, 794)])
planta(slug="podio", nome="Pódio", d=d19, m=m19,
  fund=["base e estabilidade", "palco", "simetria"],
  ideia="O objeto pousa num pódio de luz (elipse e degrau), como um produto em vitrine. O título fica acima como uma marquise; frase e botão nas laterais, na altura do objeto.",
  geo=["Elipse da base a 84% da altura, 50% da largura.", "Objeto centrado logo acima da base, ≈ 42% da altura.", "Título centrado no topo, 2 linhas.", "Frase à esquerda e botão à direita, alinhados ao centro do objeto."],
  olho="título → objeto → frase → botão", cel="Título em cima, objeto no pódio, texto embaixo.",
  fundos=["orbes-vidro", "bolha-de-vidro", "lua", "eclipse", "metal", "cromo-holografico"], ref="")

# 20 Coluna de leitura
def d20(s):
    s.elip(720, 450, 700, 380, borda=False, op=.45)
    s.calma_ret(440, 150, 560, 640)
    s.linha(440, 72, 440, 900); s.linha(1000, 72, 1000, 900); s.rot(1010, 140, "coluna de 60ch")
    s.titulo(470, 180, 500, 2, 64, al="e")
    for k in range(3): s.frase(470, 360 + k * 110, 500, 3, 17, al="e")
    s.botao(470, 720, 180, 48, "s")
    s.nav(); s.olho([(600, 220), (600, 380), (600, 600), (560, 744)])
def m20(s):
    s.elip(195, 420, 260, 380, borda=False, op=.45)
    s.titulo(24, 110, 320, 3, 40, al="e")
    for k in range(4): s.frase(24, 280 + k * 100, 340, 3, 15, al="e")
    s.botao(24, 720, 200, 48, "s")
    s.nav(); s.olho([(150, 150), (150, 300), (150, 600), (124, 744)])
planta(slug="coluna-de-leitura", nome="Coluna de leitura", d=d20, m=m20,
  fund=["medida de linha", "eixo central", "calma"],
  ideia="Um manifesto: uma coluna estreita de texto no centro, com o objeto de luz desfocado atrás da tela inteira. Serve para marcas que vendem pelo texto (consultoria, método).",
  geo=["Coluna de 52 a 62 caracteres por linha, centrada.", "Título alinhado à esquerda dentro da coluna.", "Objeto muito desfocado e a 45% de opacidade.", "Zona calma retangular atrás da coluna, preto a 55%."],
  olho="título → primeiro parágrafo → texto → botão", cel="A coluna vira a largura da tela; o objeto fica.",
  fundos=["neblina", "nuvens", "aurora", "vazamento-de-luz", "seda", "respiracao"], ref="")

# 21 Em L
def d21(s):
    s.path("M0 72 L1440 72 L1440 900 L980 900 L980 420 L0 420Z", op=.55)
    s.linha(980, 420, 980, 900); s.linha(0, 420, 980, 420, "L", 20, 410)
    s.titulo(72, 480, 760, 2, 96, al="e"); s.frase(72, 700, 420, 2, 18, al="e"); s.botao(72, 790, 190, 52)
    s.nav(); s.olho([(1210, 300), (380, 530), (280, 714), (167, 816)])
def m21(s):
    s.path("M0 60 L390 60 L390 844 L300 844 L300 380 L0 380Z", op=.55)
    s.titulo(24, 420, 260, 3, 40, al="e"); s.frase(24, 610, 250, 3, 15, al="e"); s.botao(24, 760, 200, 48)
    s.nav(); s.olho([(195, 200), (140, 460), (130, 626), (124, 784)])
planta(slug="em-l", nome="Em L", d=d21, m=m21,
  fund=["assimetria", "enquadramento parcial", "peso visual"],
  ideia="O objeto ocupa um L (faixa de cima e coluna da direita) e abraça o texto, que fica no quadrado de baixo à esquerda. O texto ganha um canto protegido e a tela fica assimétrica mas equilibrada.",
  geo=["Faixa de cima até 47% da altura; coluna da direita a partir de 68% da largura.", "Texto alinhado à margem, no quadrado vazio.", "Título 2 linhas, 44 → 96 px."],
  olho="objeto → título → frase → botão", cel="A coluna do L fica estreita (23% da largura).",
  fundos=["arcos-cromados", "seda", "pilares-fundidos", "cortina", "listras-dobradas", "fitas"], ref="")

# 22 Escala dramática
def d22(s):
    s.circ(820, 520, 640)
    s.calma_ret(40, 640, 420, 230)
    s.titulo(72, 690, 360, 2, 40, al="e"); s.frase(72, 790, 320, 1, 15, al="e"); s.botao(72, 822, 150, 40, "s")
    s.rot(900, 130, "objeto ocupa ≈ 85% da tela")
    s.nav(); s.olho([(820, 400), (220, 715), (160, 796), (147, 842)])
def m22(s):
    s.circ(230, 360, 320)
    s.calma_ret(12, 630, 300, 190)
    s.titulo(24, 650, 260, 2, 30, al="e"); s.frase(24, 730, 260, 1, 14, al="e"); s.botao(24, 770, 150, 40, "s")
    s.nav(); s.olho([(230, 330), (120, 670), (120, 736), (99, 790)])
planta(slug="escala-dramatica", nome="Escala dramática", d=d22, m=m22,
  fund=["contraste de escala", "ponto de entrada", "corte"],
  ideia="O objeto é enorme e sai da tela; o texto é pequeno e fica num canto calmo. O contraste de tamanho dá impacto e o canto pequeno vira a porta de entrada.",
  geo=["Objeto com raio de 70% da altura, centro deslocado para a direita, cortado pela borda.", "Título pequeno (30 → 40 px), no canto de baixo à esquerda.", "Zona calma retangular só no canto do texto."],
  olho="objeto → título → frase → botão", cel="Objeto ocupa o alto e vaza pelas bordas; texto pequeno no pé.",
  fundos=["buraco-negro", "lua", "galaxia", "bolha-de-vidro", "eclipse", "globo-de-pontos"], ref="")

# 23 Díptico
def d23(s):
    s.add('<rect x="720" y="72" width="720" height="828" fill="rgba(154,127,232,.06)"/>')
    s.circ(1010, 470, 280)
    s.linha(720, 72, 720, 900, "divisão", 730, 880)
    s.rot(660, 440, "invade 8%")
    s.titulo(72, 330, 560, 2, 88, al="e"); s.frase(72, 540, 440, 2, 19, al="e"); s.botao(72, 630, 200, 52)
    s.nav(); s.olho([(320, 380), (1010, 470), (270, 555), (172, 656)])
def m23(s):
    s.add('<rect x="0" y="60" width="390" height="380" fill="rgba(154,127,232,.06)"/>'); s.circ(195, 260, 150)
    s.linha(0, 440, 390, 440)
    s.titulo(24, 480, 320, 2, 42, al="e"); s.frase(24, 600, 300, 2, 15, al="e"); s.botao(24, 690, 210, 48)
    s.nav(); s.olho([(195, 260), (150, 510), (130, 612), (129, 714)])
planta(slug="diptico", nome="Díptico", d=d23, m=m23,
  fund=["divisão", "contraste", "equilíbrio simétrico"],
  ideia="A tela se divide em duas metades: texto de um lado, objeto do outro, cada uma com seu tom. Para não virar modelo pronto, o objeto invade a metade do texto em 8%, costurando as duas.",
  geo=["Divisão exata em 50%.", "Metade do objeto com tom 1 degrau acima do fundo.", "Objeto com raio de 31% da altura, invadindo 8% da outra metade.", "Texto centrado na vertical da metade dele."],
  olho="título → objeto → frase → botão", cel="As metades viram em cima e embaixo (objeto em cima).",
  fundos=["bolha-de-vidro", "orbes-vidro", "metal", "anel-de-fumaca", "seda", "cromo-holografico"], ref="")

# 24 Tríptico
def d24(s):
    for x in (480, 960): s.linha(x, 72, x, 900)
    s.add('<rect x="480" y="72" width="480" height="828" fill="rgba(154,127,232,.05)"/>')
    s.path("M560 900 Q720 140 880 900Z", op=.7)
    s.titulo(720, 380, 1200, 1, 120)
    s.frase(240, 760, 320, 2, 16); s.botao(1200, 770, 180, 48, "s", "c")
    s.rot(490, 100, "3 painéis")
    s.nav(); s.olho([(720, 450), (720, 700), (240, 772), (1200, 794)])
def m24(s):
    for x in (130, 260): s.linha(x, 60, x, 844)
    s.path("M150 844 Q195 220 240 844Z", op=.7)
    s.titulo(195, 330, 360, 1, 64); s.frase(195, 700, 300, 2, 15); s.botao(195, 770, 200, 48, "s", "c")
    s.nav(); s.olho([(195, 370), (195, 600), (195, 712), (195, 794)])
planta(slug="triptico", nome="Tríptico", d=d24, m=m24,
  fund=["ritmo de três", "simetria", "eixo"],
  ideia="Três painéis verticais iguais; o objeto sobe no painel do meio e o título atravessa os três, amarrando tudo. Os painéis laterais seguram texto e botão.",
  geo=["Três colunas de 1/3, linhas de 1 px a 10%.", "Objeto vertical no painel central, da base até 25% da altura.", "Título de uma linha cruzando os três painéis, 64 → 120 px."],
  olho="título → objeto → frase → botão", cel="As linhas ficam como guias finas; título ocupa a largura.",
  fundos=["feixes", "pilares-fundidos", "raios-de-sol", "fogo", "incenso", "anel-de-fumaca"], ref="")

# 25 Horizonte alto
def d25(s):
    s.circ(1080, 170, 90)
    s.path("M0 300 C400 280 900 320 1440 296 L1440 900 L0 900Z", op=.35, borda=False)
    s.linha(0, 300, 1440, 300, "horizonte · 33%", 1200, 290)
    s.titulo(72, 380, 820, 2, 104, al="e"); s.frase(72, 620, 460, 2, 19, al="e"); s.botao(72, 710, 200, 52)
    s.nav(); s.olho([(1080, 170), (420, 440), (300, 635), (172, 736)])
def m25(s):
    s.circ(280, 150, 50); s.path("M0 260 C120 250 260 270 390 256 L390 844 L0 844Z", op=.35, borda=False)
    s.linha(0, 260, 390, 260)
    s.titulo(24, 320, 340, 3, 44, al="e"); s.frase(24, 500, 300, 3, 16, al="e"); s.botao(24, 640, 210, 48)
    s.nav(); s.olho([(280, 150), (150, 360), (130, 520), (129, 664)])
planta(slug="horizonte-alto", nome="Horizonte alto", d=d25, m=m25,
  fund=["linha do horizonte", "terços", "peso embaixo"],
  ideia="O horizonte sobe para o terço de cima. No céu fica um objeto pequeno (sol, lua, orbe); o texto grande vive no chão, embaixo. É o inverso do Horizonte e passa sensação de amplidão.",
  geo=["Horizonte a 33% da altura.", "Objeto pequeno (raio 10% da altura) no ponto forte de cima à direita.", "Texto alinhado à margem, a partir de 42%.", "O chão pode ter textura leve; o céu fica vazio."],
  olho="objeto → título → frase → botão", cel="Horizonte a 31%; mesmo princípio.",
  fundos=["dunas", "mar", "crepusculo", "lua", "cordilheira", "horizonte-neon"], ref="")

# 26 Curva S
def d26(s):
    s.path("M-40 80 C500 60 380 470 720 450 S980 840 1480 820 L1480 900 C960 920 900 540 700 560 S420 180 -40 220Z", op=.65)
    s.rot(560, 330, "linha de beleza (S)")
    s.titulo(1368, 140, 560, 2, 84, al="d"); s.frase(72, 640, 400, 2, 18, al="e"); s.botao(72, 740, 200, 52)
    s.nav(); s.olho([(1100, 190), (720, 500), (270, 655), (172, 766)])
def m26(s):
    s.path("M-20 120 C200 100 120 420 195 420 S260 760 410 740 L410 844 C220 860 200 520 180 500 S120 220 -20 240Z", op=.65)
    s.titulo(366, 110, 260, 2, 36, al="d"); s.frase(24, 600, 220, 3, 15, al="e"); s.botao(24, 760, 200, 48)
    s.nav(); s.olho([(280, 140), (195, 430), (110, 620), (124, 784)])
planta(slug="curva-s", nome="Curva S", d=d26, m=m26,
  fund=["linha sinuosa (Hogarth)", "movimento", "bolsões"],
  ideia="O objeto desenha um S pela tela e cria dois bolsões vazios: o título fica no de cima à direita, frase e botão no de baixo à esquerda. A curva leva o olho de um ao outro.",
  geo=["S de canto a canto, faixa com 14% da altura.", "Título alinhado à direita no bolsão de cima.", "Frase e botão alinhados à esquerda no bolsão de baixo.", "Nada cruza a curva."],
  olho="título → curva → frase → botão", cel="O S fica vertical; bolsões em cima à direita e embaixo à esquerda.",
  fundos=["fitas", "seda", "correnteza", "vento", "fumaca", "cetim"], ref="")

# 27 Leque
def d27(s):
    for k in range(9):
        a = math.radians(-90 + k * 11.25); s.add(f'<line x1="0" y1="900" x2="{1500*math.cos(a)+0:.0f}" y2="{900+1500*math.sin(a):.0f}" stroke="#d9ccff" stroke-width="1.4" opacity=".4"/>')
    s.add(f'<g filter="url(#bl{s.uid})"><circle cx="0" cy="900" r="220" fill="{LUZ}" opacity=".8"/></g>')
    s.calma_ret(820, 120, 560, 420)
    s.titulo(1368, 160, 520, 2, 84, al="d"); s.frase(1368, 380, 420, 2, 18, al="d"); s.botao(1368, 470, 200, 52, "s", "d")
    s.nav(); s.olho([(60, 840), (500, 500), (1100, 210), (1100, 393), (1268, 496)])
def m27(s):
    for k in range(7):
        a = math.radians(-90 + k * 15); s.add(f'<line x1="0" y1="844" x2="{700*math.cos(a):.0f}" y2="{844+700*math.sin(a):.0f}" stroke="#d9ccff" stroke-width="1.2" opacity=".4"/>')
    s.add(f'<g filter="url(#bl{s.uid})"><circle cx="0" cy="844" r="120" fill="{LUZ}" opacity=".8"/></g>')
    s.titulo(366, 110, 300, 3, 40, al="d"); s.frase(366, 300, 260, 2, 15, al="d"); s.botao(366, 380, 200, 48, "s", "d")
    s.nav(); s.olho([(40, 800), (200, 500), (250, 150), (250, 312), (266, 404)])
planta(slug="leque", nome="Leque", d=d27, m=m27,
  fund=["radiação", "direção", "contrapeso"],
  ideia="A luz nasce num canto de baixo e se abre em raios; o texto fica no canto oposto, alinhado à direita. Os raios apontam para o texto.",
  geo=["Fonte de luz no canto (0, 100%), raio de brilho 24% da altura.", "8 a 10 raios finos, de 11° em 11°.", "Bloco de texto no quadrante oposto, alinhado à direita."],
  olho="fonte de luz → raios → título → frase → botão", cel="Mesmo canto; menos raios.",
  fundos=["raios-de-sol", "feixes", "vazamento-de-luz", "fibra-otica", "hiperespaco", "cone-de-cor"], ref="")

# 28 Camadas
def d28(s):
    s.circ(980, 380, 380, borda=False, op=.25)
    s.circ(1120, 560, 200, op=.55)
    s.circ(840, 640, 90)
    s.rot(1050, 120, "3 planos: longe (grande, desfocado) · meio · perto (pequeno, nítido)")
    s.titulo(72, 300, 600, 2, 92, al="e"); s.frase(72, 520, 420, 2, 18, al="e"); s.botao(72, 610, 200, 52)
    s.nav(); s.olho([(840, 640), (360, 350), (270, 535), (172, 636)])
def m28(s):
    s.circ(250, 250, 200, borda=False, op=.25); s.circ(300, 330, 100, op=.55); s.circ(200, 380, 45)
    s.titulo(24, 500, 320, 2, 42, al="e"); s.frase(24, 620, 300, 2, 15, al="e"); s.botao(24, 710, 210, 48)
    s.nav(); s.olho([(200, 380), (150, 530), (130, 632), (129, 734)])
planta(slug="camadas", nome="Camadas", d=d28, m=m28,
  fund=["profundidade por escala", "desfoque", "paralaxe"],
  ideia="Três versões do objeto em três distâncias: a de trás grande e desfocada, a do meio, a da frente pequena e nítida. Na rolagem, cada camada anda numa velocidade (paralaxe leve).",
  geo=["Plano de trás: raio 42% da altura, opacidade 25%, muito desfocado.", "Plano do meio: raio 22%, opacidade 55%.", "Plano da frente: raio 10%, nítido.", "Paralaxe máxima de 40 px; nada com movimento reduzido."],
  olho="objeto da frente → título → frase → botão", cel="Camadas empilhadas no alto; texto embaixo.",
  fundos=["bokeh", "orbes-vidro", "bolhas", "campo-estrelas", "vaga-lumes", "champanhe"], ref="")

# 29 Repetição
def d29(s):
    for k, r in enumerate([150, 120, 95, 72, 52]):
        s.circ(260 + k * 250, 560, r, op=.75 - k * .1)
    s.rot(240, 760, "ritmo: o mesmo objeto, diminuindo")
    s.titulo(72, 160, 720, 2, 88, al="e"); s.botao(1368, 200, 200, 52, "s", "d")
    s.nav(); s.olho([(400, 210), (260, 560), (1010, 560), (1268, 226)])
def m29(s):
    for k, r in enumerate([80, 62, 48, 36]):
        s.circ(195, 300 + k * 140, r, op=.75 - k * .12)
    s.titulo(24, 90, 340, 2, 40, al="e"); s.botao(24, 770, 342, 48, "s")
    s.nav(); s.olho([(150, 130), (195, 300), (195, 720), (195, 794)])
planta(slug="repeticao", nome="Repetição", d=d29, m=m29,
  fund=["ritmo", "progressão", "semelhança (Gestalt)"],
  ideia="O mesmo objeto repetido numa fila, diminuindo de tamanho: vira uma sequência, uma história (fases, etapas, crescimento). O título fica acima.",
  geo=["5 objetos em fila horizontal, raio caindo em ≈ 20% a cada um.", "Espaço entre centros constante.", "Título em cima à esquerda; botão em cima à direita.", "Pode animar em sequência na entrada (100 ms entre um e outro)."],
  olho="título → primeiro objeto → fila → botão", cel="A fila fica vertical.",
  fundos=["orbes-vidro", "bolhas", "lua", "orbitas", "aneis-neon", "pulso"], ref="")

# 30 Espelho
def d30(s):
    s.circ(720, 300, 200)
    s.add(f'<g opacity=".35" transform="translate(0 900) scale(1 -1) translate(0 0)"><g filter="url(#bl{s.uid})"><circle cx="720" cy="300" r="200" fill="url(#lg{s.uid})"/></g></g>')
    s.linha(0, 500, 1440, 500, "eixo do reflexo · 56%", 1200, 490)
    s.titulo(720, 470, 900, 1, 64); s.frase(720, 640, 420, 2, 17); s.botao(720, 740, 180, 48, "s", "c")
    s.nav(); s.olho([(720, 300), (720, 505), (720, 655), (720, 764)])
def m30(s):
    s.circ(195, 260, 110)
    s.add(f'<g opacity=".35" transform="translate(0 860) scale(1 -1)"><g filter="url(#bl{s.uid})"><circle cx="195" cy="260" r="110" fill="url(#lg{s.uid})"/></g></g>')
    s.linha(0, 430, 390, 430)
    s.titulo(195, 405, 330, 1, 40); s.frase(195, 640, 300, 2, 15); s.botao(195, 740, 200, 48, "s", "c")
    s.nav(); s.olho([(195, 260), (195, 430), (195, 652), (195, 764)])
planta(slug="espelho", nome="Espelho", d=d30, m=m30,
  fund=["simetria de reflexo", "eixo horizontal", "calma"],
  ideia="O objeto e o reflexo dele, mais fraco, dos dois lados de uma linha d'água; o título fica exatamente sobre o eixo. Muito calmo e luxuoso.",
  geo=["Eixo do reflexo a 56% da altura.", "Reflexo com 35% da opacidade e um pouco mais desfocado.", "Título de uma linha centrado no eixo.", "Frase e botão abaixo, dentro do reflexo."],
  olho="objeto → título no eixo → frase → botão", cel="Eixo a 51%.",
  fundos=["lua", "eclipse", "mar", "piscina", "anel-de-fumaca", "orbes-vidro"], ref="")

# 31 Corredor
def d31(s):
    vx, vy = 1050, 430
    for x, y in [(0, 72), (0, 900), (1440, 72), (1440, 900), (0, 300), (0, 650), (400, 900), (400, 72), (1440, 300), (1440, 650)]:
        s.add(f'<line x1="{x}" y1="{y}" x2="{vx}" y2="{vy}" stroke="#d9ccff" stroke-width="1.3" opacity=".35"/>')
    s.add(f'<rect x="{vx-60}" y="{vy-40}" width="120" height="80" fill="none" stroke="#d9ccff" opacity=".5"/>')
    s.add(f'<g filter="url(#bl{s.uid})"><rect x="{vx-50}" y="{vy-32}" width="100" height="64" fill="{LUZ}" opacity=".85"/></g>')
    s.rot(vx + 70, vy - 50, "ponto de fuga no terço direito")
    s.titulo(72, 330, 540, 2, 84, al="e"); s.frase(72, 530, 400, 2, 18, al="e"); s.botao(72, 620, 200, 52)
    s.nav(); s.olho([(320, 380), (600, 420), (vx, vy), (172, 646)])
def m31(s):
    vx, vy = 260, 300
    for x, y in [(0, 60), (0, 560), (390, 60), (390, 560)]:
        s.add(f'<line x1="{x}" y1="{y}" x2="{vx}" y2="{vy}" stroke="#d9ccff" stroke-width="1.2" opacity=".35"/>')
    s.add(f'<g filter="url(#bl{s.uid})"><rect x="{vx-30}" y="{vy-20}" width="60" height="40" fill="{LUZ}" opacity=".85"/></g>')
    s.titulo(24, 600, 320, 2, 40, al="e"); s.frase(24, 700, 300, 2, 15, al="e"); s.botao(24, 772, 210, 48)
    s.nav(); s.olho([(vx, vy), (150, 630), (130, 712), (129, 796)])
planta(slug="corredor", nome="Corredor", d=d31, m=m31,
  fund=["perspectiva de um ponto", "profundidade", "destino"],
  ideia="Um corredor em perspectiva com o ponto de fuga no terço direito, onde está a luz (o destino). O texto fica à esquerda, na parede mais próxima.",
  geo=["Ponto de fuga em (73%, 48%).", "Linhas de fuga dos cantos e das bordas.", "Luz retangular no fim do corredor.", "Texto alinhado à margem, entre 36% e 72% da altura."],
  olho="título → corredor → luz → botão", cel="Ponto de fuga em cima; texto embaixo.",
  fundos=["tunel-grade", "hiperespaco", "horizonte-neon", "feixes", "grade-iluminada", "chuva-de-dados"], ref="")

# 32 Lombada
def d32(s):
    vert(s, 72, 110, 720, 0, 150)
    s.rot(170, 130, "título girado 90°")
    s.circ(820, 430, 300)
    s.frase(1368, 700, 420, 2, 18, al="d"); s.botao(1368, 790, 200, 52, "s", "d")
    s.nav(); s.olho([(115, 470), (820, 430), (1150, 714), (1268, 816)])
def m32(s):
    vert(s, 24, 90, 560, 0, 70)
    s.circ(240, 320, 130)
    s.frase(366, 640, 250, 3, 15, al="d"); s.botao(366, 772, 210, 48, "s", "d")
    s.nav(); s.olho([(44, 360), (240, 320), (260, 660), (261, 796)])
planta(slug="lombada", nome="Lombada", d=d32, m=m32,
  fund=["eixo vertical", "surpresa de leitura", "margem ativa"],
  ideia="O título corre na vertical pela margem esquerda, como a lombada de um livro, e deixa o resto da tela para o objeto. Funciona com uma palavra só (o nome da marca, por exemplo).",
  geo=["Título de uma palavra girado 90°, da barra até 88% da altura, ≈ 150 px de corpo.", "Objeto centrado no espaço que sobra.", "Frase e botão alinhados à direita, embaixo.", "Leitores de tela leem normal (o giro é só visual)."],
  olho="título vertical → objeto → frase → botão", cel="Mantém a lombada mais fina (70 px).",
  fundos=["bolha-de-vidro", "anel-de-fumaca", "seda", "eclipse", "metal", "galaxia"], ref="")

# 33 Faixa de letreiro
def d33(s):
    s.circ(720, 470, 330)
    s.add('<rect x="0" y="400" width="1440" height="140" fill="rgba(0,0,0,.45)"/>')
    s.titulo(720, 405, 1500, 1, 130)
    s.rot(20, 392, "faixa de texto passa NA FRENTE do objeto")
    s.frase(720, 640, 420, 2, 17); s.botao(720, 730, 190, 52, "s", "c")
    s.nav(); s.olho([(720, 180), (720, 470), (720, 655), (720, 756)])
def m33(s):
    s.circ(195, 380, 160); s.add('<rect x="0" y="345" width="390" height="70" fill="rgba(0,0,0,.45)"/>')
    s.titulo(195, 348, 420, 1, 64)
    s.frase(195, 600, 300, 2, 15); s.botao(195, 700, 200, 48, "s", "c")
    s.nav(); s.olho([(195, 240), (195, 380), (195, 612), (195, 724)])
planta(slug="faixa-de-letreiro", nome="Faixa de letreiro", d=d33, m=m33,
  fund=["sobreposição", "continuidade", "contraste"],
  ideia="O inverso do Letreiro atrás: o título corre numa faixa de ponta a ponta POR CIMA do objeto, cortado nas bordas (pode andar devagar, como letreiro). Uma faixa escura atrás garante a leitura.",
  geo=["Título de uma linha, maior que a tela (cortado nas bordas), 64 → 130 px.", "Faixa escura de 45% atrás do texto.", "Objeto centrado atrás da faixa.", "Se andar: 20 a 40 px/s, para com movimento reduzido."],
  olho="objeto → faixa → frase → botão", cel="Faixa mais baixa; mesmo princípio.",
  fundos=["eclipse", "anel-de-fumaca", "bolha-de-vidro", "buraco-negro", "aneis-neon", "lua"], ref="")

# 34 Quatro cantos
def d34(s):
    s.circ(720, 470, 230)
    for (x, y, al) in [(72, 120, "e"), (1368, 120, "d"), (72, 800, "e"), (1368, 800, "d")]:
        s.nota(x if al == "e" else x - 220, y, 220, 2)
    s.titulo(720, 740, 460, 1, 48); s.botao(1368, 836, 150, 40, "s", "d")
    s.add('<path d="M60 100 L60 84 L76 84 M1380 100 L1380 84 L1364 84 M60 860 L60 876 L76 876 M1380 860 L1380 876 L1364 876" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="1.5"/>')
    s.nav(); s.olho([(720, 470), (720, 770), (180, 130), (1293, 856)])
def m34(s):
    s.circ(195, 400, 130)
    for (x, y) in [(24, 100), (216, 100), (24, 740), (216, 740)]: s.nota(x, y, 150, 2)
    s.titulo(195, 600, 300, 1, 34); s.botao(195, 790, 200, 44, "s", "c")
    s.nav(); s.olho([(195, 400), (195, 620), (90, 112), (195, 812)])
planta(slug="quatro-cantos", nome="Quatro cantos", d=d34, m=m34,
  fund=["enquadramento", "tensão nos cantos", "centro vazio"],
  ideia="O objeto no centro e quatro blocos pequenos de informação presos nos cantos, com cantoneiras finas. Tem cara de catálogo técnico ou de exposição.",
  geo=["Objeto centrado, raio 26% da altura.", "Quatro blocos de 2 linhas pequenas nos cantos, a 1 margem das bordas.", "Cantoneiras de 16 px nos quatro cantos.", "Título curto logo abaixo do objeto."],
  olho="objeto → título → cantos → botão", cel="Blocos dos cantos ficam menores; título embaixo do objeto.",
  fundos=["globo-de-pontos", "orbitas", "lua", "bolha-de-vidro", "prisma", "microscopio"], ref="")

# 35 Selo
def d35(s):
    s.circ(720, 430, 190)
    s.add('<circle cx="720" cy="430" r="260" fill="none" stroke="#fff" stroke-width="10" stroke-dasharray="26 12" opacity=".75"/>')
    s.rot(1000, 200, "texto em círculo em volta do objeto")
    s.titulo(720, 730, 560, 1, 56); s.botao(720, 820, 180, 48, "s", "c")
    s.nav(); s.olho([(720, 170), (720, 430), (720, 760), (720, 844)])
def m35(s):
    s.circ(195, 360, 110); s.add('<circle cx="195" cy="360" r="150" fill="none" stroke="#fff" stroke-width="7" stroke-dasharray="16 8" opacity=".75"/>')
    s.titulo(195, 580, 320, 2, 34); s.botao(195, 730, 200, 48, "s", "c")
    s.nav(); s.olho([(195, 210), (195, 360), (195, 610), (195, 754)])
planta(slug="selo", nome="Selo", d=d35, m=m35,
  fund=["fechamento", "radial", "rotação"],
  ideia="Uma frase curta corre em círculo em volta do objeto, como um selo ou um carimbo (pode girar devagar). O título de verdade fica embaixo.",
  geo=["Anel de texto com raio 1,35× o do objeto.", "Frase do anel em maiúsculas espaçadas (+0,2em), é a única exceção para maiúsculas.", "Giro: uma volta a cada 30 a 60 s; parado com movimento reduzido.", "Título abaixo do selo."],
  olho="anel → objeto → título → botão", cel="Mesmo selo, menor.",
  fundos=["orbes-vidro", "eclipse", "bolha-de-vidro", "lua", "globo-de-pontos", "aneis-oceano"], ref="")

# 36 Prancheta
def d36(s):
    for x in range(0, 1440, 48): s.add(f'<line x1="{x}" y1="72" x2="{x}" y2="900" stroke="rgba(255,255,255,.05)"/>')
    for y in range(72, 900, 48): s.add(f'<line x1="0" y1="{y}" x2="1440" y2="{y}" stroke="rgba(255,255,255,.05)"/>')
    s.circ(900, 470, 220)
    s.add('<path d="M680 740 L1120 740 M680 730 L680 750 M1120 730 L1120 750 M1180 250 L1180 690 M1170 250 L1190 250 M1170 690 L1190 690" stroke="#fff" stroke-width="1.5" opacity=".7"/>')
    s.rot(860, 770, "440 mm"); s.rot(1196, 475, "440 mm")
    s.add('<line x1="760" y1="330" x2="560" y2="230" stroke="#fff" stroke-width="1.2" opacity=".6"/><circle cx="760" cy="330" r="4" fill="#fff"/>')
    s.nota(400, 210, 150, 2)
    s.titulo(72, 120, 420, 2, 56, al="e"); s.frase(72, 720, 360, 2, 16, al="e"); s.botao(72, 800, 190, 48)
    s.nav(); s.olho([(280, 150), (900, 470), (475, 222), (167, 824)])
def m36(s):
    for x in range(0, 390, 30): s.add(f'<line x1="{x}" y1="60" x2="{x}" y2="844" stroke="rgba(255,255,255,.05)"/>')
    for y in range(60, 844, 30): s.add(f'<line x1="0" y1="{y}" x2="390" y2="{y}" stroke="rgba(255,255,255,.05)"/>')
    s.circ(210, 420, 120); s.add('<path d="M90 570 L330 570 M90 562 L90 578 M330 562 L330 578" stroke="#fff" stroke-width="1.3" opacity=".7"/>')
    s.titulo(24, 100, 320, 2, 34, al="e"); s.frase(24, 640, 300, 2, 14, al="e"); s.botao(24, 740, 200, 44)
    s.nav(); s.olho([(150, 130), (210, 420), (130, 652), (124, 762)])
planta(slug="prancheta", nome="Prancheta", d=d36, m=m36,
  fund=["grade", "precisão", "anotação"],
  ideia="O objeto apresentado como desenho técnico: grade fina ao fundo, cotas com medidas e uma nota puxada por uma linha. Passa engenharia, rigor, produto bem feito.",
  geo=["Grade de 48 px a 5% de opacidade.", "Cotas de 1,5 px com terminais; números em fonte mono.", "Uma ou duas notas com linha de chamada.", "Título no alto à esquerda, pequeno (56 px)."],
  olho="título → objeto → nota → botão", cel="Grade de 30 px; uma cota só.",
  fundos=["prisma", "cubos-isometricos", "malha-triangular", "guilhoche", "geada", "contornos"], ref="")

# ---------- seções de conteúdo ----------
def secao(slug, nome, d, m, fund, ideia, geo, olho, celtxt, fundos):
    planta(slug=slug, nome=nome, d=d, m=m, fund=fund, ideia=ideia, geo=geo, olho=olho, cel=celtxt, fundos=fundos, ref="", cat="Seções")

def dS1(s):
    s.titulo(72, 120, 520, 2, 56, al="e"); s.frase(72, 280, 420, 3, 17, al="e")
    s.circ(1040, 230, 150)
    s.linha(0, 470, 1440, 470)
    s.circ(400, 690, 150)
    s.titulo(1368, 560, 520, 2, 56, al="d"); s.frase(1368, 720, 420, 3, 17, al="d")
    s.olho([(300, 160), (1040, 230), (400, 690), (1100, 600)])
def mS1(s):
    s.titulo(24, 60, 320, 2, 32, al="e"); s.frase(24, 150, 300, 3, 14, al="e"); s.circ(195, 320, 90)
    s.linha(0, 430, 390, 430)
    s.circ(195, 540, 90); s.titulo(24, 660, 320, 2, 32, al="e"); s.frase(24, 750, 300, 3, 14, al="e")
    s.olho([(150, 90), (195, 320), (195, 540), (150, 690)])
secao("alternancia", "Alternância", dS1, mS1, ["ritmo", "padrão Z", "variação"],
  "Blocos de texto e objeto que trocam de lado a cada linha, desenhando um Z na rolagem. O objeto muda de enquadramento a cada vez (perto, longe, cortado), para não virar repetição.",
  ["Cada bloco ocupa 50 a 70% da altura da tela.", "Texto alinhado para fora (à esquerda no bloco da esquerda, à direita no da direita).", "No máximo 3 blocos seguidos; depois mude de planta."],
  "texto → objeto → objeto → texto (Z)", "Tudo empilhado: texto, objeto, texto, objeto.", ["orbes-vidro", "bolha-de-vidro", "seda", "lua"])

def dS2(s):
    s.add('<rect x="72" y="120" width="560" height="660" rx="24" fill="rgba(255,255,255,.03)" stroke="rgba(255,255,255,.22)" stroke-width="1.5"/>')
    s.circ(352, 450, 200); s.rot(90, 110, "fica parado (sticky) enquanto o texto rola")
    for k in range(3):
        y = 140 + k * 260; s.titulo(760, y, 520, 1, 40, al="e"); s.frase(760, y + 70, 520, 3, 16, al="e")
    s.add('<path d="M1360 140 L1360 860" stroke="rgba(255,255,255,.3)" stroke-dasharray="4 8"/>')
    s.olho([(352, 450), (900, 170), (900, 430), (900, 690)])
def mS2(s):
    s.add('<rect x="24" y="70" width="342" height="260" rx="18" fill="rgba(255,255,255,.03)" stroke="rgba(255,255,255,.22)"/>'); s.circ(195, 200, 100)
    for k in range(3):
        y = 380 + k * 150; s.titulo(24, y, 300, 1, 26, al="e"); s.frase(24, y + 40, 330, 3, 13, al="e")
    s.olho([(195, 200), (120, 395), (120, 545), (120, 695)])
secao("rolagem-presa", "Rolagem presa", dS2, mS2, ["âncora", "sequência", "continuidade"],
  "O objeto fica preso de um lado enquanto os passos ou argumentos rolam do outro, e ele muda de estado a cada passo (gira, troca de cor, acende uma parte). É o jeito de contar um processo sem cards.",
  ["Coluna presa com 5 de 12 colunas, position: sticky a 12% do topo.", "Cada passo ocupa ≈ 70% da altura da tela.", "O objeto reage ao passo visível (IntersectionObserver)."],
  "objeto → passo 1 → passo 2 → passo 3", "O objeto fica preso no alto, menor; os passos rolam embaixo.", ["seda", "anel-de-fumaca", "globo-de-pontos", "orbitas"])

def dS3(s):
    s.elip(1100, 450, 400, 300, borda=False, op=.35)
    s.add('<text x="100" y="330" font-size="260" fill="#fff" opacity=".9" font-family="Georgia,serif">“</text>')
    s.titulo(200, 300, 1000, 3, 76, al="e", serif=True)
    s.frase(200, 610, 260, 1, 16, al="e"); s.nota(200, 650, 200, 1)
    s.olho([(150, 250), (600, 380), (330, 620)])
def mS3(s):
    s.add('<text x="20" y="230" font-size="130" fill="#fff" opacity=".9" font-family="Georgia,serif">“</text>')
    s.titulo(24, 230, 340, 4, 40, al="e", serif=True); s.frase(24, 440, 200, 1, 14, al="e")
    s.olho([(50, 170), (195, 300), (120, 446)])
secao("citacao", "Citação", dS3, mS3, ["hierarquia", "respiro", "voz"],
  "Uma frase forte (de cliente real, do fundador ou do método) em serifa itálica enorme, com aspas grandes e muito espaço em volta. Uma pessoa falando vale mais que três depoimentos pequenos.",
  ["Frase de no máximo 20 palavras, 40 → 76 px.", "Aspas com o dobro do corpo, penduradas para fora da margem.", "Autor em texto pequeno, com cargo; nunca inventado."],
  "aspas → frase → autor", "Aspas em cima, frase em 4 linhas.", ["neblina", "seda", "vazamento-de-luz"])

def dS4(s):
    s.titulo(72, 220, 620, 1, 300, al="e")
    s.frase(800, 300, 520, 3, 22, al="e"); s.nota(800, 430, 300, 2)
    s.linha(760, 220, 760, 520)
    s.circ(1250, 720, 120, op=.45)
    s.olho([(380, 330), (1000, 320), (900, 440)])
def mS4(s):
    s.titulo(24, 140, 340, 1, 150, al="e"); s.frase(24, 360, 330, 4, 17, al="e")
    s.olho([(195, 220), (150, 380)])
secao("numero", "Número", dS4, mS4, ["contraste de escala", "foco", "contexto"],
  "Um único número enorme, com uma frase que diz o que ele significa. É o contrário da fileira de três números: um dado forte, explicado, em vez de três soltos.",
  ["Número com 300 px no computador (tabular, peso 400).", "Frase ao lado, 3 linhas, dizendo de onde vem o número.", "Fonte do dado em texto pequeno, sempre."],
  "número → frase → fonte", "Número em cima, frase embaixo.", ["pulso", "equalizador", "onda-de-voz"])

def dS5(s):
    s.add('<rect x="120" y="140" width="1200" height="620" rx="24" fill="rgba(255,255,255,.04)"/>')
    s.add('<rect x="720" y="140" width="600" height="620" fill="rgba(154,127,232,.12)"/>')
    s.add('<line x1="720" y1="140" x2="720" y2="760" stroke="#fff" stroke-width="2"/><circle cx="720" cy="450" r="26" fill="#fff"/>')
    s.rot(160, 180, "antes"); s.rot(1250, 180, "depois")
    s.titulo(720, 800, 600, 1, 40)
    s.olho([(300, 450), (720, 450), (1100, 450), (720, 820)])
def mS5(s):
    s.add('<rect x="24" y="100" width="342" height="460" rx="18" fill="rgba(255,255,255,.04)"/><rect x="195" y="100" width="171" height="460" fill="rgba(154,127,232,.12)"/>')
    s.add('<line x1="195" y1="100" x2="195" y2="560" stroke="#fff" stroke-width="2"/><circle cx="195" cy="330" r="18" fill="#fff"/>')
    s.titulo(195, 600, 320, 2, 28)
    s.olho([(100, 330), (195, 330), (300, 330), (195, 620)])
secao("comparacao", "Comparação", dS5, mS5, ["contraste", "interação", "prova"],
  "Antes e depois na mesma moldura, com um divisor que a pessoa arrasta. Mostra a transformação (a escala bagunçada virando escala limpa) em vez de prometer.",
  ["Moldura com 83% da largura, raio 24 px.", "Divisor de 2 px com alça redonda de 52 px (área de toque).", "Teclado: setas movem o divisor; tem rótulo para leitor de tela."],
  "antes → divisor → depois → título", "Mesma moldura, vertical.", ["seda", "grade-iluminada"])

def dS6(s):
    for k in range(5):
        y = 140 + k * 140
        s.add(f'<line x1="72" y1="{y}" x2="1368" y2="{y}" stroke="rgba(255,255,255,.18)"/>')
        s.titulo(72, y + 28, 90, 1, 64, al="e"); s.titulo(260, y + 40, 560, 1, 40, al="e")
    s.circ(1100, 470, 90); s.rot(1000, 400, "a imagem segue o cursor na linha ativa")
    s.olho([(120, 200), (450, 210), (450, 490), (1100, 470)])
def mS6(s):
    for k in range(5):
        y = 90 + k * 140; s.add(f'<line x1="24" y1="{y}" x2="366" y2="{y}" stroke="rgba(255,255,255,.18)"/>')
        s.titulo(24, y + 20, 50, 1, 40, al="e"); s.titulo(100, y + 30, 240, 1, 26, al="e")
    s.olho([(50, 130), (200, 140), (200, 420)])
secao("indice", "Índice", dS6, mS6, ["lista", "ritmo vertical", "descoberta"],
  "Serviços ou produtos como um índice de revista: número grande, nome, linha fina entre eles. Ao passar o mouse, a imagem do item aparece flutuando perto do cursor.",
  ["Linhas de 1 px a 18%; cada item com 140 px de altura.", "Número em 64 px, nome em 40 px.", "Imagem flutuante de 180 px, só com mouse (no toque, a imagem fica fixa na linha)."],
  "número → nome → imagem", "Lista sem imagem flutuante; a imagem aparece ao tocar.", ["seda", "neblina"])

def dS7(s):
    s.titulo(72, 120, 500, 2, 56, al="e")
    for k in range(5):
        x = 72 + k * 380; cel(s, x, 330, 340, 440, 22)
        s.circ(x + 170, 470, 70, op=.6); s.frase(x + 30, 640, 260, 2, 15, al="e")
    s.botao(1368, 170, 52, 52, "s", "d"); s.botao(1300, 170, 52, 52, "s", "d")
    s.rot(1180, 800, "continua → (rolagem lateral)")
    s.olho([(280, 170), (240, 470), (620, 470), (1000, 470)])
def mS7(s):
    s.titulo(24, 80, 320, 2, 32, al="e")
    for k in range(2):
        x = 24 + k * 300; cel(s, x, 240, 280, 420, 18); s.circ(x + 140, 380, 60, op=.6)
    s.olho([(150, 110), (164, 380), (440, 380)])
secao("trilho", "Trilho", dS7, mS7, ["continuidade", "descoberta", "corte na borda"],
  "Itens numa fila horizontal que passa da borda da tela, convidando a arrastar. O corte na borda mostra que tem mais. Bom para portfólio, cases, produtos.",
  ["Itens de 340 px com 40 px de espaço; o último visível cortado pela metade.", "Rolagem com scroll-snap; setas de vidro no canto.", "No toque, arrasta com o dedo; no teclado, Tab passa item a item."],
  "título → primeiro item → os seguintes", "Um item e meio por tela.", ["seda", "orbes-vidro"])

def dS8(s):
    cel(s, 72, 110, 760, 470, 26, "grande: o principal"); s.circ(452, 345, 150)
    cel(s, 856, 110, 512, 220, 26); s.frase(886, 170, 400, 3, 16, al="e")
    cel(s, 856, 354, 244, 226, 26); cel(s, 1124, 354, 244, 226, 26)
    cel(s, 72, 604, 400, 220, 26); cel(s, 496, 604, 872, 220, 26); s.titulo(526, 680, 600, 1, 48, al="e")
    s.olho([(452, 345), (1100, 200), (900, 700)])
def mS8(s):
    cel(s, 24, 70, 342, 280, 20); s.circ(195, 210, 90)
    cel(s, 24, 366, 165, 160, 20); cel(s, 201, 366, 165, 160, 20); cel(s, 24, 542, 342, 200, 20)
    s.olho([(195, 210), (106, 446), (195, 640)])
secao("bento", "Bento", dS8, mS8, ["grade modular", "proximidade", "hierarquia por área"],
  "Uma grade de caixas de tamanhos diferentes, como uma marmita japonesa: a caixa maior tem o principal, as menores completam. A área de cada caixa diz a importância.",
  ["Grade de 12 colunas, espaço de 24 px, raio 26 px.", "Uma caixa domina (≈ 40% da área).", "Nunca caixas todas iguais; no máximo 6 caixas.", "Superfície da caixa no estilo escolhido (vidro, clay, plano)."],
  "caixa maior → a do lado → a de baixo", "Caixa grande em cima; as outras em pares.", ["seda", "aurora", "neblina"])

def dS9(s):
    for k in range(4):
        x, y = 72 + k * 300, 140 + k * 160
        s.titulo(x, y, 60, 1, 56, al="e"); s.titulo(x + 90, y + 10, 260, 1, 32, al="e"); s.frase(x + 90, y + 60, 240, 2, 14, al="e")
    s.add('<path d="M110 220 L1100 700" stroke="rgba(255,255,255,.25)" stroke-dasharray="6 8"/>')
    s.circ(1260, 760, 90)
    s.olho([(100, 170), (400, 330), (700, 490), (1000, 650), (1260, 760)])
def mS9(s):
    for k in range(4):
        x, y = 24 + k * 50, 90 + k * 170
        s.titulo(x, y, 40, 1, 40, al="e"); s.titulo(x + 60, y + 6, 180, 1, 24, al="e"); s.frase(x + 60, y + 44, 180, 2, 12, al="e")
    s.olho([(44, 110), (94, 280), (144, 450), (194, 620)])
secao("escada", "Escada", dS9, mS9, ["diagonal", "progressão", "chegada"],
  "Os passos descem em diagonal, cada um um degrau abaixo e à direita do anterior, e terminam no objeto (o resultado). A forma já conta que é um caminho.",
  ["4 passos no máximo, cada degrau a 1/4 da largura e 1/5 da altura.", "Número grande, título curto, uma frase.", "O objeto no fim da escada, embaixo à direita."],
  "passo 1 → 2 → 3 → 4 → resultado", "Escada mais íngreme, com recuo de 50 px por passo.", ["orbes-vidro", "lua", "bolha-de-vidro"])

def dS10(s):
    s.circ(720, 980, 420)
    s.titulo(720, 220, 820, 2, 84); s.botoes(720, 470, 52)
    s.linha(0, 560, 1440, 560, "o objeto volta nascendo da base", 980, 550)
    s.olho([(720, 270), (720, 495), (720, 760)])
def mS10(s):
    s.circ(195, 900, 220)
    s.titulo(195, 200, 330, 3, 40); s.botao(195, 420, 300, 48, "p", "c"); s.botao(195, 480, 300, 48, "s", "c")
    s.olho([(195, 250), (195, 445), (195, 720)])
secao("retorno", "Retorno", dS10, mS10, ["fechamento", "repetição do tema", "peso embaixo"],
  "A chamada final traz de volta o objeto da primeira tela, agora nascendo da base como um sol. A página fecha onde começou; o convite fica acima.",
  ["Objeto com centro abaixo da tela (≈ 110% da altura), raio 47% da altura.", "Título e botões centrados no terço de cima.", "Mesmo fundo e mesmas cores da abertura."],
  "título → botões → objeto", "Mesmo princípio, objeto menor.", ["seda", "lua", "eclipse", "crepusculo"])

def dS11(s):
    s.titulo(72, 140, 460, 2, 56, al="e"); s.frase(72, 300, 380, 3, 16, al="e")
    s.rot(80, 600, "coluna presa (5/12)")
    for k in range(5):
        y = 140 + k * 130; s.add(f'<line x1="640" y1="{y}" x2="1368" y2="{y}" stroke="rgba(255,255,255,.18)"/>')
        s.titulo(640, y + 36, 520, 1, 28, al="e"); s.add(f'<path d="M1340 {y+50} l10 10 l10 -10" stroke="#fff" fill="none" stroke-width="2"/>')
    s.frase(640, 230, 620, 3, 15, al="e")
    s.olho([(250, 180), (900, 180), (900, 250), (900, 430)])
def mS11(s):
    s.titulo(24, 70, 320, 2, 32, al="e")
    for k in range(5):
        y = 200 + k * 110; s.add(f'<line x1="24" y1="{y}" x2="366" y2="{y}" stroke="rgba(255,255,255,.18)"/>'); s.titulo(24, y + 30, 280, 1, 20, al="e")
    s.olho([(150, 100), (150, 236), (150, 346)])
secao("cinco-sete", "Cinco e sete", dS11, mS11, ["assimetria", "coluna presa", "leitura"],
  "Título e contexto numa coluna presa à esquerda (5 de 12 colunas), perguntas ou detalhes em lista aberta à direita (7 colunas). A assimetria 5/7 é mais viva que 6/6.",
  ["Coluna da esquerda com position: sticky.", "Lista com linhas de 1 px e itens que abrem (details/summary).", "Seta de 20 px; área de toque da linha inteira."],
  "título → primeira pergunta → resposta aberta", "Coluna vira cabeçalho; lista embaixo.", ["neblina", "seda"])

def dS12(s):
    s.elip(1080, 460, 380, 380, borda=False, op=.3)
    s.add('<circle cx="1080" cy="460" r="190" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.3)" stroke-width="1.5"/>')
    s.rot(1000, 690, "foto real (se houver)")
    s.titulo(72, 220, 760, 4, 64, al="e", serif=True); s.frase(72, 560, 260, 1, 16, al="e"); s.nota(72, 600, 200, 1)
    s.olho([(400, 300), (1080, 460), (200, 566)])
def mS12(s):
    s.add('<circle cx="195" cy="200" r="90" fill="rgba(255,255,255,.06)" stroke="rgba(255,255,255,.3)"/>')
    s.titulo(24, 340, 340, 5, 34, al="e", serif=True); s.frase(24, 560, 200, 1, 14, al="e")
    s.olho([(195, 200), (195, 400), (124, 566)])
secao("voz", "Voz", dS12, mS12, ["foco único", "rosto", "confiança"],
  "Um depoimento só, em tela cheia: a fala em serifa grande à esquerda e o rosto da pessoa à direita, dentro da luz. Só com cliente real e autorizado; sem foto, fica só a fala.",
  ["Fala de até 35 palavras, 34 → 64 px, serifa itálica.", "Foto circular de 380 px com a luz atrás.", "Nome, cargo e empresa em texto pequeno."],
  "fala → rosto → nome", "Rosto em cima, menor; fala embaixo.", ["seda", "neblina", "vazamento-de-luz"])

for p in PL: p.setdefault("cat", "Primeira tela")
