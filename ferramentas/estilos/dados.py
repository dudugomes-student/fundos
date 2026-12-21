# Biblioteca de estilos: dados + CSS de cada estilo (escopo .est-<slug>).
# Cada estilo pinta a mesma amostra: .am (painel) > .am-card (chip, h3, p, .am-acoes > .am-btn.am-p / .am-btn.am-s) + .am-lado (.am-campo, .am-toggle, .am-icone)

E = []
def est(slug, nome, familia, sensacao, regras, usar, evitar, combina, css, fundo=None, vidro=False, mistura=False, cores=None):
    E.append(dict(slug=slug, nome=nome, familia=familia, sensacao=sensacao, regras=regras, usar=usar, evitar=evitar,
                  combina=combina, css=css.strip() + f"\n.est-{slug} .am-campo input::placeholder{{color:color-mix(in srgb,currentColor 80%,transparent);opacity:1}}", fundo=fundo, vidro=vidro, mistura=mistura, cores=cores))

# ---------------------------------------------------------------- estilos
est("objeto-de-luz", "Objeto de luz", "Luz e vidro",
 "Escuro, calmo e caro: um objeto de luz grande atrás do texto e quase nada mais.",
 ["Fundo quase preto; um único objeto de luz (fundo da biblioteca) atrás.", "Título enorme, peso 400, −0,045em; texto de apoio a 90%.", "Botões de vidro líquido, sem borda.", "Separação por linha de 1 px a 10%, nunca por caixa."],
 "marcas de tecnologia, saúde premium, serviços de alto valor", "formulários longos e tabelas na mesma tela do objeto",
 "Centro radial, Diagonal editorial, Horizonte · seda, bolha-de-vidro, funil-de-fios",
 """
.est-objeto-de-luz{background:#05050a;color:#fff;font-family:"DM Sans",system-ui,sans-serif}
.est-objeto-de-luz .am-card{background:transparent;padding:8px 0}
.est-objeto-de-luz h3{font-weight:400;font-size:34px;letter-spacing:-.045em;line-height:1}
.est-objeto-de-luz p{color:rgba(255,255,255,.88)}
.est-objeto-de-luz .am-chip{border-radius:999px;padding:4px 12px;font-size:13px}
.est-objeto-de-luz .am-btn{border-radius:999px;height:46px;padding:0 22px;font-weight:500}
.est-objeto-de-luz .am-campo input{background:rgba(0,0,0,.35);border:0;border-bottom:1px solid rgba(255,255,255,.4);border-radius:0;color:#fff}
.est-objeto-de-luz .am-toggle{background:rgba(255,255,255,.14)}.est-objeto-de-luz .am-toggle[aria-checked=true]{background:#9a7fe8}
.est-objeto-de-luz .am-icone{border-radius:999px}
.est-objeto-de-luz::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(ellipse 50% 52% at 26% 50%,rgba(5,5,10,.66),rgba(5,5,10,.56) 62%,transparent),radial-gradient(ellipse 34% 44% at 76% 48%,rgba(5,5,10,.62),rgba(5,5,10,.5) 60%,transparent)}
@media (max-width:640px){.est-objeto-de-luz::after{background:rgba(5,5,10,.58)}}
""", fundo="seda", vidro=True)

est("vidro-liquido", "Vidro líquido", "Luz e vidro",
 "Controles de vidro de verdade: refração na beirada, prisma de cor, brilho que segue a luz.",
 ["Vidro só em controles (botões, barra, chips); conteúdo fica em superfície normal.", "Sem borda: a forma vem da luz e da refração (vidro.js da biblioteca).", "Principal tingido de branco; secundário claro; vizinhos se fundem como gotas.", "Tom adaptativo: sobre fundo claro o texto escurece sozinho."],
 "barras e botões sobre fundos ricos, fotos e vídeo", "blocos de texto e cards de conteúdo em vidro",
 "todas as plantas de primeira tela · qualquer fundo",
 """
.est-vidro-liquido{background:#0b0a14;color:#fff;font-family:"DM Sans",system-ui,sans-serif}
.est-vidro-liquido .am-card{background:rgba(10,10,20,.72);border-radius:28px;padding:24px}
.est-vidro-liquido h3{font-weight:500;font-size:28px;letter-spacing:-.03em}
.est-vidro-liquido p{color:rgba(255,255,255,.86)}
.est-vidro-liquido .am-btn{border-radius:999px;height:46px;padding:0 22px;font-weight:500}
.est-vidro-liquido .am-icone{border-radius:999px;width:46px;height:46px}
.est-vidro-liquido .am-chip{border-radius:999px;padding:4px 12px;font-size:13px}
.est-vidro-liquido .am-campo input{background:rgba(10,10,20,.72);border:0;border-radius:14px;color:#fff}
.est-vidro-liquido .am-toggle{background:rgba(255,255,255,.18)}.est-vidro-liquido .am-toggle[aria-checked=true]{background:#34c759}
""", fundo="bolha-de-vidro", vidro=True)

est("glassmorfismo", "Glassmorfismo clássico", "Luz e vidro",
 "Vidro fosco sobre cores vivas: painéis translúcidos, desfoque e um fio de luz na borda.",
 ["Painel com fundo branco a 10–20% e backdrop-filter: blur(16 a 24px).", "Borda de 1 px branca a 25–35% (aqui a borda faz parte do estilo).", "Atrás, sempre algo colorido para o desfoque ter o que mostrar.", "Texto branco com contraste medido; nunca sobre fundo claro."],
 "dashboards leves, cartões sobre fotos, telas de app", "fundo liso (o vidro some) e textos longos",
 "Bento, Díptico · aurora, nebulosa-reticulada, crepusculo",
 """
.est-glassmorfismo{background:radial-gradient(circle at 20% 30%,#d13a78 0,transparent 40%),radial-gradient(circle at 80% 70%,#3f5be0 0,transparent 45%),radial-gradient(circle at 60% 10%,#b8791a 0,transparent 35%),#2b1d55;color:#fff;font-family:system-ui,sans-serif}
.est-glassmorfismo .am-card{background:rgba(34,18,72,.38);-webkit-backdrop-filter:blur(20px) saturate(160%);backdrop-filter:blur(20px) saturate(160%);border:1px solid rgba(255,255,255,.32);border-radius:22px;padding:24px;box-shadow:0 20px 50px -20px rgba(0,0,0,.45)}
.est-glassmorfismo h3{font-size:26px;font-weight:600}
.est-glassmorfismo .am-chip{background:rgba(34,18,72,.4);border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:4px 12px;font-size:13px}
.est-glassmorfismo .am-btn{border-radius:14px;height:44px;padding:0 20px;font-weight:600}
.est-glassmorfismo .am-p{background:#fff;color:#2b1d55}
.est-glassmorfismo .am-s{background:rgba(34,18,72,.4);border:1px solid rgba(255,255,255,.4);color:#fff}
.est-glassmorfismo .am-campo input{background:rgba(34,18,72,.45);border:1px solid rgba(255,255,255,.35);border-radius:12px;color:#fff}
.est-glassmorfismo .am-toggle{background:rgba(255,255,255,.25);border:1px solid rgba(255,255,255,.4)}.est-glassmorfismo .am-toggle[aria-checked=true]{background:#fff}.est-glassmorfismo .am-toggle[aria-checked=true] i{background:#2b1d55}
.est-glassmorfismo .am-icone{background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.4);border-radius:14px;color:#fff}
""")

