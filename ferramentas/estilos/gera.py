#!/usr/bin/env python3
"""Gera a página da biblioteca de estilos (fundos/estilos/index.html) e o estilos-biblioteca.md da skill."""
import html, json, pathlib
AQUI = pathlib.Path(__file__).resolve().parent
REPO = AQUI.parents[1]
exec((AQUI/"dados.py").read_text())

fontes = (AQUI.parent/"plantas"/"fontes.css").read_text()
familias = []
for e in E:
    if e["familia"] not in familias: familias.append(e["familia"])

def amostra(e):
    v = e["vidro"]
    cls = lambda base, forte=False: base + (" vidro" + (" forte" if forte else "") if v else "")
    cores = f' data-cores=\'{json.dumps(e["cores"])}\'' if e.get("cores") else ""
    canvas = f'<canvas data-fundo="{e["fundo"]}"{cores} aria-hidden="true"></canvas>' if e["fundo"] else ""
    return f'''<div class="am est-{e["slug"]}">{canvas}
  <div class="am-card"><span class="{cls("am-chip")}">Novo</span><h3>Escalas sem caos</h3><p>Troca de plantão aprovada em minutos, com o hospital sabendo quem está de turno.</p>
   <div class="am-acoes"><button type="button" class="{cls("am-btn am-p", True)}">Agendar</button><button type="button" class="{cls("am-btn am-s")}">Saiba mais</button></div></div>
  <div class="am-lado"><label class="am-campo"><span>E-mail</span><input type="email" placeholder="voce@hospital.com"></label>
   <div class="am-linha"><button type="button" class="am-toggle" role="switch" aria-checked="true" aria-label="Avisos"><i></i></button><span>Avisos</span></div>
   <button type="button" class="{cls("am-icone")}" aria-label="Favoritar"><span>♥</span></button></div>
</div>'''

cards = []
for i, e in enumerate(E, 1):
    regras = "".join(f"<li>{html.escape(r)}</li>" for r in e["regras"])
    busca = " ".join([e["nome"], e["slug"], e["familia"], e["sensacao"], e["usar"], e["combina"]]).lower()
    cards.append(f'''<article class="estilo" id="{e["slug"]}" data-fam="{html.escape(e["familia"])}" data-b="{html.escape(busca)}">
 {amostra(e)}
 <div class="txt"><p class="n">{i:02d} · {html.escape(e["familia"])}</p><h2>{html.escape(e["nome"])}</h2>
  <p class="sens">{html.escape(e["sensacao"])}</p>
  <h3>Regras</h3><ul>{regras}</ul>
  <dl><dt>Usar em</dt><dd>{html.escape(e["usar"])}</dd><dt>Evitar em</dt><dd>{html.escape(e["evitar"])}</dd><dt>Combina com</dt><dd>{html.escape(e["combina"])}</dd></dl>
  <button type="button" class="copia" data-slug="{e["slug"]}">Copiar CSS do estilo</button>
 </div>
</article>''')

css_estilos = "\n".join(f"/* est:{e['slug']} */\n{e['css']}\n/* /est */" for e in E)
dados_js = json.dumps({e["slug"]: e["css"] for e in E}, ensure_ascii=False)
chips = '<button type="button" aria-pressed="true" data-f="">Todos</button>' + "".join(f'<button type="button" aria-pressed="false" data-f="{html.escape(f)}">{html.escape(f)}</button>' for f in familias)

