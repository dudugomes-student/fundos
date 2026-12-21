#!/usr/bin/env python3
"""Gera a galeria de plantas de composição (estilo Objeto de luz) e o plantas.md."""
import json, math, html, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
REPO = AQUI.parents[1]

VERDE = "#2fd36b"      # caminho do olho
AMBAR = "#f2c14e"      # zona calma
GUIA = "rgba(255,255,255,.30)"
LUZ = "#9a7fe8"
LUZ2 = "#d9ccff"

# ---------- primitivas ----------
class S:
    def __init__(s, W, H, barra, uid):
        s.W, s.H, s.barra, s.uid, s.c = W, H, barra, uid, []
        s.marg = 72 if W > 600 else 24
    def add(s, x): s.c.append(x)

    # objeto de luz: forma desfocada + borda fina brilhante
    def luz(s, forma, borda=True, op=.6):
        s.add(f'<g filter="url(#bl{s.uid})" opacity="{op}">{forma.replace("FILL", f"url(#lg{s.uid})")}</g>')
        if borda:
            s.add(f'<g fill="none" stroke="{LUZ2}" stroke-width="1.6" opacity=".7">{forma.replace("FILL", "none")}</g>')
    def circ(s, cx, cy, r, **k):
        s.luz(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="FILL"/>', **k)
    def elip(s, cx, cy, rx, ry, **k):
        s.luz(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="FILL"/>', **k)
    def path(s, d, **k):
        s.luz(f'<path d="{d}" fill="FILL"/>', **k)
    def anel(s, cx, cy, r, w):
        s.add(f'<g filter="url(#bl{s.uid})" opacity=".75"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{LUZ}" stroke-width="{w}"/></g>')
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r-w*.35}" fill="none" stroke="{LUZ2}" stroke-width="1.6" opacity=".8"/>')
        s.add(f'<circle cx="{cx}" cy="{cy}" r="{r+w*.35}" fill="none" stroke="{LUZ2}" stroke-width="1" opacity=".45"/>')
    def raios(s, vx, vy, n=18):
        W, H = s.W, s.H
        pts = []
        per = 2 * (W + H)
        for i in range(n):
            t = (i + .5) / n * per
            if t < W: p = (t, 0)
            elif t < W + H: p = (W, t - W)
            elif t < 2 * W + H: p = (2 * W + H - t, H)
            else: p = (0, per - t)
            pts.append(p)
        for x, y in pts:
            s.add(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{vx}" y2="{vy}" stroke="{LUZ2}" stroke-width="1.4" opacity=".45"/>')
        s.add(f'<g filter="url(#bl{s.uid})"><circle cx="{vx}" cy="{vy}" r="{min(W,H)*.12:.0f}" fill="{LUZ}" opacity=".8"/></g>')

    # texto
    def titulo(s, x, y, w, linhas, tam, al="c", serif=False, recuo=0):
        h = tam * (.46 if serif else .58)
        larg = [1, .8, .9, .7]
        for i in range(linhas):
            ww = w * larg[i % 4]
            xx = x - ww / 2 if al == "c" else (x - ww if al == "d" else x + (recuo if i == 1 else 0))
            yy = y + i * tam * .98 + tam * .2
            op = .95 if not (serif and i == 1) else .55
            rx = 8 if serif else 5
            s.add(f'<rect x="{xx:.0f}" y="{yy:.0f}" width="{ww:.0f}" height="{h:.0f}" rx="{rx:.0f}" fill="#fff" opacity="{op}"/>')
        return y + linhas * tam * .98
    def frase(s, x, y, w, linhas, tam, al="c"):
        larg = [1, .86, .93]
        for i in range(linhas):
            ww = w * larg[i % 3]
            xx = x - ww / 2 if al == "c" else (x - ww if al == "d" else x)
            s.add(f'<rect x="{xx:.0f}" y="{y + i*tam*1.5:.0f}" width="{ww:.0f}" height="{tam*.5:.0f}" rx="3" fill="#fff" opacity=".42"/>')
    def botao(s, x, y, w, h, tipo="p", al="e"):
        xx = x - w / 2 if al == "c" else (x - w if al == "d" else x)
        if tipo == "p":
            s.add(f'<rect x="{xx:.0f}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="#fff"/>')
        else:
            s.add(f'<rect x="{xx:.0f}" y="{y}" width="{w}" height="{h}" rx="{h/2}" fill="rgba(255,255,255,.2)"/>')
    def botoes(s, cx, y, h):
        s.botao(cx - 6, y, 210, h, "p", "d"); s.botao(cx + 6, y, 190, h, "s", "e")
    def nota(s, x, y, w, linhas=3):
        for i in range(linhas):
            s.add(f'<rect x="{x}" y="{y+i*24}" width="{w*[1,.92,.6][i%3]:.0f}" height="8" rx="3" fill="#fff" opacity=".35"/>')

    # barra de navegação
    def nav(s):
        W, b, m = s.W, s.barra, s.marg
        s.add(f'<line x1="0" y1="{b}" x2="{W}" y2="{b}" stroke="rgba(255,255,255,.12)"/>')
        s.add(f'<rect x="{m}" y="{b/2-7}" width="{90 if W>600 else 70}" height="14" rx="3" fill="#fff" opacity=".8"/>')
        if W > 600:
            for i in range(3):
                s.add(f'<rect x="{W/2-150+i*110}" y="{b/2-4}" width="80" height="8" rx="3" fill="#fff" opacity=".35"/>')
            s.add(f'<rect x="{W-m-150}" y="{b/2-20}" width="150" height="40" rx="20" fill="none" stroke="rgba(255,255,255,.4)"/>')
        else:
            s.add(f'<rect x="{W-m-110}" y="{b/2-17}" width="110" height="34" rx="17" fill="none" stroke="rgba(255,255,255,.4)"/>')

    # guias
    def linha(s, x1, y1, x2, y2, rot=None, rx=None, ry=None, anc="start", cor=GUIA):
        s.add(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{cor}" stroke-width="1.5" stroke-dasharray="8 7"/>')
        if rot: s.rot(rx if rx is not None else x1 + 8, ry if ry is not None else y1 - 8, rot, anc)
    def rot(s, x, y, t, anc="start", cor="rgba(255,255,255,.62)"):
        fs = 21 if s.W > 600 else 14
        s.add(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{fs}" fill="{cor}" text-anchor="{anc}" font-family="ui-monospace,Menlo,monospace">{html.escape(t)}</text>')
    def calma(s, cx, cy, rx, ry, rot=True):
        s.add(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="rgba(242,193,78,.05)" stroke="{AMBAR}" stroke-width="1.5" stroke-dasharray="3 6" opacity=".9"/>')
    def calma_ret(s, x, y, w, h):
        s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="rgba(242,193,78,.05)" stroke="{AMBAR}" stroke-width="1.5" stroke-dasharray="3 6" opacity=".9"/>')
    def olho(s, pts):
        r = 15 if s.W > 600 else 11
        d = " ".join(("M" if i == 0 else "L") + f"{x:.0f} {y:.0f}" for i, (x, y) in enumerate(pts))
        s.add(f'<path d="{d}" fill="none" stroke="{VERDE}" stroke-width="{3 if s.W>600 else 2.2}" stroke-linejoin="round" stroke-dasharray="1 0" opacity=".9" marker-end="url(#se{s.uid})"/>')
        for i, (x, y) in enumerate(pts):
            s.add(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{VERDE}"/><text x="{x:.0f}" y="{y+r*.36:.0f}" font-size="{r*1.05:.0f}" font-weight="700" fill="#06160c" text-anchor="middle" font-family="system-ui,sans-serif">{i+1}</text>')

    def svg(s, rotulo):
        W, H, u = s.W, s.H, s.uid
        defs = (f'<defs><filter id="bl{u}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{22 if W>600 else 12}"/></filter>'
                f'<radialGradient id="lg{u}"><stop offset="0" stop-color="{LUZ2}"/><stop offset=".55" stop-color="{LUZ}"/><stop offset="1" stop-color="#3b2a8f"/></radialGradient>'
                f'<marker id="se{u}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{VERDE}"/></marker>'
                f'<clipPath id="cp{u}"><rect width="{W}" height="{H}"/></clipPath></defs>')
        return (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{html.escape(rotulo)}" xmlns="http://www.w3.org/2000/svg">{defs}'
                f'<rect width="{W}" height="{H}" fill="#07070c"/><g clip-path="url(#cp{u})">{"".join(s.c)}</g>'
                f'<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="1.5"/></svg>')

# ---------- as plantas ----------
PL = []
def planta(**k):
    PL.append(k); return k

# 1 Horizonte
def d1(s):
    W, H = 1440, 900
    s.path("M0 590 C240 548 420 620 720 584 S1200 540 1440 590 L1440 900 L0 900Z", op=.55)
    s.circ(480, 650, 88); s.circ(960, 612, 88)
    s.calma(720, 300, 430, 230)
    s.linha(0, 558, W, 558, "horizonte · 62% da altura", 1100, 548)
    s.linha(0, 80, 520, 300, "funil", 40, 118); s.linha(W, 80, 920, 300)
    s.titulo(720, 120, 560, 2, 104)
    s.frase(720, 330, 440, 2, 20)
    s.botao(720, 532, 170, 52, "p", "c")
    s.nav(); s.olho([(720, 175), (720, 345), (720, 558), (960, 612)])
def m1(s):
    s.path("M0 575 C120 548 250 600 390 570 L390 844 L0 844Z", op=.55)
    s.circ(290, 650, 52)
    s.calma(195, 330, 175, 200)
    s.linha(0, 557, 390, 557, "horizonte 66%", 10, 547)
    s.titulo(195, 108, 320, 3, 44); s.frase(195, 270, 300, 3, 17)
    s.botao(195, 533, 210, 48, "p", "c")
    s.nav(); s.olho([(195, 150), (195, 290), (195, 557), (290, 650)])
planta(slug="horizonte", nome="Horizonte", d=d1, m=m1,
  fund=["linha do horizonte", "funil", "simetria"],
  ideia="O céu vazio em cima guarda o texto; o objeto vive embaixo do horizonte. O botão pousa exatamente na linha, na fronteira entre o texto e a imagem. O vazio dos lados afunila o olho para a coluna do centro.",
  geo=["Horizonte a 62% da altura (66% no celular).", "Coluna de texto centrada: título de até 560 px de largura, 2 linhas; frase de até 44ch.", "Topo do título a 13% da altura.", "Centro do botão sobre a linha do horizonte.", "Objetos secundários nos terços (1/3 e 2/3 da largura), abaixo do horizonte."],
  olho="título → frase → botão (na linha) → objeto", cel="Horizonte desce para 66%, título em 3 linhas, só um objeto secundário no terço direito.",
  fundos=["campo-de-flores", "dunas", "mar", "cordilheira", "horizonte-neon", "nuvens", "crepusculo", "camadas-de-onda"],
  ref="A referência que você marcou (Savings in Full Bloom).")

# 2 Centro radial
def d2(s):
    s.path("M-50 760 C300 640 520 380 820 330 S1260 260 1500 80 L1500 330 C1250 480 980 470 760 560 S260 880 -50 980Z", op=.6)
    s.calma(720, 423, 450, 170)
    s.linha(720, 72, 720, 900, "eixo de simetria", 730, 120)
    s.linha(0, 423, 1440, 423, "centro óptico · 47%", 1150, 413)
    s.linha(72, 72, 72, 900); s.linha(1368, 72, 1368, 900)
    s.rot(80, 890, "moldura técnica")
    y = s.titulo(720, 225, 640, 2, 104)
    s.frase(720, 461, 520, 2, 20); s.botoes(720, 569, 52)
    s.nav(); s.olho([(720, 285), (720, 476), (720, 595)])
def m2(s):
    s.path("M-30 640 C100 520 220 420 420 300 L420 470 C260 560 120 650 -30 800Z", op=.6)
    s.calma(195, 420, 185, 170)
    s.linha(195, 60, 195, 844)
    s.titulo(195, 285, 330, 3, 44); s.frase(195, 440, 300, 2, 17)
    s.botao(195, 520, 300, 48, "p", "c"); s.botao(195, 580, 300, 48, "s", "c")
    s.nav(); s.olho([(195, 330), (195, 455), (195, 544)])
planta(slug="centro-radial", nome="Centro radial", d=d2, m=m2,
  fund=["simetria", "centro óptico", "figura e fundo"],
  ideia="O objeto ocupa a tela inteira e o texto fica no centro óptico, um pouco acima do meio. Uma zona calma escura atrás do bloco garante a leitura. É a composição E, a da Seda.",
  geo=["Centro do bloco de texto a 47% da altura.", "Título 44 → 104 px, até 15ch, 2 linhas.", "Zona calma: elipse de min(70vw, 900px) × clamp(240px, 36svh, 340px), preto a 66%.", "Espaços título → frase 24–32 px; frase → botões 32–48 px.", "Moldura técnica opcional nas margens (5vw)."],
  olho="título → frase → botões", cel="Título em 3 linhas, botões empilhados com até 340 px de largura, moldura some.",
  fundos=["seda", "funil-de-fios", "anel-de-fumaca", "cetim", "vortice", "plasma", "marmore-de-luz", "fitas"],
  ref="Composição E (demonstração do estilo).")

# 3 Diagonal editorial
def d3(s):
    s.circ(950, 400, 300); s.anel(950, 400, 300, 26)
    s.calma(430, 720, 470, 200)
    s.linha(1440, 0, 0, 900, "pesos em cantos opostos", 1060, 205)
    s.nota(72, 125, 300)
    s.titulo(72, 579, 760, 2, 130, al="e", serif=True, recuo=117)
    s.botao(1368, 785, 200, 52, "s", "d")
    s.nav(); s.olho([(160, 150), (950, 400), (360, 640), (1268, 811)])
def m3(s):
    s.circ(195, 330, 150); s.anel(195, 330, 150, 16)
    s.calma(160, 650, 190, 110)
    s.nota(24, 92, 250)
    s.titulo(24, 588, 330, 2, 60, al="e", serif=True, recuo=54)
    s.botao(24, 737, 180, 48, "s", "e")
    s.nav(); s.olho([(90, 116), (195, 330), (130, 620), (114, 761)])
planta(slug="diagonal-editorial", nome="Diagonal editorial", d=d3, m=m3,
  fund=["equilíbrio assimétrico", "padrão Z", "contraste de escala"],
  ideia="O peso visual se equilibra em cantos opostos: objeto no alto à direita, título enorme em serifa itálica embaixo à esquerda. O olho faz um Z: nota, objeto, título, botão. É a composição F, a da bolha.",
  geo=["Objeto com centro a +16% da largura a partir do meio, a 45% da altura.", "Título serifa itálica 60 → 140 px, a clamp(40px, 7svh, 96px) da base; 2ª linha recuada 0,9em e a 74%.", "Nota no alto à esquerda, 48 px abaixo da barra, até 34ch.", "Botão de vidro no canto de baixo à direita, na base do título."],
  olho="nota → objeto → título → botão (Z)", cel="Objeto centrado no alto; título embaixo à esquerda; botão vai para baixo do título.",
  fundos=["bolha-de-vidro", "buraco-negro", "eclipse", "lua", "orbes-vidro", "galaxia"],
  ref="Composição F (demonstração do estilo).")

# 4 Terços
def d4(s):
    s.circ(980, 340, 360)
    for x in (480, 960): s.linha(x, 0, x, 900)
    for y in (300, 600): s.linha(0, y, 1440, y)
    s.rot(488, 890, "terços"); s.rot(990, 262, "ponto forte")
    s.calma_ret(40, 220, 580, 490)
    s.titulo(72, 250, 520, 3, 88, al="e")
    s.frase(72, 530, 420, 2, 20, al="e"); s.botao(72, 620, 190, 52)
    s.nav(); s.olho([(960, 300), (300, 300), (250, 545), (167, 646)])
def m4(s):
    s.circ(195, 230, 170)
    s.linha(130, 0, 130, 844); s.linha(260, 0, 260, 844); s.linha(0, 281, 390, 281)
    s.titulo(24, 450, 320, 3, 44, al="e"); s.frase(24, 600, 290, 2, 17, al="e"); s.botao(24, 680, 210, 48)
    s.nav(); s.olho([(195, 230), (150, 490), (130, 613), (129, 704)])
planta(slug="tercos", nome="Terços", d=d4, m=m4,
  fund=["regra dos terços", "ponto forte", "alinhamento à esquerda"],
  ideia="O centro do objeto cai no cruzamento dos terços da direita (um ponto forte). O texto ocupa o terço da esquerda, alinhado à margem, e o vazio entre os dois liga um ao outro.",
  geo=["Centro do objeto em (2/3 da largura, 1/3 da altura).", "Raio do objeto ≈ 40% da altura; pode sair pela borda de cima.", "Coluna de texto da margem até 1/3 da largura + 110 px.", "Título 3 linhas, 44 → 88 px; botão alinhado à esquerda com o título."],
  olho="objeto (ponto forte) → título → frase → botão", cel="Objeto em cima, cortado pela borda; texto embaixo, alinhado à esquerda.",
  fundos=["lua", "orbes-vidro", "globo-de-pontos", "buraco-negro", "eclipse", "bolha-de-vidro", "galaxia"],
  ref="")

# 5 Áurea
def d5(s):
    s.circ(890, 344, 260)
    s.linha(890, 0, 890, 900, "0,618", 898, 890)
    s.linha(0, 344, 1440, 344, "0,382", 1370, 334); s.linha(0, 556, 1440, 556, "0,618", 1370, 546)
    s.add('<path d="M890 344 m0 -60 a60 60 0 0 1 60 60 a100 100 0 0 1 -100 100 a160 160 0 0 1 -160 -160 a260 260 0 0 1 260 -260" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="1.5"/>')
    s.titulo(72, 560, 600, 2, 96, al="e")
    s.frase(72, 760, 420, 2, 20, al="e"); s.botao(890, 760, 190, 52)
    s.nav(); s.olho([(890, 344), (370, 610), (300, 775), (985, 786)])
def m5(s):
    s.circ(241, 322, 130)
    s.linha(241, 0, 241, 844); s.linha(0, 322, 390, 322); s.linha(0, 522, 390, 522)
    s.titulo(24, 530, 320, 2, 44, al="e"); s.frase(24, 640, 290, 2, 17, al="e"); s.botao(24, 720, 200, 48)
    s.nav(); s.olho([(241, 322), (150, 560), (130, 653), (124, 744)])
planta(slug="aurea", nome="Áurea", d=d5, m=m5,
  fund=["razão áurea", "espiral", "alinhamento"],
  ideia="O objeto fica no polo da espiral áurea, (0,618 da largura, 0,382 da altura). O título começa abaixo da linha áurea horizontal e o botão se alinha na vertical áurea, sob o objeto.",
  geo=["Centro do objeto em (61,8% L, 38,2% A); raio ≈ 29% da altura.", "Topo do título na linha de 61,8% da altura, alinhado à margem.", "Botão com a borda esquerda na vertical de 61,8%.", "Frase sob o título, até 40ch."],
  olho="objeto → título → frase → botão", cel="Mantém o objeto no ponto áureo do retrato; texto todo à esquerda abaixo de 62%.",
  fundos=["bolha-de-vidro", "galaxia", "eclipse", "buraco-negro", "lua", "vortice"],
  ref="")

# 6 Ponto de fuga
def d6(s):
    s.raios(720, 420, 22)
    s.calma(720, 470, 360, 190)
    s.rot(735, 410, "ponto de fuga")
    s.titulo(720, 340, 520, 2, 72); s.frase(720, 520, 380, 2, 20); s.botao(720, 600, 180, 52, "p", "c")
    s.nav(); s.olho([(80, 150), (420, 290), (720, 380), (720, 535), (720, 626)])
def m6(s):
    s.raios(195, 400, 14)
    s.calma(195, 450, 180, 150)
    s.titulo(195, 350, 300, 2, 44); s.frase(195, 470, 270, 2, 17); s.botao(195, 560, 200, 48, "p", "c")
    s.nav(); s.olho([(30, 120), (195, 380), (195, 485), (195, 584)])
planta(slug="ponto-de-fuga", nome="Ponto de fuga", d=d6, m=m6,
  fund=["perspectiva", "linhas condutoras", "convergência"],
  ideia="Todas as linhas do objeto correm para um ponto, e o título mora nesse ponto. O olho entra por qualquer borda e é levado ao texto sem esforço.",
  geo=["Ponto de fuga no centro óptico (50%, 47%).", "Título médio: 44 → 72 px (menor que no centro radial, para não tapar o ponto).", "Zona calma elíptica em volta do ponto, preto a 66%.", "Nada de elementos nas bordas: elas são a entrada do olho."],
  olho="borda → linhas → título → frase → botão", cel="Ponto de fuga sobe para 47% do retrato; mesmo fluxo.",
  fundos=["tunel-grade", "hiperespaco", "funil-de-fios", "feixes", "raios-de-sol", "horizonte-neon", "vortice"],
  ref="")

# 7 Moldura
def d7(s):
    s.anel(720, 450, 360, 40)
    s.titulo(720, 335, 460, 2, 80); s.frase(720, 510, 340, 2, 20); s.botao(720, 585, 180, 52, "p", "c")
    s.rot(1090, 230, "fechamento")
    s.nav(); s.olho([(720, 90), (720, 380), (720, 525), (720, 611)])
def m7(s):
    s.anel(195, 390, 175, 22)
    s.titulo(195, 320, 270, 3, 38); s.frase(195, 460, 230, 2, 15); s.botao(195, 620, 220, 48, "p", "c")
    s.nav(); s.olho([(195, 215), (195, 355), (195, 472), (195, 644)])
planta(slug="moldura", nome="Moldura", d=d7, m=m7,
  fund=["fechamento (Gestalt)", "enquadramento", "simetria radial"],
  ideia="O objeto é um anel e o título fica dentro dele. A forma fechada isola o texto do resto da tela e funciona como uma moldura de luz.",
  geo=["Anel centrado (50%, 50%), raio ≈ 40% da altura.", "Bloco de texto inteiro dentro de 70% do raio.", "Título 38 → 80 px, 2 linhas.", "Botão dentro do anel no computador; logo abaixo dele no celular."],
  olho="anel → título → frase → botão", cel="Anel menor, título em 3 linhas dentro; botão sai para baixo do anel.",
  fundos=["eclipse", "aneis-neon", "anel-de-fumaca", "buraco-negro", "ondas-concentricas", "aneis-oceano", "orbitas"],
  ref="")

# 8 Banda
def d8(s):
    s.path("M-20 430 C300 340 520 520 760 430 S1200 360 1460 440 L1460 560 C1200 480 980 610 720 540 S260 470 -20 560Z", op=.65)
    s.linha(0, 300, 1440, 300, "1/3", 1400, 290); s.linha(0, 600, 1440, 600, "2/3", 1400, 590)
    s.titulo(720, 120, 620, 2, 88); s.frase(720, 640, 460, 2, 20); s.botao(720, 720, 180, 52, "p", "c")
    s.nav(); s.olho([(720, 170), (240, 460), (1200, 450), (720, 655), (720, 746)])
def m8(s):
    s.path("M-10 360 C120 320 250 420 400 360 L400 450 C250 500 120 420 -10 470Z", op=.65)
    s.titulo(195, 100, 320, 3, 44); s.frase(195, 520, 300, 2, 17); s.botao(195, 610, 220, 48, "p", "c")
    s.nav(); s.olho([(195, 150), (60, 410), (330, 405), (195, 533), (195, 634)])
planta(slug="banda", nome="Banda", d=d8, m=m8,
  fund=["continuidade", "ritmo horizontal", "terços"],
  ideia="O objeto atravessa a tela de ponta a ponta numa faixa, no terço do meio. O título fica acima e a frase com o botão abaixo, como um sanduíche. A faixa dá movimento sem disputar com o texto.",
  geo=["Faixa entre 1/3 e 2/3 da altura, de borda a borda.", "Título acima de 1/3, topo a 13%.", "Frase e botão abaixo de 2/3.", "Nenhum texto em cima da faixa."],
  olho="título → faixa (esquerda → direita) → frase → botão", cel="Faixa mais fina (13% da altura); mesmo empilhamento.",
  fundos=["onda-de-voz", "fitas", "onda-de-pontos", "camadas-de-onda", "cristas", "pulso", "equalizador", "seda"],
  ref="")

# 9 Céu
def d9(s):
    s.circ(720, 60, 360)
    s.linha(0, 450, 1440, 450, "meio: peso em cima, âncora embaixo", 1000, 440)
    s.calma_ret(260, 470, 920, 370)
    s.titulo(720, 490, 640, 2, 96); s.frase(720, 690, 460, 2, 20); s.botao(720, 770, 180, 52, "p", "c")
    s.nav(); s.olho([(720, 250), (720, 545), (720, 705), (720, 796)])
def m9(s):
    s.circ(195, 110, 200)
    s.titulo(195, 420, 320, 3, 44); s.frase(195, 570, 290, 2, 17); s.botao(195, 660, 220, 48, "p", "c")
    s.nav(); s.olho([(195, 230), (195, 465), (195, 583), (195, 684)])
planta(slug="ceu", nome="Céu", d=d9, m=m9,
  fund=["peso visual", "hierarquia vertical", "corte"],
  ideia="O horizonte invertido: o objeto grande nasce da borda de cima, cortado, como um sol ou uma lua. O texto ancora a metade de baixo. O olho desce do objeto para o texto.",
  geo=["Centro do objeto acima da tela (≈ 7% da altura), raio ≈ 40% da altura.", "Bloco de texto inteiro abaixo de 52%.", "Título 44 → 96 px, 2 linhas.", "Zona calma: retângulo suave atrás do texto."],
  olho="objeto → título → frase → botão", cel="Objeto ocupa o terço de cima; texto começa em 50%.",
  fundos=["lua", "eclipse", "crepusculo", "raios-de-sol", "vazamento-de-luz", "nebulosa-reticulada"],
  ref="")

# 10 Diagonal ascendente
def d10(s):
    s.path("M-60 980 L250 980 L1500 120 L1500 -100 Z", op=.6)
    s.linha(0, 900, 1440, 0, "subida de 32°", 980, 270)
    s.titulo(72, 140, 560, 2, 88, al="e"); s.frase(72, 340, 400, 2, 20, al="e")
    s.botao(1368, 760, 200, 52, "p", "d")
    s.nav(); s.olho([(330, 190), (270, 355), (760, 560), (1268, 786)])
def m10(s):
    s.path("M-40 900 L90 900 L430 330 L430 210 Z", op=.6)
    s.titulo(24, 100, 320, 3, 44, al="e"); s.frase(24, 260, 270, 2, 17, al="e")
    s.botao(366, 760, 190, 48, "p", "d")
    s.nav(); s.olho([(140, 150), (120, 273), (250, 560), (271, 784)])
planta(slug="diagonal-ascendente", nome="Diagonal ascendente", d=d10, m=m10,
  fund=["direção", "movimento", "vazio triangular"],
  ideia="O objeto sobe em diagonal de baixo à esquerda para cima à direita, dividindo a tela em dois triângulos vazios. O texto ocupa o de cima e o botão o de baixo; a diagonal leva o olho de um ao outro e transmite avanço.",
  geo=["Diagonal da tela (≈ 32° no 16:10), faixa com ≈ 20% da largura medida na horizontal.", "Texto no triângulo de cima, alinhado à margem esquerda, topo a 15%.", "Botão no triângulo de baixo, alinhado à margem direita.", "Nada cruza a faixa."],
  olho="título → frase → faixa → botão", cel="Diagonal mais íngreme; texto em cima à esquerda, botão embaixo à direita.",
  fundos=["seda", "fitas", "feixes", "relampago", "vento", "listras-dobradas", "fibra-otica"],
  ref="")

# 11 Tipografia como objeto
def d11(s):
    s.elip(900, 420, 520, 300, borda=False, op=.7)
    s.titulo(72, 150, 1296, 2, 250, al="e")
    s.linha(0, 640, 1440, 640, "linha de base", 1280, 630)
    s.frase(72, 760, 380, 2, 20, al="e"); s.botao(1368, 752, 200, 52, "p", "d")
    s.nav(); s.olho([(720, 260), (720, 500), (260, 775), (1268, 778)])
def m11(s):
    s.elip(240, 380, 200, 220, borda=False, op=.7)
    s.titulo(24, 170, 342, 3, 96, al="e")
    s.frase(24, 600, 300, 2, 17, al="e"); s.botao(24, 700, 342, 48)
    s.nav(); s.olho([(195, 230), (195, 400), (130, 613), (195, 724)])
planta(slug="tipografia-objeto", nome="Tipografia como objeto", d=d11, m=m11,
  fund=["escala extrema", "figura e fundo", "alinhamento à margem"],
  ideia="O título é o objeto: enorme, de margem a margem, com a luz passando por trás das letras. Frase e botão ficam pequenos, quase como legenda, na base.",
  geo=["Título ocupa a largura útil inteira: ≈ 17vw, 2 linhas, peso 400, −0,05em.", "Luz atrás do título, deslocada para a direita.", "Frase e botão abaixo da linha de base do título, em extremos opostos.", "Usar só com mensagem de 2 a 4 palavras."],
  olho="título → luz → frase → botão", cel="Título em 3 linhas a 24vw; botão em largura total.",
  fundos=["seda", "metal", "cromo-holografico", "marmore-de-luz", "plasma", "vazamento-de-luz"],
  ref="")

# 12 Janela
def d12(s):
    s.add('<clipPath id="jan12"><path d="M490 900 L490 620 A230 230 0 0 1 950 620 L950 900Z"/></clipPath>')
    s.add('<g clip-path="url(#jan12)"><rect x="490" y="390" width="460" height="510" fill="#1a1238"/>')
    s.circ(720, 700, 260, borda=False, op=.8); s.add('</g>')
    s.add('<path d="M490 900 L490 620 A230 230 0 0 1 950 620 L950 900" fill="none" stroke="#d9ccff" stroke-width="1.6" opacity=".75"/>')
    s.rot(960, 420, "recorte")
    s.titulo(720, 100, 600, 2, 80); s.frase(720, 290, 440, 2, 20); s.botao(720, 820, 180, 52, "p", "c")
    s.nav(); s.olho([(720, 150), (720, 305), (720, 560), (720, 846)])
def m12(s):
    s.add('<clipPath id="jan12m"><path d="M50 844 L50 560 A145 145 0 0 1 340 560 L340 844Z"/></clipPath>')
    s.add('<g clip-path="url(#jan12m)"><rect x="50" y="400" width="290" height="444" fill="#1a1238"/>')
    s.circ(195, 640, 160, borda=False, op=.8); s.add('</g>')
    s.add('<path d="M50 844 L50 560 A145 145 0 0 1 340 560 L340 844" fill="none" stroke="#d9ccff" stroke-width="1.4" opacity=".75"/>')
    s.titulo(195, 95, 320, 3, 44); s.frase(195, 260, 290, 2, 17); s.botao(195, 770, 200, 48, "p", "c")
    s.nav(); s.olho([(195, 140), (195, 273), (195, 600), (195, 794)])
planta(slug="janela", nome="Janela", d=d12, m=m12,
  fund=["enquadramento", "profundidade", "contraste de área"],
  ideia="O fundo fica liso e o objeto só aparece dentro de um recorte em arco, como uma janela. A tela fica muito calma e o recorte vira o ponto focal; dá sensação de profundidade.",
  geo=["Arco centrado, largura 32% da tela, topo a 43% da altura, até a base.", "Título e frase acima do arco, centrados.", "Botão dentro da janela, na base.", "Fundo liso fora da janela (#05050a)."],
  olho="título → frase → janela → botão", cel="Janela com 74% da largura, começando em 47%.",
  fundos=["ceu", "nuvens", "mar", "crepusculo", "vitral", "aquarela", "seda"],
  ref="")

# 13 Órbita
def d13(s):
    s.add('<ellipse cx="720" cy="440" rx="560" ry="300" fill="none" stroke="rgba(255,255,255,.28)" stroke-width="1.5" stroke-dasharray="8 7"/>')
    for a, r in [(200, 60), (250, 26), (320, 44), (20, 30), (80, 54), (140, 22)]:
        t = math.radians(a); s.circ(720 + 560 * math.cos(t), 440 + 300 * math.sin(t), r)
    s.rot(1200, 150, "órbita")
    s.titulo(720, 335, 560, 2, 88); s.frase(720, 530, 400, 2, 20); s.botao(720, 610, 180, 52, "p", "c")
    s.nav(); s.olho([(194, 337), (430, 200), (720, 390), (720, 545), (720, 636)])
def m13(s):
    s.add('<ellipse cx="195" cy="430" rx="170" ry="300" fill="none" stroke="rgba(255,255,255,.28)" stroke-width="1.2" stroke-dasharray="6 6"/>')
    for a, r in [(200, 30), (260, 18), (320, 26), (40, 20), (110, 32)]:
        t = math.radians(a); s.circ(195 + 170 * math.cos(t), 430 + 300 * math.sin(t), r)
    s.titulo(195, 350, 280, 3, 40); s.frase(195, 490, 250, 2, 16); s.botao(195, 560, 200, 48, "p", "c")
    s.nav(); s.olho([(36, 327), (195, 390), (195, 502), (195, 584)])
planta(slug="orbita", nome="Órbita", d=d13, m=m13,
  fund=["convergência", "simetria radial", "ritmo"],
  ideia="Vários objetos pequenos giram numa elipse em volta do texto. Nenhum deles ganha do título: juntos, eles apontam para o centro.",
  geo=["Elipse centrada, 78% da largura × 67% da altura.", "5 a 7 objetos de tamanhos diferentes (raio de 2 a 7% da altura).", "Texto centrado no meio da elipse.", "Nenhum objeto a menos de 80 px do bloco de texto."],
  olho="objeto → objeto → título → frase → botão", cel="Elipse vertical; 5 objetos menores.",
  fundos=["orbitas", "bokeh", "vaga-lumes", "orbes-vidro", "campo-estrelas", "bolhas", "champanhe"],
  ref="")

# 14 Ponto
def d14(s):
    s.circ(720, 340, 80)
    s.calma_ret(60, 100, 1320, 760)
    s.rot(80, 125, "85% vazio")
    s.titulo(720, 470, 520, 1, 56); s.frase(720, 570, 380, 2, 18); s.botao(720, 650, 150, 44, "s", "c")
    s.nav(); s.olho([(720, 340), (720, 500), (720, 584), (720, 672)])
def m14(s):
    s.circ(195, 290, 56)
    s.titulo(195, 410, 260, 2, 34); s.frase(195, 510, 250, 2, 15); s.botao(195, 590, 150, 44, "s", "c")
    s.nav(); s.olho([(195, 290), (195, 440), (195, 522), (195, 612)])
planta(slug="ponto", nome="Ponto", d=d14, m=m14,
  fund=["espaço negativo", "isolamento", "minimalismo"],
  ideia="Um objeto pequeno no centro óptico e quase nada em volta. O vazio é que dá importância ao ponto. Título curto e médio, botão discreto.",
  geo=["Objeto com raio de 9% da altura, centro a 38%.", "Título de uma linha, 34 → 56 px.", "Pelo menos 85% da tela sem nada.", "Botão de vidro claro e pequeno (44 px)."],
  olho="ponto → título → frase → botão", cel="Mesma estrutura; título pode ir a 2 linhas.",
  fundos=["bolha-de-vidro", "orbes-vidro", "lua", "eclipse", "buraco-negro", "globo-de-pontos"],
  ref="")

# 15 Pouso
def d15(s):
    s.path("M990 738 L990 330 Q990 260 1060 260 L1180 260 Q1250 260 1250 330 L1250 738Z", op=.65)
    s.add('<g filter="url(#bl15d)" opacity=".25"><path d="M990 738 L1250 738 L1230 840 L1010 840Z" fill="#9a7fe8"/></g>')
    s.linha(0, 738, 1440, 738, "linha de chão · 82%", 1180, 728)
    s.titulo(72, 520, 640, 2, 120, al="e")
    s.frase(72, 770, 420, 2, 20, al="e"); s.botao(1250, 770, 200, 52, "p", "d")
    s.nav(); s.olho([(1120, 450), (380, 580), (280, 785), (1150, 796)])
def m15(s):
    s.path("M135 470 L135 210 Q135 160 185 160 L205 160 Q255 160 255 210 L255 470Z", op=.65)
    s.linha(0, 470, 390, 470, "chão", 340, 460)
    s.titulo(24, 500, 320, 2, 50, al="e"); s.frase(24, 620, 290, 2, 17, al="e"); s.botao(24, 700, 210, 48)
    s.nav(); s.olho([(195, 320), (150, 540), (130, 633), (129, 724)])
planta(slug="pouso", nome="Pouso", d=d15, m=m15,
  fund=["linha de base comum", "estabilidade", "alinhamento"],
  ideia="Título e objeto pousam na mesma linha, como uma escultura num chão. A linha comum dá estabilidade e liga os dois sem precisar de caixa nenhuma.",
  geo=["Linha de chão a 82% da altura.", "Base do título e base do objeto sobre a mesma linha.", "Título à esquerda (até 45% da largura); objeto à direita, vertical, com reflexo fraco abaixo.", "Frase e botão abaixo do chão, em extremos opostos."],
  olho="objeto → título → frase → botão", cel="Objeto pousa no chão a 56%; texto abaixo dele.",
  fundos=["pilares-fundidos", "cubos-isometricos", "orbes-vidro", "metal", "metal-escovado", "cromo-holografico"],
  ref="")
PL[-1]["extra_blur"] = True

# 16 Pilar
def d16(s):
    s.path("M650 -20 L790 -20 L790 920 L650 920Z", op=.7)
    s.linha(720, 72, 720, 900, "eixo", 730, 860)
    s.calma(720, 590, 320, 110)
    s.titulo(620, 360, 420, 1, 110, al="d"); s.titulo(820, 360, 420, 1, 110, al="e")
    s.frase(720, 560, 440, 2, 20); s.botao(720, 650, 180, 52, "p", "c")
    s.nav(); s.olho([(720, 150), (410, 412), (1030, 412), (720, 575), (720, 676)])
def m16(s):
    s.path("M170 -10 L220 -10 L220 860 L170 860Z", op=.7)
    s.titulo(155, 330, 130, 1, 42, al="d"); s.titulo(235, 330, 130, 1, 42, al="e")
    s.frase(195, 450, 300, 2, 16); s.botao(195, 540, 220, 48, "p", "c")
    s.nav(); s.olho([(195, 140), (90, 352), (300, 352), (195, 462), (195, 564)])
planta(slug="pilar", nome="Pilar", d=d16, m=m16,
  fund=["simetria bilateral", "eixo", "tensão"],
  ideia="Um feixe vertical de luz corta a tela no meio e o título se divide em volta dele: uma palavra de cada lado. O eixo cria tensão e simetria; frase e botão fecham embaixo.",
  geo=["Feixe vertical centrado, ≈ 10% da largura, de borda a borda.", "Título de 2 palavras: uma alinhada à direita até 7% antes do eixo, outra à esquerda a partir de 7% depois.", "Frase e botão centrados abaixo, sobre zona calma.", "Só funciona com título de 2 palavras de tamanho parecido."],
  olho="feixe → palavra 1 → palavra 2 → frase → botão", cel="Feixe mais fino; as duas palavras menores, uma de cada lado.",
  fundos=["feixes", "pilares-fundidos", "raios-de-sol", "fibra-otica", "relampago", "cortina"],
  ref="")

exec((AQUI/'extra.py').read_text())

# ---------- render ----------
def render(p, quem):
    if quem == "d": s = S(1440, 900, 72, p["slug"] + "d"); p["d"](s)
    else: s = S(390, 844, 60, p["slug"] + "m"); p["m"](s)
    out = s.svg(f'Planta {p["nome"]}, {"computador" if quem=="d" else "celular"}')
    return out.replace("url(#bl15d)", f"url(#bl{s.uid})")

cards = []
for i, p in enumerate(PL, 1):
    fund = "".join(f'<li>{html.escape(f)}</li>' for f in p["fund"])
    geo = "".join(f'<li>{html.escape(g)}</li>' for g in p["geo"])
    fds = "".join(f'<a href="https://dudugomes-student.github.io/fundos/#{f}" target="_blank" rel="noopener">{f}</a>' for f in p["fundos"])
    ref = f'<p class="ref">{html.escape(p["ref"])}</p>' if p["ref"] else ""
    busca = " ".join([p["nome"], p["slug"], p["cat"], *p["fund"], *p["fundos"]]).lower()
    cards.append(f'''<article class="planta" id="{p["slug"]}" data-cat="{html.escape(p["cat"])}" data-b="{html.escape(busca)}">
 <div class="desenhos"><figure class="d">{render(p,"d")}<figcaption>Computador · 1440 × 900</figcaption></figure>
 <figure class="m">{render(p,"m")}<figcaption>Celular · 390 × 844</figcaption></figure></div>
 <div class="texto">
  <p class="n">{i:02d} · {html.escape(p["cat"])}</p><h2>{html.escape(p["nome"])}</h2>
  <ul class="fund">{fund}</ul>
  <p class="ideia">{html.escape(p["ideia"])}</p>{ref}
  <h3>Geometria</h3><ul class="geo">{geo}</ul>
  <h3>Caminho do olho</h3><p>{html.escape(p["olho"])}</p>
  <h3>No celular</h3><p>{html.escape(p["cel"])}</p>
  <h3>Fundos que combinam</h3><p class="fundos">{fds}</p>
 </div>
</article>''')

pagina = (AQUI/"modelo.html").read_text().replace("__FONTES__",(AQUI/"fontes.css").read_text()).replace("__CARDS__", "\n".join(cards)).replace("__N__", str(len(PL)))
(REPO/"plantas"/"index.html").write_text(pagina)

# ---------- plantas.md ----------
md = ["# Plantas de composição", "",
 "Cada tela de um site sai de uma planta: a geometria de onde ficam o objeto de luz, o texto, o horizonte, o caminho do olho e a zona calma. Uma planta não é uma lista de seções. Cada uma parte de um fundamento de design e vale para qualquer marca e qualquer fundo da biblioteca. Há duas famílias: **Primeira tela** (abertura) e **Seções** (o resto da página, sem cair no esqueleto genérico).", "",
 "Galeria desenhada (computador e celular): `assets/plantas.html` e https://dudugomes-student.github.io/fundos/plantas/. Legenda dos desenhos: verde = caminho do olho, numerado; âmbar tracejado = zona calma; tracejado branco = guias (horizonte, terços, eixos).", "",
 "## Como usar", "",
 "1. Leia a mensagem: quantas palavras tem o título, se a marca aguenta uma voz editorial, que objeto de luz combina com ela.",
 "2. Proponha 2 ou 3 plantas que sirvam para essa mensagem, com uma frase sobre o efeito de cada uma, e deixe o usuário escolher.",
 "3. Monte a tela com as medidas da planta e com um fundo da lista dela (ou outro da biblioteca com a mesma forma). Troque as 4 cores do fundo pelas da marca.",
 "4. Verifique no navegador, no computador e no celular, se o olho faz o caminho da planta: o primeiro ponto tem que ser o de maior contraste.",
 "5. As seções seguintes também partem de plantas (o mesmo objeto mudando de enquadramento ajuda a página a ter unidade). Nunca preencha um esqueleto genérico de seções.", "",
 "## Regras comuns a todas", "",
 "- Margem lateral: clamp(20px, 5vw, 120px). Barra: 72 px (60 no celular).",
 "- Título peso 400, −0,045em; tamanhos fluidos calculados entre 360 e 1440 px de largura.",
 "- Um só objeto de luz por tela (a Órbita é um objeto feito de vários pequenos).",
 "- Toda vez que o objeto passa atrás do texto, há zona calma (escurecimento de 60 a 70%), e o contraste é medido no pior ponto com `scripts/verificar.py`.",
 "- O primeiro ponto do caminho do olho é o de maior contraste da tela (o título sobre a zona calma ou o próprio objeto). Se outro elemento chama atenção antes dele, a planta está errada.", ""]
cat_atual=None
for i, p in enumerate(PL, 1):
    if p["cat"]!=cat_atual:
        cat_atual=p["cat"]; md += [f"# {cat_atual}", ""]
    md += [f"## {i}. {p['nome']} (`{p['slug']}`)", "", f"**Fundamentos:** {', '.join(p['fund'])}.", "", p["ideia"] + (f" {p['ref']}" if p['ref'] else ""), "", "**Geometria**"]
    md += [f"- {g}" for g in p["geo"]]
    md += ["", f"**Caminho do olho:** {p['olho']}.", "", f"**No celular:** {p['cel']}", "", f"**Fundos que combinam:** {', '.join('`'+f+'`' for f in p['fundos'])}.", ""]
(REPO/"plantas"/"plantas.md").write_text("\n".join(md))
print(len(PL), "plantas")

# o que o montador usa: fundos recomendados de cada planta
(REPO/"plantas"/"plantas.json").write_text(json.dumps({p["slug"]: dict(nome=p["nome"], cat=p["cat"], ideia=p["ideia"], fundos=p["fundos"]) for p in PL}, ensure_ascii=False, indent=1))