est("neumorfismo", "Neumorfismo", "Superfícies macias",
 "Tudo parece moldado na mesma massa: relevo suave com luz de um lado e sombra do outro.",
 ["Fundo e elementos da MESMA cor (ex.: #e6e9ef).", "Duas sombras: clara em cima à esquerda, escura embaixo à direita; afundado = sombras internas.", "Raio grande (16–28 px), nada de borda.", "O relevo sozinho não basta para acessibilidade: a ação principal ganha cor de acento e o foco tem anel visível."],
 "controles (interruptores, botões de player, painéis de aparelho)", "páginas inteiras e texto: contraste baixo cansa",
 "Pódio, Quatro cantos · fundos claros e lisos",
 """
.est-neumorfismo{background:#e6e9ef;color:#2d3340;font-family:system-ui,sans-serif}
.est-neumorfismo .am-card{background:#e6e9ef;border-radius:28px;padding:26px;box-shadow:12px 12px 24px #c4c8d1,-12px -12px 24px #ffffff}
.est-neumorfismo h3{font-size:26px;font-weight:600;color:#1f2430}
.est-neumorfismo p{color:#4a5163}
.est-neumorfismo .am-chip{border-radius:999px;padding:4px 12px;font-size:13px;box-shadow:inset 3px 3px 6px #c4c8d1,inset -3px -3px 6px #fff;color:#4a5163}
.est-neumorfismo .am-btn{border-radius:16px;height:46px;padding:0 22px;font-weight:600;background:#e6e9ef;box-shadow:6px 6px 12px #c4c8d1,-6px -6px 12px #fff;color:#1f2430}
.est-neumorfismo .am-btn:active{box-shadow:inset 4px 4px 8px #c4c8d1,inset -4px -4px 8px #fff}
.est-neumorfismo .am-p{background:#4454e6;color:#fff;box-shadow:6px 6px 14px #b8bcd0,-6px -6px 12px #fff}
.est-neumorfismo .am-campo input{background:#e6e9ef;border:0;border-radius:14px;box-shadow:inset 4px 4px 8px #c4c8d1,inset -4px -4px 8px #fff;color:#1f2430}
.est-neumorfismo .am-toggle{background:#e6e9ef;box-shadow:inset 3px 3px 6px #c4c8d1,inset -3px -3px 6px #fff}.est-neumorfismo .am-toggle i{background:#e6e9ef;box-shadow:2px 2px 4px #b9bdc6,-2px -2px 4px #fff}.est-neumorfismo .am-toggle[aria-checked=true] i{background:#5b6cff}
.est-neumorfismo .am-icone{background:#e6e9ef;border-radius:50%;box-shadow:6px 6px 12px #c4c8d1,-6px -6px 12px #fff;color:#e2496b}
.est-neumorfismo :focus-visible{outline:2px solid #5b6cff;outline-offset:3px}
""")

est("claymorfismo", "Claymorfismo", "Superfícies macias",
 "Massinha de modelar: formas fofas, infladas, com volume por dentro e sombra colorida.",
 ["Raio muito grande (24–36 px) e formas infladas.", "Volume com duas sombras INTERNAS (luz em cima, escuro embaixo) + sombra externa colorida e macia.", "Cores pastel saturadas; cada elemento com a sua cor.", "Tipografia redonda e pesada (700)."],
 "produtos para famílias, educação, apps amigáveis, ilustração", "marcas sérias de saúde ou finanças tradicionais",
 "Repetição, Pódio, Bento · fundos pastel e claros",
 """
.est-claymorfismo{background:#ffe9d6;color:#3b2a52;font-family:ui-rounded,"SF Pro Rounded","Nunito",system-ui,sans-serif}
.est-claymorfismo .am-card{background:#fff6ee;border-radius:34px;padding:26px;box-shadow:inset 0 -10px 18px rgba(214,150,110,.35),inset 0 10px 16px rgba(255,255,255,.9),0 22px 40px -14px rgba(214,120,80,.45)}
.est-claymorfismo h3{font-size:28px;font-weight:800;letter-spacing:-.02em}
.est-claymorfismo p{color:#5b4a70}
.est-claymorfismo .am-chip{background:#c9f0dc;color:#1f5c40;border-radius:999px;padding:5px 14px;font-weight:700;font-size:13px;box-shadow:inset 0 -4px 6px rgba(40,120,80,.25),inset 0 4px 6px rgba(255,255,255,.8)}
.est-claymorfismo .am-btn{border-radius:22px;height:50px;padding:0 24px;font-weight:800}
.est-claymorfismo .am-p{background:#6a45e0;color:#fff;box-shadow:inset 0 -6px 10px rgba(60,30,160,.45),inset 0 6px 10px rgba(255,255,255,.28),0 14px 24px -10px rgba(110,70,255,.7)}
.est-claymorfismo .am-s{background:#ffd36a;color:#5a3d00;box-shadow:inset 0 -6px 10px rgba(170,110,0,.35),inset 0 6px 10px rgba(255,255,255,.6),0 14px 24px -10px rgba(230,160,0,.6)}
.est-claymorfismo .am-btn:active{transform:scale(.96)}
.est-claymorfismo .am-campo input{background:#fff;border:0;border-radius:20px;box-shadow:inset 0 4px 10px rgba(214,150,110,.35);color:#3b2a52}
.est-claymorfismo .am-toggle{background:#f2d6c4;box-shadow:inset 0 3px 6px rgba(160,100,70,.35)}.est-claymorfismo .am-toggle[aria-checked=true]{background:#6ad6a0}.est-claymorfismo .am-toggle i{box-shadow:inset 0 -3px 4px rgba(0,0,0,.12),0 3px 6px rgba(0,0,0,.18)}
.est-claymorfismo .am-icone{background:#d93a66;color:#fff;border-radius:20px;box-shadow:inset 0 -6px 10px rgba(180,40,80,.35),inset 0 6px 10px rgba(255,255,255,.5),0 12px 20px -8px rgba(255,90,130,.6)}
""")

est("material-realista", "Material realista", "Superfícies macias",
 "Objetos que parecem de verdade: metal escovado, vidro, couro, luz de estúdio.",
 ["Gradientes que imitam luz real (cima clara, base escura) e um brilho especular fino.", "Bisel de 1 px claro em cima e escuro embaixo, em vez de borda.", "Texturas sutis (ruído, escovado) abaixo de 6% de opacidade.", "Use num ponto (um controle, um card-herói), não em tudo."],
 "produtos físicos, áudio, relógios, ferramentas", "interfaces densas de dados",
 "Pódio, Prancheta · metal, metal-escovado, cromo-holografico",
 """
.est-material-realista{background:linear-gradient(180deg,#2a2c31,#16171a);color:#eef0f4;font-family:system-ui,sans-serif}
.est-material-realista .am-card{background:linear-gradient(180deg,#3a3d44,#24262b);border-radius:20px;padding:24px;box-shadow:inset 0 1px 0 rgba(255,255,255,.18),inset 0 -1px 0 rgba(0,0,0,.6),0 20px 40px -16px rgba(0,0,0,.8)}
.est-material-realista h3{font-size:26px;font-weight:600}
.est-material-realista p{color:#c9ccd3}
.est-material-realista .am-chip{background:linear-gradient(#f3d68a,#b88a2c);color:#2a1e00;border-radius:6px;padding:3px 10px;font-weight:700;font-size:12px;box-shadow:inset 0 1px 0 rgba(255,255,255,.6)}
.est-material-realista .am-btn{border-radius:12px;height:46px;padding:0 22px;font-weight:600}
.est-material-realista .am-p{background:linear-gradient(180deg,#f7f8fa,#c9ccd3);color:#16171a;box-shadow:inset 0 1px 0 #fff,inset 0 -2px 0 rgba(0,0,0,.25),0 6px 14px -4px rgba(0,0,0,.6)}
.est-material-realista .am-s{background:linear-gradient(180deg,#4a4e57,#2c2f35);color:#fff;box-shadow:inset 0 1px 0 rgba(255,255,255,.2),inset 0 -1px 0 rgba(0,0,0,.6)}
.est-material-realista .am-campo input{background:linear-gradient(#141518,#1d1f23);border:0;border-radius:10px;box-shadow:inset 0 2px 4px rgba(0,0,0,.7),0 1px 0 rgba(255,255,255,.08);color:#fff}
.est-material-realista .am-toggle{background:linear-gradient(#111,#2a2c31);box-shadow:inset 0 2px 4px rgba(0,0,0,.8)}.est-material-realista .am-toggle i{background:linear-gradient(#fafafa,#b9bcc3)}.est-material-realista .am-toggle[aria-checked=true]{background:linear-gradient(#1f8a4c,#36c46f)}
.est-material-realista .am-icone{background:radial-gradient(circle at 35% 30%,#fff,#9ea3ad 60%,#5d616a);border-radius:50%;color:#b0123a;box-shadow:0 6px 12px -4px rgba(0,0,0,.7)}
""")

est("plano-sofisticado", "Plano sofisticado", "Planos e limpos",
 "Cores chapadas bem escolhidas, cantos precisos e nenhum enfeite: clareza.",
 ["Cores sólidas, 1 acento forte e neutros quentes ou frios.", "Raio pequeno e consistente (8–12 px).", "Sombra quase nenhuma; hierarquia por cor e tamanho.", "Ícones de traço fino, alinhamento rígido."],
 "SaaS, institucional, serviços públicos e de saúde", "marcas que precisam de emoção forte",
 "Terços, Díptico, Cinco e sete · fundos lisos",
 """
.est-plano-sofisticado{background:#f6f4ef;color:#1d1d1f;font-family:"DM Sans",system-ui,sans-serif}
.est-plano-sofisticado .am-card{background:#fff;border-radius:12px;padding:24px}
.est-plano-sofisticado h3{font-size:26px;font-weight:600;letter-spacing:-.02em}
.est-plano-sofisticado p{color:#55555c}
.est-plano-sofisticado .am-chip{background:#ffe6dc;color:#a23b12;border-radius:6px;padding:3px 10px;font-size:12px;font-weight:600}
.est-plano-sofisticado .am-btn{border-radius:10px;height:44px;padding:0 20px;font-weight:600}
.est-plano-sofisticado .am-p{background:#c4400c;color:#fff}.est-plano-sofisticado .am-s{background:#ece9e2;color:#1d1d1f}
.est-plano-sofisticado .am-campo input{background:#fff;border:1.5px solid #dcd8cf;border-radius:10px;color:#1d1d1f}
.est-plano-sofisticado .am-toggle{background:#dcd8cf}.est-plano-sofisticado .am-toggle[aria-checked=true]{background:#c4400c}
.est-plano-sofisticado .am-icone{background:#fff;border-radius:10px;color:#c4400c}
""")