pagina = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Estilos · Fundos</title>
<meta name="description" content="Biblioteca de estilos de interface com exemplos vivos: neumorfismo, claymorfismo, vidro, editorial, brutalismo e misturas.">
<link rel="stylesheet" href="../vidro/vidro.css">
<style>
{fontes}
*{{box-sizing:border-box;margin:0;padding:0}}
html{{background:#07070b;color:#fff;font:400 16px/1.55 "DM Sans",system-ui,sans-serif;-webkit-font-smoothing:antialiased}}
a{{color:inherit}}
:focus-visible{{outline:2px solid #fff;outline-offset:3px}}
.topo{{padding:clamp(56px,8vw,112px) clamp(20px,5vw,96px) clamp(32px,4vw,56px);max-width:1440px;margin:0 auto}}
.topo .volta{{font-size:15px;color:rgba(255,255,255,.8);text-decoration:none}}
.topo h1{{margin-top:24px;font-size:clamp(44px,calc(24px + 5.556vw),104px);font-weight:400;line-height:.98;letter-spacing:-.045em}}
.topo h1 em{{font-family:"Instrument Serif",Georgia,serif;font-style:italic;color:#b6a6f0;letter-spacing:-.015em}}
.topo p{{margin-top:24px;max-width:62ch;font-size:clamp(17px,calc(16px + .278vw),20px);color:rgba(255,255,255,.78)}}
.filtros{{position:sticky;top:0;z-index:5;background:rgba(7,7,11,.88);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-top:1px solid rgba(255,255,255,.1);border-bottom:1px solid rgba(255,255,255,.1)}}
.filtros div{{max-width:1440px;margin:0 auto;padding:12px clamp(20px,5vw,96px);display:flex;gap:8px;align-items:center;flex-wrap:wrap}}
.filtros button{{height:40px;padding:0 14px;border-radius:999px;border:0;background:rgba(255,255,255,.06);color:rgba(255,255,255,.75);font:inherit;font-size:14px;cursor:pointer}}
.filtros button[aria-pressed="true"]{{background:#fff;color:#0a0a10}}
@media (max-width:767px){{.filtros div{{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none}}.filtros div::-webkit-scrollbar{{display:none}}.filtros button{{flex:none}}.filtros input{{flex:0 0 220px}}}}
.filtros input{{flex:1 1 220px;height:40px;border-radius:999px;border:1px solid rgba(255,255,255,.2);background:rgba(255,255,255,.04);color:#fff;font:inherit;padding:0 18px}}
.lista{{max-width:1440px;margin:0 auto;padding:0 clamp(20px,5vw,96px) 120px}}
.estilo{{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(300px,1fr);gap:clamp(28px,4vw,56px);padding:clamp(40px,5vw,72px) 0;border-bottom:1px solid rgba(255,255,255,.1);scroll-margin-top:70px}}
.estilo[hidden]{{display:none}}
.txt .n{{font-size:13px;color:#b6a6f0}}
.txt h2{{font-size:clamp(30px,calc(20px + 2.6vw),48px);font-weight:400;letter-spacing:-.04em;line-height:1.02;margin-top:6px}}
.txt .sens{{margin-top:14px;color:rgba(255,255,255,.82)}}
.txt h3{{margin-top:22px;font-size:14px;font-weight:500;color:rgba(255,255,255,.55)}}
.txt ul{{margin-top:8px;padding-left:18px;font-size:15px;color:rgba(255,255,255,.78)}}.txt li{{margin-top:4px}}
.txt dl{{margin-top:18px;display:grid;grid-template-columns:auto 1fr;gap:6px 14px;font-size:15px}}
.txt dt{{color:rgba(255,255,255,.55)}}.txt dd{{color:rgba(255,255,255,.85)}}
.copia{{margin-top:22px;height:44px;padding:0 20px;border-radius:999px;border:0;background:#fff;color:#0a0a10;font:500 15px "DM Sans",system-ui,sans-serif;cursor:pointer}}
.vazio{{padding:80px 0;color:rgba(255,255,255,.55)}}
/* estrutura da amostra (igual para todos os estilos) */
.am{{position:relative;isolation:isolate;overflow:hidden;border-radius:22px;padding:clamp(24px,3vw,40px);display:grid;grid-template-columns:1.35fr 1fr;gap:28px;align-items:center;min-height:400px}}
.am > canvas{{position:absolute;inset:0;width:100%;height:100%;z-index:-1;display:block}}
.am h3{{margin:10px 0 8px;line-height:1.05}}
.am p{{font-size:16px;line-height:1.5}}
.am-chip{{display:inline-block}}
.am-acoes{{display:flex;gap:10px;margin-top:20px;flex-wrap:wrap;align-items:center}}
.am-btn{{border:0;cursor:pointer;font-size:15px;display:inline-flex;align-items:center;justify-content:center}}
.am-lado{{display:grid;gap:18px;justify-items:start;align-content:center}}
.am-campo{{display:grid;gap:6px;font-size:13px;width:100%}}
.am-campo input{{height:44px;padding:0 14px;font:inherit;font-size:15px;width:100%;outline:0}}
.am-campo input:focus-visible{{outline:2px solid currentColor;outline-offset:2px}}
.am-linha{{display:flex;align-items:center;gap:10px;font-size:14px}}
.am-toggle{{width:52px;height:30px;border-radius:999px;border:0;position:relative;cursor:pointer;padding:0;flex:none}}
.am-toggle i{{position:absolute;top:3px;left:3px;width:24px;height:24px;border-radius:50%;background:#fff;transition:transform .2s}}
.am-toggle[aria-checked="true"] i{{transform:translateX(22px)}}
.am-icone{{width:46px;height:46px;border:0;display:inline-flex;align-items:center;justify-content:center;font-size:18px;cursor:pointer}}
@media (max-width:1023px){{.estilo{{grid-template-columns:1fr}}}}
@media (max-width:640px){{.am{{grid-template-columns:1fr}}}}
{css_estilos}
</style>
</head>
<body>
<header class="topo">
 <a class="volta" href="../">← Fundos</a>
 <h1>Estilos <em>vivos</em></h1>
 <p>{len([e for e in E if not e["mistura"]])} estilos de interface e {len([e for e in E if e["mistura"]])} misturas, cada um com componentes de verdade (card, botões, campo, interruptor, ícone) para você clicar, comparar e copiar. Escolha o estilo, combine com uma planta de composição e um fundo da biblioteca.</p>
</header>
<div class="filtros"><div>{chips}<input id="q" type="search" placeholder="Buscar: vidro, macio, luxo, saúde…" aria-label="Buscar estilos"></div></div>
<main class="lista">
{"".join(cards)}
<p class="vazio" id="vazio" hidden>Nenhum estilo com isso.</p>
</main>
<script>window.Vidro={{opcoes:{{}}}}</script>
<script src="../motor.js"></script>
<script>
const CSS={dados_js};
fetch("../catalogo.json").then(r=>r.json()).then(cat=>{{
  const io=new IntersectionObserver(es=>es.forEach(en=>{{const c=en.target;if(en.isIntersecting&&!c._m){{const f=cat.find(x=>x.slug===c.dataset.fundo);if(f){{c._m=Fundos.montar(c,f,c.dataset.cores?{{cores:JSON.parse(c.dataset.cores)}}:null,{{fps:30}})}}}}}}),{{rootMargin:"200px"}});
  document.querySelectorAll("canvas[data-fundo]").forEach(c=>io.observe(c))}});
document.addEventListener("click",e=>{{const t=e.target.closest(".am-toggle");if(t)t.setAttribute("aria-checked",t.getAttribute("aria-checked")!=="true");
  const c=e.target.closest(".copia");if(c){{const s=c.dataset.slug;navigator.clipboard.writeText(`/* Estilo ${{s}} — biblioteca de fundos */\\n`+CSS[s]).then(()=>{{const t=c.textContent;c.textContent="Copiado";setTimeout(()=>c.textContent=t,1500)}},()=>c.textContent="Não deu para copiar")}}}});
const norm=t=>t.normalize("NFD").replace(/[\\u0300-\\u036f]/g,"").toLowerCase();
const es=[...document.querySelectorAll(".estilo")];es.forEach(x=>x.dataset.b=norm(x.dataset.b));let fam="";
function aplica(){{const q=norm(document.getElementById("q").value.trim());let n=0;es.forEach(x=>{{const ok=(!fam||x.dataset.fam===fam)&&(!q||q.split(/\\s+/).every(w=>x.dataset.b.includes(w)));x.hidden=!ok;if(ok)n++}});document.getElementById("vazio").hidden=n>0}}
document.getElementById("q").addEventListener("input",aplica);
document.querySelectorAll(".filtros button").forEach(b=>b.addEventListener("click",()=>{{fam=b.dataset.f;document.querySelectorAll(".filtros button").forEach(x=>x.setAttribute("aria-pressed",x===b));aplica()}}));
</script>
<script src="../vidro/vidro.js"></script>
</body>
</html>'''
(REPO/"estilos"/"index.html").write_text(pagina)

# estilos.json para o montador: botões, voz do título e cores de cada estilo
import re
def regra(css, sel):
    m = re.search(r"(?:^|\n|\})" + re.escape(sel) + r"\{([^}]*)\}", css); return m.group(1) if m else ""
def decl(txt): return [d.strip() for d in re.split(r";(?![^(]*\))", txt) if d.strip()]
js = {}
for e in E:
    R = f'.est-{e["slug"]}'; css = e["css"]; raiz = regra(css, R); h3 = decl(regra(css, R + " h3"))
    cores = re.findall(r"#[0-9a-f]{3,6}", raiz); f, t = cores[-2], cores[-1]
    if e["slug"] == "memphis": f, t = "#fff8ec", "#111"
    ac = re.search(r"aria-checked=true\](?: i)?\{background:([^;}]*)", css).group(1); ac = re.findall(r"#[0-9a-f]{3,6}", ac)[-1]
    ac = {"glassmorfismo": "#d13a78", "brutalismo": "#0000ff", "vidro-liquido": "#8fa3c8", "mix-clay-vidro": "#6846e0"}.get(e["slug"], ac)
    seis = lambda h: h if len(h) == 7 else "#" + "".join(x * 2 for x in h[1:])
    cor = [d for d in h3 if re.match(r"(color|background|-webkit-background|text-shadow)", d)]
    voz = [d for d in h3 if re.match(r"(font-family|font-weight|font-style|letter-spacing|text-transform)", d)]
    val = lambda k: next((d.split(":", 1)[1] for d in voz if d.startswith(k + ":")), None)
    esp = val("letter-spacing")
    # só as regras de botão do estilo
    bot = "\n".join(m.group(0).strip() for m in re.finditer(r"\.est-[\w-]+ \.am-(?:btn|p|s)\b[^{}]*\{[^}]*\}", css))
    js[e["slug"]] = dict(nome=e["nome"], familia=e["familia"], vidro=e["vidro"], f=seis(f), t=seis(t), a=seis(ac),
        fonte=re.search(r"font-family:([^;}]*)", raiz).group(1), fonteTitulo=val("font-family"), peso=int(val("font-weight") or 400),
        italico=val("font-style") == "italic", caixaAlta=val("text-transform") == "uppercase", espaco=float(esp.replace("em", "")) if esp else -.02,
        titulo=";".join(voz), corTitulo=";".join(cor), botoes=bot)
(REPO/"estilos"/"estilos.json").write_text(json.dumps(js, ensure_ascii=False, indent=1))
# md para a skill
md = ["# Biblioteca de estilos", "",
 f"{len(E)} estilos e misturas, com exemplos vivos (card, botões, campo, interruptor, ícone) e CSS para copiar em https://dudugomes-student.github.io/fundos/estilos/ (cópia em `assets/estilos.html`).", "",
 "Como usar: proponha 2 ou 3 estilos que combinem com a marca (o Objeto de luz + Vidro líquido é o padrão da casa), mostre a página para o usuário escolher, e copie o CSS do estilo escolhido como ponto de partida, trocando as cores pelas do sistema calculado (`tokens.py`). Um estilo decide superfície, sombra, raio, cor e voz tipográfica; a composição vem de uma planta (`plantas.md`) e o fundo, da biblioteca de fundos.", "",
 "Misturar: um estilo manda na estrutura (cards, campos) e o outro entra só nos controles ou num detalhe. Nunca três estilos na mesma tela.", ""]
fam = None
for e in E:
    if e["familia"] != fam:
        fam = e["familia"]; md += [f"## {fam}", ""]
    md += [f"### {e['nome']} (`{e['slug']}`)", "", e["sensacao"], ""]
    md += [f"- {r}" for r in e["regras"]]
    md += ["", f"**Usar em:** {e['usar']}. **Evitar em:** {e['evitar']}. **Combina com:** {e['combina']}.", ""]
(REPO/"estilos"/"estilos-biblioteca.md").write_text("\n".join(md))
print(len(E), "estilos")