est("editorial", "Editorial", "Tipográficos",
 "Revista impressa: serifa grande, colunas, fios finos e muito branco.",
 ["Títulos em serifa (Instrument Serif, Gloock, Lora), texto em sans ou serifa de texto.", "Fios de 1 px separam blocos; números e legendas em versalete pequeno.", "Colunas assimétricas, capitular opcional.", "Imagem como foto de revista, sem moldura de card."],
 "conteúdo, consultorias, marcas de autor, gastronomia", "apps de muitas ações",
 "Diagonal editorial, Coluna de leitura, Citação, Índice · fundos claros",
 """
.est-editorial{background:#fbf8f2;color:#1a1714;font-family:Georgia,"Times New Roman",serif}
.est-editorial .am-card{background:transparent;border-top:2px solid #1a1714;border-bottom:1px solid #1a1714;padding:20px 0;border-radius:0}
.est-editorial h3{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;font-size:40px;line-height:1}
.est-editorial p{font-size:17px;line-height:1.5;color:#3a332b}
.est-editorial .am-chip{font-family:system-ui,sans-serif;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#a23b12}
.est-editorial .am-btn{border-radius:0;height:44px;padding:0 4px;font-family:system-ui,sans-serif;font-weight:600;background:none;border-bottom:2px solid currentColor}
.est-editorial .am-p{color:#1a1714}.est-editorial .am-s{color:#7a6f63;border-bottom-width:1px}
.est-editorial .am-campo input{background:transparent;border:0;border-bottom:1px solid #1a1714;border-radius:0;color:#1a1714;font-family:Georgia,serif}
.est-editorial .am-toggle{background:#d9d2c5}.est-editorial .am-toggle[aria-checked=true]{background:#1a1714}
.est-editorial .am-icone{background:none;border:1px solid #1a1714;border-radius:50%;color:#1a1714}
""")

est("suico", "Suíço", "Tipográficos",
 "Estilo Internacional: grade rígida, grotesca, alinhado à esquerda, vermelho e preto.",
 ["Grade de 12 colunas visível na composição; tudo alinhado à esquerda.", "Uma grotesca (Helvetica, Inter Tight, Neue Haas) em 2 pesos.", "Preto, branco e um vermelho; sem sombras, sem raios.", "Tamanhos com saltos grandes; números enormes."],
 "arquitetura, engenharia, eventos, marcas técnicas", "marcas infantis ou muito afetivas",
 "Prancheta, Lombada, Número · fundos lisos",
 """
.est-suico{background:#f2f2f0;color:#111;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}
.est-suico .am-card{background:#fff;border-radius:0;padding:24px;border-left:12px solid #e30613}
.est-suico h3{font-size:32px;font-weight:700;letter-spacing:-.03em;line-height:1}
.est-suico p{color:#333}
.est-suico .am-chip{background:#111;color:#fff;padding:3px 8px;font-size:12px;font-weight:700}
.est-suico .am-btn{border-radius:0;height:44px;padding:0 20px;font-weight:700}
.est-suico .am-p{background:#e30613;color:#fff}.est-suico .am-s{background:#111;color:#fff}
.est-suico .am-campo input{background:#fff;border:2px solid #111;border-radius:0;color:#111}
.est-suico .am-toggle{background:#ccc;border-radius:0}.est-suico .am-toggle i{border-radius:0}.est-suico .am-toggle[aria-checked=true]{background:#e30613}
.est-suico .am-icone{background:#111;color:#fff;border-radius:0}
""")

est("brutalismo", "Brutalismo", "Crus e ousados",
 "Cru de propósito: fonte do sistema, bordas duras, nada polido, tudo à mostra.",
 ["Fonte do sistema ou mono; tamanhos grandes e quebras bruscas.", "Bordas pretas de 2–3 px, zero raio, zero sombra suave.", "Cores primárias ou só preto e branco.", "Layout que parece HTML puro, mas com hierarquia firme."],
 "estúdios, arte, moda, manifestos", "saúde, finanças, público mais velho",
 "Lombada, Faixa de letreiro · fundos lisos",
 """
.est-brutalismo{background:#fff;color:#000;font-family:ui-monospace,"Courier New",monospace}
.est-brutalismo .am-card{background:#fff;border:3px solid #000;border-radius:0;padding:20px}
.est-brutalismo h3{font-family:Arial,Helvetica,sans-serif;font-size:34px;font-weight:900;text-transform:uppercase;line-height:.95;letter-spacing:-.02em}
.est-brutalismo .am-chip{background:#ff0;border:2px solid #000;padding:2px 8px;font-size:12px;font-weight:700}
.est-brutalismo .am-btn{border:3px solid #000;border-radius:0;height:46px;padding:0 18px;font-weight:700;text-transform:uppercase}
.est-brutalismo .am-p{background:#00f;color:#fff}.est-brutalismo .am-s{background:#fff;color:#000}
.est-brutalismo .am-btn:hover{background:#000;color:#fff}
.est-brutalismo .am-campo input{border:3px solid #000;border-radius:0;background:#fff;color:#000;font-family:inherit}
.est-brutalismo .am-toggle{border:3px solid #000;border-radius:0;background:#fff}.est-brutalismo .am-toggle i{border-radius:0;background:#000}.est-brutalismo .am-toggle[aria-checked=true]{background:#ff0}
.est-brutalismo .am-icone{border:3px solid #000;border-radius:0;background:#f00;color:#fff}
""")

est("neo-brutalismo", "Neo-brutalismo", "Crus e ousados",
 "Brutalismo simpático: cores vivas, bordas pretas grossas e sombras duras deslocadas.",
 ["Borda preta de 2–3 px em tudo e sombra dura deslocada (4–8 px, sem desfoque).", "Cores saturadas e alegres em blocos.", "Raio pequeno ou médio (6–14 px); grotesca pesada.", "Ao pressionar, o elemento 'afunda' na sombra (translate)."],
 "startups, produtos jovens, criadores, eventos", "marcas de luxo e saúde clínica",
 "Repetição, Bento, Escada · fundos lisos e claros",
 """
.est-neo-brutalismo{background:#fff4d6;color:#111;font-family:"DM Sans",system-ui,sans-serif}
.est-neo-brutalismo .am-card{background:#fff;border:3px solid #111;border-radius:14px;padding:22px;box-shadow:8px 8px 0 #111}
.est-neo-brutalismo h3{font-size:30px;font-weight:800;letter-spacing:-.03em}
.est-neo-brutalismo .am-chip{background:#a6f0c6;border:2px solid #111;border-radius:999px;padding:2px 10px;font-size:12px;font-weight:700}
.est-neo-brutalismo .am-btn{border:3px solid #111;border-radius:12px;height:48px;padding:0 20px;font-weight:800;box-shadow:4px 4px 0 #111;transition:transform .08s,box-shadow .08s}
.est-neo-brutalismo .am-btn:active{transform:translate(4px,4px);box-shadow:0 0 0 #111}
.est-neo-brutalismo .am-p{background:#ff6b9d;color:#111}.est-neo-brutalismo .am-s{background:#7ab8ff;color:#111}
.est-neo-brutalismo .am-campo input{border:3px solid #111;border-radius:12px;background:#fff;box-shadow:4px 4px 0 #111;color:#111}
.est-neo-brutalismo .am-toggle{border:3px solid #111;background:#fff}.est-neo-brutalismo .am-toggle i{background:#111}.est-neo-brutalismo .am-toggle[aria-checked=true]{background:#ffd23f}
.est-neo-brutalismo .am-icone{border:3px solid #111;border-radius:12px;background:#ffd23f;box-shadow:4px 4px 0 #111;color:#111}
""")

est("minimal-mono", "Minimal monocromático", "Planos e limpos",
 "Quase nada: tons de cinza, um único acento, espaço enorme.",
 ["Paleta de cinzas em 12 degraus + 1 acento usado só na ação principal.", "Tipografia em um peso e dois tamanhos.", "Linhas de 1 px; nada de sombras.", "Muito espaço; poucos elementos por tela."],
 "portfólios, arquitetura, marcas de produto premium", "conteúdo que precisa de muitas cores para categorizar",
 "Ponto, Coluna de leitura, Quatro cantos · neblina, concreto",
 """
.est-minimal-mono{background:#fafafa;color:#111;font-family:"DM Sans",system-ui,sans-serif}
.est-minimal-mono .am-card{background:transparent;border:1px solid #e5e5e5;border-radius:4px;padding:24px}
.est-minimal-mono h3{font-size:26px;font-weight:400;letter-spacing:-.02em}
.est-minimal-mono p{color:#6b6b6b}
.est-minimal-mono .am-chip{color:#6b6b6b;font-size:12px}
.est-minimal-mono .am-btn{border-radius:4px;height:42px;padding:0 18px;font-weight:500}
.est-minimal-mono .am-p{background:#111;color:#fff}.est-minimal-mono .am-s{background:transparent;color:#111;border:1px solid #d4d4d4}
.est-minimal-mono .am-campo input{background:#fff;border:1px solid #d4d4d4;border-radius:4px;color:#111}
.est-minimal-mono .am-toggle{background:#d4d4d4}.est-minimal-mono .am-toggle[aria-checked=true]{background:#111}
.est-minimal-mono .am-icone{background:transparent;border:1px solid #d4d4d4;border-radius:4px;color:#111}
""")

est("luxo-escuro", "Luxo escuro", "Luz e vidro",
 "Chocolate, couro e ouro: fundo marrom-preto, serifa clássica com dourado em degradê.",
 ["Fundo quase preto quente (#140b07) com luz âmbar.", "Serifa clássica de alto contraste em caixa alta ou itálico; dourado em degradê só no título.", "Botões de vidro escuro tingido de âmbar ou contorno dourado fino.", "Foto ou objeto rico (líquido, metal, tecido) passando pelo título."],
 "gastronomia, joias, bebidas, cosméticos premium", "serviços técnicos e saúde pública",
 "Letreiro atrás do objeto, Espelho, Pódio · fogo, oleo, cetim, marmore-de-luz",
 """
.est-luxo-escuro{background:radial-gradient(ellipse at 50% 40%,#3a1f12 0,#140b07 65%);color:#f4e4c8;font-family:Georgia,"Times New Roman",serif}
.est-luxo-escuro .am-card{background:transparent;padding:8px 0}
.est-luxo-escuro h3{font-size:40px;font-weight:400;letter-spacing:.02em;text-transform:uppercase;background:linear-gradient(180deg,#fff1d6,#c99a5b);-webkit-background-clip:text;background-clip:text;color:transparent}
.est-luxo-escuro p{font-style:italic;color:#e8d3b0;font-size:18px}
.est-luxo-escuro .am-chip{color:#f0cf98;font-family:system-ui,sans-serif;font-size:11px;letter-spacing:.18em;text-transform:uppercase}
.est-luxo-escuro .am-btn{border-radius:999px;height:48px;padding:0 24px;font-family:system-ui,sans-serif;font-weight:500}
.est-luxo-escuro .am-p{background:linear-gradient(180deg,#5a2e17,#3a1c0d);color:#fff1d6;box-shadow:inset 0 1px 0 rgba(255,220,170,.35),0 10px 24px -10px rgba(0,0,0,.8)}
.est-luxo-escuro .am-s{background:transparent;color:#f4e4c8;box-shadow:inset 0 0 0 1px rgba(201,154,91,.6)}
.est-luxo-escuro .am-campo input{background:rgba(14,7,4,.55);border:0;border-bottom:1px solid rgba(201,154,91,.6);border-radius:0;color:#f4e4c8;font-family:Georgia,serif}
.est-luxo-escuro .am-toggle{background:rgba(255,230,190,.15)}.est-luxo-escuro .am-toggle[aria-checked=true]{background:#c99a5b}
.est-luxo-escuro .am-icone{background:transparent;box-shadow:inset 0 0 0 1px rgba(201,154,91,.6);border-radius:50%;color:#f4e4c8}
.est-luxo-escuro::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(ellipse 50% 52% at 26% 50%,rgba(14,7,4,.66),rgba(14,7,4,.56) 62%,transparent),radial-gradient(ellipse 34% 44% at 76% 48%,rgba(14,7,4,.62),rgba(14,7,4,.5) 60%,transparent)}
@media (max-width:640px){.est-luxo-escuro::after{background:rgba(14,7,4,.58)}}
""", fundo="seda", cores=["#0e0704","#3a1c0d","#b07a3c","#ffe6b8"])

est("aurora", "Aurora", "Gradientes vivos",
 "Luz colorida e macia escorrendo pelo fundo, como aurora boreal; superfícies claras por cima.",
 ["Fundo com 3–4 manchas de cor desfocadas que se mexem devagar (fundo da biblioteca).", "Superfícies brancas ou de vidro com sombra longa e suave.", "Tipografia limpa, peso médio.", "Cor nas manchas; interface quase neutra."],
 "apps de bem-estar, IA, fintechs modernas", "temas sérios e solenes",
 "Coluna de leitura, Bento, Horizonte · aurora, neblina, vazamento-de-luz",
 """
.est-aurora{background:radial-gradient(circle at 15% 20%,#a7f3d0 0,transparent 40%),radial-gradient(circle at 85% 25%,#c4b5fd 0,transparent 42%),radial-gradient(circle at 55% 90%,#fbcfe8 0,transparent 45%),#f5f7ff;color:#1e1b3a;font-family:"DM Sans",system-ui,sans-serif}
.est-aurora .am-card{background:rgba(255,255,255,.72);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border-radius:24px;padding:24px;box-shadow:0 30px 60px -30px rgba(80,60,160,.4)}
.est-aurora h3{font-size:28px;font-weight:500;letter-spacing:-.03em}
.est-aurora p{color:#4a4670}
.est-aurora .am-chip{background:linear-gradient(90deg,#a7f3d0,#c4b5fd);border-radius:999px;padding:4px 12px;font-size:12px;font-weight:600}
.est-aurora .am-btn{border-radius:999px;height:46px;padding:0 22px;font-weight:600}
.est-aurora .am-p{background:#1e1b3a;color:#fff}.est-aurora .am-s{background:rgba(255,255,255,.8);color:#1e1b3a}
.est-aurora .am-campo input{background:rgba(255,255,255,.85);border:0;border-radius:14px;color:#1e1b3a;box-shadow:inset 0 0 0 1px rgba(30,27,58,.08)}
.est-aurora .am-toggle{background:#dcd8f5}.est-aurora .am-toggle[aria-checked=true]{background:linear-gradient(90deg,#34d399,#8b5cf6)}
.est-aurora .am-icone{background:rgba(255,255,255,.85);border-radius:50%;color:#8b5cf6}
""")

est("holografico", "Holográfico", "Gradientes vivos",
 "Iridescente como um holograma: cromo com arco-íris que muda com o ângulo.",
 ["Degradê cônico de muitas cores com brilho metálico, em áreas pequenas (botão, selo, borda de foto).", "Base neutra (branco gelo ou preto) para o holograma brilhar.", "Animar o ângulo do degradê com o cursor.", "Texto nunca em cima do holográfico forte."],
 "lançamentos, música, moda, eventos", "conteúdo longo",
 "Selo, Pódio · cromo-holografico, azulejo-holografico, prisma",
 """
.est-holografico{background:#eef0f5;color:#12121a;font-family:"DM Sans",system-ui,sans-serif}
.est-holografico .am-card{background:#fff;border-radius:22px;padding:24px;position:relative;box-shadow:0 20px 40px -24px rgba(40,40,80,.4)}
.est-holografico .am-card::before{content:"";position:absolute;inset:0;border-radius:inherit;padding:2px;background:conic-gradient(from var(--ang,0deg),#ff9a9e,#fad0c4,#a1c4fd,#c2e9fb,#d4fc79,#96e6a1,#ff9a9e);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude;pointer-events:none}
.est-holografico h3{font-size:28px;font-weight:600;letter-spacing:-.03em}
.est-holografico .am-chip{background:conic-gradient(from 90deg,#ff9a9e,#a1c4fd,#96e6a1,#fad0c4,#ff9a9e);border-radius:999px;padding:4px 12px;font-size:12px;font-weight:700}
.est-holografico .am-btn{border-radius:999px;height:46px;padding:0 22px;font-weight:600}
.est-holografico .am-p{background:linear-gradient(120deg,#c9d6ff,#e2e2ff 30%,#ffd6f0 55%,#d6fff1 80%);color:#12121a;box-shadow:inset 0 1px 0 #fff,0 8px 20px -8px rgba(120,100,200,.6)}
.est-holografico .am-s{background:#12121a;color:#fff}
.est-holografico .am-campo input{background:#f6f7fb;border:0;border-radius:14px;color:#12121a}
.est-holografico .am-toggle{background:#dfe2ea}.est-holografico .am-toggle[aria-checked=true]{background:linear-gradient(90deg,#a1c4fd,#ff9a9e)}
.est-holografico .am-icone{background:conic-gradient(#ff9a9e,#a1c4fd,#96e6a1,#ff9a9e);border-radius:50%;color:#12121a}
""")

est("y2k", "Retrô Y2K", "Crus e ousados",
 "Virada dos anos 2000: cromo azul, botões de gel brilhantes, estrelinhas.",
 ["Botões de gel: degradê vertical forte com reflexo branco na metade de cima.", "Azul-cromo, prata e um rosa elétrico.", "Raio grande, formas infladas, ícones com brilho.", "Use com humor e moderação."],
 "música, moda jovem, eventos, campanhas", "marcas institucionais",
 "Selo, Repetição · cromo-holografico, bolhas, campo-estrelas",
 """
.est-y2k{background:linear-gradient(180deg,#bfe6ff,#e9f5ff);color:#0a2a6b;font-family:"Trebuchet MS",system-ui,sans-serif}
.est-y2k .am-card{background:linear-gradient(180deg,#ffffff,#dbeeff);border:2px solid #8cc8ff;border-radius:24px;padding:22px;box-shadow:inset 0 2px 0 #fff,0 10px 0 -4px #8cc8ff}
.est-y2k h3{font-size:30px;font-weight:800;font-style:italic;background:linear-gradient(180deg,#1a5bd6,#0a2a6b);-webkit-background-clip:text;background-clip:text;color:transparent}
.est-y2k .am-chip{background:#c40f97;color:#fff;border-radius:999px;padding:3px 12px;font-size:12px;font-weight:800}
.est-y2k .am-btn{border-radius:999px;height:46px;padding:0 24px;font-weight:800;position:relative;overflow:hidden}
.est-y2k .am-btn::after{content:"";position:absolute;left:8%;right:8%;top:3px;height:9px;border-radius:999px;background:linear-gradient(rgba(255,255,255,.6),rgba(255,255,255,.05))}
.est-y2k .am-p{background:linear-gradient(180deg,#2f86e6,#0a4bb0);color:#fff}.est-y2k .am-s{background:linear-gradient(180deg,#e6e9f0,#a9b2c3);color:#0a2a6b}
.est-y2k .am-campo input{background:#fff;border:2px solid #8cc8ff;border-radius:999px;color:#0a2a6b}
.est-y2k .am-toggle{background:#a9b2c3}.est-y2k .am-toggle[aria-checked=true]{background:linear-gradient(180deg,#ff8ae6,#ff3fcf)}
.est-y2k .am-icone{background:linear-gradient(180deg,#e23cba,#b80d8c);border-radius:50%;color:#fff;box-shadow:inset 0 2px 0 rgba(255,255,255,.7)}
""")

est("terminal", "Terminal", "Técnicos",
 "Tela de computador: fonte mono, preto, verde ou âmbar, cursor piscando.",
 ["Uma fonte mono em tudo; tamanhos poucos.", "Preto e uma cor de fósforo (verde #3dff8a ou âmbar #ffb000).", "Caixas com borda de 1 px e títulos entre colchetes.", "Animação de digitação só no título."],
 "dev tools, segurança, dados, produtos técnicos", "público leigo",
 "Prancheta, Corredor · chuva-de-dados, campo-ascii, grade-iluminada",
 """
.est-terminal{background:#050805;color:#3dff8a;font-family:ui-monospace,"JetBrains Mono",Menlo,monospace}
.est-terminal .am-card{background:#071107;border:1px solid #1f6b3a;border-radius:4px;padding:20px}
.est-terminal h3{font-size:22px;font-weight:700}.est-terminal h3::before{content:"> "}.est-terminal h3::after{content:"_";animation:pisca 1s steps(1) infinite}
@keyframes pisca{50%{opacity:0}}
.est-terminal p{color:#9cf5bd}
.est-terminal .am-chip::before{content:"["}.est-terminal .am-chip::after{content:"]"}.est-terminal .am-chip{font-size:12px}
.est-terminal .am-btn{border-radius:2px;height:40px;padding:0 16px;font-family:inherit;font-weight:700}
.est-terminal .am-p{background:#3dff8a;color:#050805}.est-terminal .am-s{background:transparent;color:#3dff8a;border:1px solid #3dff8a}
.est-terminal .am-campo input{background:#050805;border:1px solid #1f6b3a;border-radius:2px;color:#3dff8a;font-family:inherit}
.est-terminal .am-toggle{background:#0e2a17;border:1px solid #1f6b3a;border-radius:2px}.est-terminal .am-toggle i{border-radius:1px;background:#3dff8a}.est-terminal .am-toggle[aria-checked=true]{background:#1f6b3a}
.est-terminal .am-icone{background:transparent;border:1px solid #3dff8a;border-radius:2px;color:#3dff8a}
""")

est("papel", "Papel", "Táteis",
 "Feito à mão: papel com textura, recortes, fita adesiva e anotações.",
 ["Fundo de papel (bege, ruído fino); cartões como recortes levemente girados.", "Sombras curtas e duras de papel sobre papel.", "Uma fonte manuscrita só para anotações curtas.", "Fita adesiva ou clipe como detalhe, não em tudo."],
 "educação, artesanato, alimentação caseira, ONGs", "produtos digitais técnicos",
 "Quatro cantos, Alternância · papel-dobrado, linho, aquarela",
 """
.est-papel{background:#efe6d2 url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='120' height='120'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='120' height='120' filter='url(%23n)' opacity='.07'/%3E%3C/svg%3E");color:#2b2418;font-family:Georgia,serif}
.est-papel .am-card{background:#fffaf0;padding:24px;border-radius:2px;transform:rotate(-1.2deg);box-shadow:2px 3px 0 rgba(60,40,10,.18),0 12px 20px -14px rgba(60,40,10,.5);position:relative}
.est-papel .am-card::before{content:"";position:absolute;top:-12px;left:42%;width:80px;height:24px;background:rgba(255,235,150,.75);transform:rotate(3deg)}
.est-papel h3{font-size:30px;font-weight:700}
.est-papel .am-chip{font-family:"Segoe Print","Bradley Hand","Comic Sans MS",cursive;color:#b4361e;font-size:16px}
.est-papel .am-btn{border-radius:4px;height:44px;padding:0 20px;font-weight:700;font-family:system-ui,sans-serif}
.est-papel .am-p{background:#2b2418;color:#fffaf0;box-shadow:2px 3px 0 #b4361e}.est-papel .am-s{background:#fffaf0;color:#2b2418;box-shadow:inset 0 0 0 1.5px #2b2418}
.est-papel .am-campo input{background:#fffaf0;border:0;border-bottom:1.5px dashed #2b2418;border-radius:0;color:#2b2418;font-family:Georgia,serif}
.est-papel .am-toggle{background:#d8ccb0}.est-papel .am-toggle[aria-checked=true]{background:#b4361e}
.est-papel .am-icone{background:#fffaf0;border-radius:50%;color:#b4361e;box-shadow:2px 3px 0 rgba(60,40,10,.25)}
""")

est("organico", "Orgânico", "Táteis",
 "Natureza: formas de gota, cores de terra e folha, tudo arredondado e irregular.",
 ["Formas de blob (border-radius assimétrico) em vez de retângulos.", "Paleta de terra: verde-musgo, argila, areia, creme.", "Serifa suave ou sans humanista.", "Fotos de matéria-prima (folha, pedra, água)."],
 "bem-estar, alimentação natural, cosméticos, clínicas integrativas", "tecnologia pesada",
 "Curva S, Camadas · dunas, aquarela, oleo",
 """
.est-organico{background:#f3eee3;color:#2f3a2a;font-family:"DM Sans",system-ui,sans-serif}
.est-organico .am-card{background:#dfe6d2;border-radius:42% 58% 54% 46% / 38% 44% 56% 62%;padding:40px 36px}
.est-organico h3{font-family:"Instrument Serif",Georgia,serif;font-size:36px;font-weight:400;color:#2f3a2a}
.est-organico p{color:#4c5a45}
.est-organico .am-chip{background:#c9a27e;color:#2f2416;border-radius:60% 40% 55% 45%;padding:4px 14px;font-size:12px;font-weight:600}
.est-organico .am-btn{border-radius:28px 18px 26px 20px;height:48px;padding:0 24px;font-weight:600}
.est-organico .am-p{background:#4f6b3a;color:#f3eee3}.est-organico .am-s{background:#e8d5bd;color:#2f3a2a}
.est-organico .am-campo input{background:#fbf8f1;border:0;border-radius:22px 16px 20px 18px;color:#2f3a2a}
.est-organico .am-toggle{background:#d6cdb8}.est-organico .am-toggle[aria-checked=true]{background:#4f6b3a}
.est-organico .am-icone{background:#c9a27e;border-radius:58% 42% 50% 50%;color:#2f2416}
""")

est("memphis", "Memphis", "Crus e ousados",
 "Pós-moderno dos anos 80: formas geométricas soltas, padrões, cores primárias alegres.",
 ["Formas geométricas (triângulo, ziguezague, bolinha) espalhadas no fundo.", "Cores primárias e pastéis juntos; preto para contorno.", "Tipografia geométrica pesada.", "Padrões de bolinhas e listras em áreas pequenas."],
 "eventos, educação infantil, marcas criativas", "saúde e serviços sérios",
 "Quatro cantos, Repetição · confete, ladrilho-hidraulico, terrazzo",
 """
.est-memphis{background:#fff8ec radial-gradient(#111 1.2px,transparent 1.3px) 0 0/18px 18px;color:#111;font-family:"Trebuchet MS",system-ui,sans-serif}
.est-memphis .am-card{background:#fff;border:3px solid #111;border-radius:0;padding:22px;position:relative}
.est-memphis .am-card::after{content:"";position:absolute;right:-18px;top:-18px;width:0;height:0;border-left:22px solid transparent;border-right:22px solid transparent;border-bottom:38px solid #ff5a5f;transform:rotate(18deg)}
.est-memphis h3{font-size:30px;font-weight:900}
.est-memphis .am-chip{background:#3ec1d3;border:2px solid #111;padding:2px 8px;font-size:12px;font-weight:800}
.est-memphis .am-btn{border:3px solid #111;border-radius:0;height:46px;padding:0 20px;font-weight:900}
.est-memphis .am-p{background:#ffd23f;color:#111}.est-memphis .am-s{background:#fff;color:#111;background-image:repeating-linear-gradient(45deg,#ff5a5f 0 4px,transparent 4px 10px)}
.est-memphis .am-campo input{border:3px solid #111;border-radius:0;background:#fff;color:#111}
.est-memphis .am-toggle{border:3px solid #111;background:#fff}.est-memphis .am-toggle i{background:#111}.est-memphis .am-toggle[aria-checked=true]{background:#3ec1d3}
.est-memphis .am-icone{border:3px solid #111;border-radius:50%;background:#ff5a5f;color:#111}
""")

est("nordico", "Nórdico calmo", "Planos e limpos",
 "Casa escandinava: tons quentes neutros, madeira clara, tudo calmo e acolhedor.",
 ["Neutros quentes (areia, aveia, carvalho) e um verde ou azul fosco.", "Raio médio (14–20 px), sombras muito leves.", "Sans humanista em peso regular; serifa para títulos opcional.", "Fotos com luz natural."],
 "clínicas, consultórios, imóveis, hotelaria", "marcas que precisam de energia e urgência",
 "Horizonte alto, Coluna de leitura, Cinco e sete · linho, neblina",
 """
.est-nordico{background:#f4efe7;color:#2e2a25;font-family:"DM Sans",system-ui,sans-serif}
.est-nordico .am-card{background:#fbf8f3;border-radius:20px;padding:26px;box-shadow:0 1px 2px rgba(60,40,20,.06),0 12px 30px -18px rgba(60,40,20,.25)}
.est-nordico h3{font-family:"Instrument Serif",Georgia,serif;font-size:34px;font-weight:400}
.est-nordico p{color:#5d564c}
.est-nordico .am-chip{background:#e3ebe4;color:#355944;border-radius:999px;padding:4px 12px;font-size:12px;font-weight:600}
.est-nordico .am-btn{border-radius:14px;height:46px;padding:0 22px;font-weight:500}
.est-nordico .am-p{background:#355944;color:#fbf8f3}.est-nordico .am-s{background:#ebe4d8;color:#2e2a25}
.est-nordico .am-campo input{background:#fbf8f3;border:1px solid #e2d9cb;border-radius:12px;color:#2e2a25}
.est-nordico .am-toggle{background:#e2d9cb}.est-nordico .am-toggle[aria-checked=true]{background:#355944}
.est-nordico .am-icone{background:#fbf8f3;border-radius:14px;color:#b5654a;box-shadow:0 1px 2px rgba(60,40,20,.08)}
""")

est("neon", "Néon", "Técnicos",
 "Noite da cidade: fundo escuro e linhas de luz colorida que brilham.",
 ["Fundo preto azulado; 1 ou 2 cores néon (magenta, ciano).", "Brilho com text-shadow e box-shadow em camadas, só em títulos e bordas.", "Texto corrido sempre branco, sem brilho.", "Pouco movimento: piscar só como acento."],
 "games, música, eventos noturnos, bares", "saúde, finanças, conteúdo longo",
 "Corredor, Faixa de letreiro · neon, horizonte-neon, aneis-neon",
 """
.est-neon{background:#07060f;color:#fff;font-family:"DM Sans",system-ui,sans-serif}
.est-neon .am-card{background:#0d0b1c;border:1.5px solid #ff2bd6;border-radius:16px;padding:24px;box-shadow:0 0 12px rgba(255,43,214,.5),inset 0 0 12px rgba(255,43,214,.25)}
.est-neon h3{font-size:30px;font-weight:700;color:#ffd6f6;text-shadow:0 0 6px #ff2bd6,0 0 18px #ff2bd6}
.est-neon p{color:#dcd6f0}
.est-neon .am-chip{color:#5ef2ff;text-shadow:0 0 8px #5ef2ff;font-size:12px;font-weight:700}
.est-neon .am-btn{border-radius:12px;height:46px;padding:0 22px;font-weight:700}
.est-neon .am-p{background:#ff2bd6;color:#0d0b1c;box-shadow:0 0 18px rgba(255,43,214,.7)}.est-neon .am-s{background:transparent;color:#5ef2ff;border:1.5px solid #5ef2ff;box-shadow:0 0 10px rgba(94,242,255,.5)}
.est-neon .am-campo input{background:#0d0b1c;border:1.5px solid #5ef2ff;border-radius:10px;color:#fff;box-shadow:0 0 8px rgba(94,242,255,.35)}
.est-neon .am-toggle{background:#221d3d}.est-neon .am-toggle[aria-checked=true]{background:#5ef2ff;box-shadow:0 0 12px #5ef2ff}
.est-neon .am-icone{background:transparent;border:1.5px solid #ff2bd6;border-radius:12px;color:#ff2bd6;box-shadow:0 0 10px rgba(255,43,214,.5)}
""")

est("art-deco", "Art déco", "Tipográficos",
 "Anos 20: simetria, linhas douradas geométricas, leques e letra alta e estreita.",
 ["Simetria forte e molduras com linhas paralelas e cantos chanfrados.", "Preto, verde-garrafa ou azul-noite com dourado.", "Tipografia alta e estreita em caixa alta, bem espaçada.", "Ornamentos geométricos (leque, raios) só nas molduras."],
 "hotelaria, bebidas, eventos de gala, joalheria", "produtos digitais do dia a dia",
 "Espelho, Tríptico, Leque · raios-de-sol, guilhoche",
 """
.est-art-deco{background:#0f1a17;color:#e9dcb5;font-family:Georgia,serif}
.est-art-deco .am-card{background:transparent;padding:26px;border:1px solid #c7a85a;outline:1px solid #c7a85a;outline-offset:5px;clip-path:polygon(14px 0,calc(100% - 14px) 0,100% 14px,100% calc(100% - 14px),calc(100% - 14px) 100%,14px 100%,0 calc(100% - 14px),0 14px);text-align:center}
.est-art-deco h3{font-family:"Didot","Bodoni 72",Georgia,serif;font-size:32px;font-weight:400;letter-spacing:.22em;text-transform:uppercase;color:#e9c97a}
.est-art-deco p{color:#d8ccaa}
.est-art-deco .am-chip{color:#c7a85a;letter-spacing:.3em;text-transform:uppercase;font-size:11px}
.est-art-deco .am-acoes{justify-content:center}
.est-art-deco .am-btn{border-radius:0;height:44px;padding:0 24px;letter-spacing:.18em;text-transform:uppercase;font-size:12px}
.est-art-deco .am-p{background:#c7a85a;color:#0f1a17}.est-art-deco .am-s{background:transparent;color:#e9c97a;border:1px solid #c7a85a}
.est-art-deco .am-campo input{background:transparent;border:0;border-bottom:1px solid #c7a85a;border-radius:0;color:#e9dcb5;font-family:Georgia,serif}
.est-art-deco .am-toggle{background:#22322d;border-radius:0}.est-art-deco .am-toggle i{border-radius:0}.est-art-deco .am-toggle[aria-checked=true]{background:#c7a85a}
.est-art-deco .am-icone{background:transparent;border:1px solid #c7a85a;border-radius:0;transform:rotate(45deg);color:#e9c97a}.est-art-deco .am-icone span{display:inline-block;transform:rotate(-45deg)}
""")

est("aquarela", "Aquarela", "Táteis",
 "Pintado à mão: manchas de tinta com bordas irregulares e cores que se misturam.",
 ["Manchas de aquarela (fundo da biblioteca ou imagem) atrás de áreas brancas limpas.", "Serifa delicada ou manuscrita leve.", "Cores suaves e translúcidas; texto sempre em área limpa.", "Bordas imperfeitas só nas manchas, nunca nos controles."],
 "casamentos, arte, bem-estar, gastronomia afetiva", "produtos técnicos",
 "Texto-janela, Coluna de leitura · aquarela, nanquim, oleo",
 """
.est-aquarela{background:radial-gradient(ellipse 40% 35% at 20% 30%,rgba(255,150,170,.55),transparent 70%),radial-gradient(ellipse 45% 40% at 80% 70%,rgba(120,180,255,.5),transparent 70%),radial-gradient(ellipse 30% 30% at 60% 20%,rgba(255,220,120,.5),transparent 70%),#fdfbf7;color:#2c2a33;font-family:Georgia,serif}
.est-aquarela .am-card{background:rgba(255,255,255,.9);border-radius:6px;padding:26px;box-shadow:0 18px 30px -20px rgba(80,60,90,.35)}
.est-aquarela h3{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-size:38px;font-weight:400}
.est-aquarela p{color:#4d4957}
.est-aquarela .am-chip{color:#c0466b;font-style:italic}
.est-aquarela .am-btn{border-radius:999px;height:46px;padding:0 22px;font-family:system-ui,sans-serif;font-weight:500}
.est-aquarela .am-p{background:#2c2a33;color:#fff}.est-aquarela .am-s{background:rgba(255,255,255,.9);color:#2c2a33;box-shadow:inset 0 0 0 1px rgba(44,42,51,.2)}
.est-aquarela .am-campo input{background:rgba(255,255,255,.95);border:1px solid rgba(44,42,51,.15);border-radius:10px;color:#2c2a33}
.est-aquarela .am-toggle{background:#e6dfe8}.est-aquarela .am-toggle[aria-checked=true]{background:#c0466b}
.est-aquarela .am-icone{background:rgba(255,255,255,.9);border-radius:50%;color:#c0466b}
""")

# ---------------------------------------------------------------- misturas
est("mix-luz-vidro", "Objeto de luz + Vidro líquido", "Misturas",
 "O padrão da casa: objeto de luz atrás, controles de vidro de verdade na frente.",
 ["Objeto de luz e fundo escuro do primeiro estilo.", "Botões, barra e chips do vidro líquido.", "Cards de conteúdo continuam lisos (vidro só em controle)."],
 "a direção principal dos sites", "telas sem objeto (o vidro não tem o que refratar)",
 "todas as de primeira tela · seda, bolha-de-vidro, funil-de-fios",
 """
.est-mix-luz-vidro{background:#05050a;color:#fff;font-family:"DM Sans",system-ui,sans-serif}
.est-mix-luz-vidro .am-card{padding:8px 0}
.est-mix-luz-vidro h3{font-weight:400;font-size:34px;letter-spacing:-.045em}
.est-mix-luz-vidro p{color:rgba(255,255,255,.88)}
.est-mix-luz-vidro .am-btn{border-radius:999px;height:46px;padding:0 22px;font-weight:500}
.est-mix-luz-vidro .am-icone{border-radius:999px}
.est-mix-luz-vidro .am-chip{border-radius:999px;padding:4px 12px;font-size:13px}
.est-mix-luz-vidro .am-campo input{background:rgba(0,0,0,.35);border:0;border-radius:14px;color:#fff}
.est-mix-luz-vidro .am-toggle{background:rgba(255,255,255,.16)}.est-mix-luz-vidro .am-toggle[aria-checked=true]{background:#9a7fe8}
.est-mix-luz-vidro::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(ellipse 50% 52% at 26% 50%,rgba(5,5,10,.66),rgba(5,5,10,.56) 62%,transparent),radial-gradient(ellipse 34% 44% at 76% 48%,rgba(5,5,10,.62),rgba(5,5,10,.5) 60%,transparent)}
@media (max-width:640px){.est-mix-luz-vidro::after{background:rgba(5,5,10,.58)}}
""", fundo="seda", vidro=True, mistura=True)

est("mix-clay-vidro", "Clay + Vidro", "Misturas",
 "Cartões fofos de massinha com botões de vidro por cima: brincalhão e moderno.",
 ["Cartões e ilustrações no claymorfismo.", "Ações em vidro líquido (refrata as cores do clay).", "Fundo pastel com uma mancha de cor forte atrás dos botões."],
 "apps de família, educação, bem-estar", "marcas corporativas sérias",
 "Bento, Pódio · fundos pastel",
 """
.est-mix-clay-vidro{background:radial-gradient(circle at 70% 75%,#ff8fab 0,transparent 40%),radial-gradient(circle at 25% 20%,#8a6bff 0,transparent 38%),#ffe9d6;color:#3b2a52;font-family:ui-rounded,"Nunito",system-ui,sans-serif}
.est-mix-clay-vidro .am-card{background:#fff6ee;border-radius:34px;padding:26px;box-shadow:inset 0 -10px 18px rgba(214,150,110,.35),inset 0 10px 16px rgba(255,255,255,.9),0 22px 40px -14px rgba(214,120,80,.45)}
.est-mix-clay-vidro h3{font-size:28px;font-weight:800}
.est-mix-clay-vidro p{color:#5b4a70}
.est-mix-clay-vidro .am-btn{border-radius:999px;height:48px;padding:0 24px;font-weight:800}
.est-mix-clay-vidro .am-icone{border-radius:999px;width:48px;height:48px}
.est-mix-clay-vidro .am-chip{border-radius:999px;padding:4px 12px;font-weight:700;font-size:13px}
.est-mix-clay-vidro .am-campo input{background:#fff;border:0;border-radius:20px;box-shadow:inset 0 4px 10px rgba(214,150,110,.35);color:#3b2a52}
.est-mix-clay-vidro .am-p.vidro,.est-mix-clay-vidro .am-p.vidro[data-tom]{--vd-tinta:linear-gradient(180deg,rgba(104,70,224,.96),rgba(86,54,206,.92));--vd-texto:#fff}
.est-mix-clay-vidro .am-toggle{background:#f2d6c4}.est-mix-clay-vidro .am-toggle[aria-checked=true]{background:#6ad6a0}
""", vidro=True, mistura=True)

est("mix-neo-vidro", "Neumorfismo + Vidro", "Misturas",
 "Relevo macio com transparência: o neumorfismo ganha luz e cor passando por dentro.",
 ["Base neumórfica clara (mesma cor, duas sombras).", "Controles principais em vidro sobre uma faixa de cor.", "Resolve o maior defeito do neumorfismo: o contraste baixo da ação principal."],
 "painéis de aparelho, apps de saúde, controle de casa", "páginas de leitura",
 "Quatro cantos, Pódio · fundos claros",
 """
.est-mix-neo-vidro{background:linear-gradient(135deg,#e6e9ef 0 55%,#9fb4ff 55% 62%,#e6e9ef 62%);color:#2d3340;font-family:system-ui,sans-serif}
.est-mix-neo-vidro .am-card{background:#e6e9ef;border-radius:28px;padding:26px;box-shadow:12px 12px 24px #c4c8d1,-12px -12px 24px #fff}
.est-mix-neo-vidro h3{font-size:26px;font-weight:600;color:#1f2430}
.est-mix-neo-vidro p{color:#4a5163}
.est-mix-neo-vidro .am-btn{border-radius:999px;height:46px;padding:0 22px;font-weight:600}
.est-mix-neo-vidro .am-icone{border-radius:999px}
.est-mix-neo-vidro .am-chip{border-radius:999px;padding:4px 12px;font-size:13px}
.est-mix-neo-vidro .am-p.vidro,.est-mix-neo-vidro .am-p.vidro[data-tom]{--vd-tinta:linear-gradient(180deg,rgba(68,84,230,.96),rgba(54,68,205,.92));--vd-texto:#fff}
.est-mix-neo-vidro .am-campo input{background:#e6e9ef;border:0;border-radius:14px;box-shadow:inset 4px 4px 8px #c4c8d1,inset -4px -4px 8px #fff;color:#1f2430}
.est-mix-neo-vidro .am-toggle{background:#e6e9ef;box-shadow:inset 3px 3px 6px #c4c8d1,inset -3px -3px 6px #fff}.est-mix-neo-vidro .am-toggle[aria-checked=true] i{background:#5b6cff}
""", vidro=True, mistura=True)

est("mix-editorial-brutal", "Editorial + Brutalismo", "Misturas",
 "Revista punk: serifa elegante num grid cru de bordas grossas.",
 ["Títulos em serifa itálica grande (editorial).", "Estrutura, botões e campos brutalistas (bordas de 3 px, zero raio).", "Preto, papel e um acento forte."],
 "estúdios, moda, publicações independentes", "saúde e finanças",
 "Índice, Lombada, Citação · fundos lisos",
 """
.est-mix-editorial-brutal{background:#f4efe6;color:#111;font-family:ui-monospace,Menlo,monospace}
.est-mix-editorial-brutal .am-card{background:#fff;border:3px solid #111;border-radius:0;padding:22px}
.est-mix-editorial-brutal h3{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;font-size:46px;line-height:.95}
.est-mix-editorial-brutal p{font-family:Georgia,serif;color:#333}
.est-mix-editorial-brutal .am-chip{background:#c92e00;color:#fff;padding:2px 8px;font-size:12px;font-weight:700}
.est-mix-editorial-brutal .am-btn{border:3px solid #111;border-radius:0;height:46px;padding:0 18px;font-weight:700;text-transform:uppercase}
.est-mix-editorial-brutal .am-p{background:#111;color:#fff}.est-mix-editorial-brutal .am-s{background:#fff;color:#111}
.est-mix-editorial-brutal .am-campo input{border:3px solid #111;border-radius:0;background:#fff;color:#111;font-family:Georgia,serif}
.est-mix-editorial-brutal .am-toggle{border:3px solid #111;border-radius:0;background:#fff}.est-mix-editorial-brutal .am-toggle i{border-radius:0;background:#111}.est-mix-editorial-brutal .am-toggle[aria-checked=true]{background:#ff3b00}
.est-mix-editorial-brutal .am-icone{border:3px solid #111;border-radius:0;background:#fff;color:#ff3b00}
""", mistura=True)

est("mix-luxo-luz", "Luxo escuro + Objeto de luz", "Misturas",
 "A referência do chocolate: letreiro dourado gigante com um objeto rico passando na frente.",
 ["Planta Letreiro atrás do objeto.", "Título em serifa clássica com dourado em degradê.", "Objeto da biblioteca com cores quentes (óleo, fogo, cetim âmbar).", "Botão de vidro tingido de âmbar."],
 "gastronomia, cafés, chocolates, vinhos, cosméticos", "serviços técnicos",
 "Letreiro atrás do objeto, Espelho · oleo, fogo, cetim",
 """
.est-mix-luxo-luz{background:#140b07;color:#f4e4c8;font-family:Georgia,serif}
.est-mix-luxo-luz .am-card{padding:8px 0}
.est-mix-luxo-luz h3{font-size:44px;font-weight:400;letter-spacing:.02em;text-transform:uppercase;background:linear-gradient(180deg,#fff1d6,#c99a5b);-webkit-background-clip:text;background-clip:text;color:transparent}
.est-mix-luxo-luz p{font-style:italic;color:#f0e0c4;font-size:18px}
.est-mix-luxo-luz .am-chip{border-radius:999px;padding:5px 14px;color:#f4d9a8;font-family:system-ui,sans-serif;font-size:11px;letter-spacing:.18em;text-transform:uppercase}
.est-mix-luxo-luz .am-btn{border-radius:999px;height:48px;padding:0 24px;font-family:system-ui,sans-serif;font-weight:500}
.est-mix-luxo-luz .am-icone{border-radius:999px}
.est-mix-luxo-luz .am-campo input{background:rgba(14,7,4,.6);border:0;border-bottom:1px solid rgba(201,154,91,.6);border-radius:0;color:#f4e4c8;font-family:Georgia,serif}
.est-mix-luxo-luz .am-toggle{background:rgba(255,230,190,.15)}.est-mix-luxo-luz .am-toggle[aria-checked=true]{background:#c99a5b}
.est-mix-luxo-luz::after{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:radial-gradient(ellipse 50% 52% at 26% 50%,rgba(14,7,4,.66),rgba(14,7,4,.56) 62%,transparent),radial-gradient(ellipse 34% 44% at 76% 48%,rgba(14,7,4,.62),rgba(14,7,4,.5) 60%,transparent)}
@media (max-width:640px){.est-mix-luxo-luz::after{background:rgba(14,7,4,.58)}}
""", fundo="fogo", vidro=True, mistura=True, cores=["#140b07","#4a1606","#a8481a","#d98f45"])

est("mix-aurora-glass", "Aurora + Glassmorfismo", "Misturas",
 "Luz colorida e macia com painéis de vidro fosco por cima: leve e tecnológico.",
 ["Fundo aurora (manchas de cor lentas).", "Cards em glassmorfismo clássico (fosco, borda de luz).", "Botão principal sólido escuro para não sumir no vidro."],
 "IA, apps de produtividade, fintechs", "temas sóbrios",
 "Bento, Coluna de leitura · aurora, nebulosa-reticulada",
 """
.est-mix-aurora-glass{background:radial-gradient(circle at 15% 20%,#0f8a62 0,transparent 40%),radial-gradient(circle at 85% 30%,#6a3fd6 0,transparent 45%),radial-gradient(circle at 50% 95%,#b83a7c 0,transparent 45%),#1b1640;color:#fff;font-family:"DM Sans",system-ui,sans-serif}
.est-mix-aurora-glass .am-card{background:rgba(22,16,56,.4);-webkit-backdrop-filter:blur(22px) saturate(160%);backdrop-filter:blur(22px) saturate(160%);border:1px solid rgba(255,255,255,.28);border-radius:24px;padding:24px}
.est-mix-aurora-glass h3{font-size:28px;font-weight:500;letter-spacing:-.03em}
.est-mix-aurora-glass .am-chip{background:rgba(22,16,56,.45);border-radius:999px;padding:4px 12px;font-size:12px}
.est-mix-aurora-glass .am-btn{border-radius:999px;height:46px;padding:0 22px;font-weight:600}
.est-mix-aurora-glass .am-p{background:#fff;color:#1b1640}.est-mix-aurora-glass .am-s{background:rgba(22,16,56,.4);border:1px solid rgba(255,255,255,.35);color:#fff}
.est-mix-aurora-glass .am-campo input{background:rgba(22,16,56,.45);border:1px solid rgba(255,255,255,.3);border-radius:14px;color:#fff}
.est-mix-aurora-glass .am-toggle{background:rgba(255,255,255,.2)}.est-mix-aurora-glass .am-toggle[aria-checked=true]{background:#34d399}
.est-mix-aurora-glass .am-icone{background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.35);border-radius:50%;color:#fff}
""", mistura=True)

est("mix-papel-clay", "Papel + Clay", "Misturas",
 "Ateliê: cartões de papel recortado com botões de massinha.",
 ["Fundo e cartões de papel (textura, giro leve, fita).", "Botões e ícones em claymorfismo, cores vivas.", "Anotações manuscritas em pontos-chave."],
 "educação, artesanato, alimentação, ONGs", "tecnologia corporativa",
 "Alternância, Quatro cantos · papel-dobrado, linho",
 """
.est-mix-papel-clay{background:#efe6d2;color:#2b2418;font-family:Georgia,serif}
.est-mix-papel-clay .am-card{background:#fffaf0;padding:24px;border-radius:2px;transform:rotate(1deg);box-shadow:2px 3px 0 rgba(60,40,10,.18),0 12px 20px -14px rgba(60,40,10,.5)}
.est-mix-papel-clay h3{font-size:30px;font-weight:700}
.est-mix-papel-clay .am-chip{font-family:"Segoe Print","Bradley Hand","Comic Sans MS",cursive;color:#b4361e;font-size:16px}
.est-mix-papel-clay .am-btn{border-radius:22px;height:48px;padding:0 22px;font-weight:800;font-family:ui-rounded,system-ui,sans-serif}
.est-mix-papel-clay .am-p{background:#ff8a6b;color:#3d1206;box-shadow:inset 0 -6px 10px rgba(160,50,20,.4),inset 0 6px 10px rgba(255,255,255,.45),0 12px 20px -10px rgba(220,90,50,.7)}
.est-mix-papel-clay .am-s{background:#7fd1b9;color:#123d31;box-shadow:inset 0 -6px 10px rgba(20,90,70,.35),inset 0 6px 10px rgba(255,255,255,.5),0 12px 20px -10px rgba(40,150,120,.6)}
.est-mix-papel-clay .am-campo input{background:#fffaf0;border:0;border-bottom:1.5px dashed #2b2418;border-radius:0;color:#2b2418;font-family:Georgia,serif}
.est-mix-papel-clay .am-toggle{background:#d8ccb0}.est-mix-papel-clay .am-toggle[aria-checked=true]{background:#ff7a59}
.est-mix-papel-clay .am-icone{background:#ffd36a;border-radius:20px;color:#5a3d00;box-shadow:inset 0 -6px 10px rgba(170,110,0,.35),inset 0 6px 10px rgba(255,255,255,.6)}
""", mistura=True)
