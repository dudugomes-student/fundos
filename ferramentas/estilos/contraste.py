#!/usr/bin/env python3
"""Mede o contraste real (pelos pixels) de cada texto dos estilos, em 3 instantes do fundo.
Uso: python3 ferramentas/estilos/contraste.py [slug ...]   -> lista só o que falha (4,5:1; 3:1 no texto grande)."""
import asyncio, io, re, sys, pathlib, threading, functools, http.server
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
REPO = pathlib.Path(__file__).resolve().parents[2]
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(REPO)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
JS = r"""am=>{const o=am.getBoundingClientRect(),out=[];
 const add=(nome,el,r,cores,fs,fw)=>out.push({nome,r:[r.left-o.left,r.top-o.top,r.right-o.left,r.bottom-o.top],cores,fs,fw});
 for(const [n,q] of [['etiqueta','.am-chip'],['título','h3'],['texto','.am-card p'],['principal','.am-p'],['secundário','.am-s'],['rótulo','.am-campo span'],['avisos','.am-linha span'],['ícone','.am-icone']]){
  const el=am.querySelector(q);const s=getComputedStyle(el);let c=[s.color];
  if((s.webkitBackgroundClip||s.backgroundClip)==='text'){c=s.backgroundImage.match(/rgba?\([^)]+\)/g)||c}
  const w=document.createTreeWalker(el,4);let t;while(t=w.nextNode()){if(!t.textContent.trim())continue;const g=document.createRange();g.selectNodeContents(t);for(const r of g.getClientRects())if(r.width>2)add(n,el,r,c,parseFloat(s.fontSize),+s.fontWeight)}}
 const i=am.querySelector('input'),b=i.getBoundingClientRect(),si=getComputedStyle(i),r={left:b.left+14,right:b.left+150,top:b.top+12,bottom:b.bottom-12};
 add('campo vazio',i,r,[getComputedStyle(i,'::placeholder').color],15,400);add('campo digitado',i,r,[si.color],15,400);return out}"""
ESCONDE = ".am *{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}.am input::placeholder{color:transparent!important}.am h3{background-image:none!important}.am h3::before,.am h3::after{visibility:hidden}"
def lum(a):
    c = a/255.; c = np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4); return c@np.array([.2126,.7152,.0722])
async def main():
    ruins = {}
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        for larg in (1440, 390):
            pg = await b.new_page(viewport={"width":larg,"height":1000})
            await pg.goto(f"http://127.0.0.1:{srv.server_port}/estilos/index.html"); await pg.wait_for_timeout(1500)
            await pg.add_style_tag(content=".filtros{display:none!important}*{transition:none!important;animation:none!important}")
            for art in await pg.query_selector_all(".estilo"):
                slug = await art.get_attribute("id")
                if sys.argv[1:] and slug not in sys.argv[1:]: continue
                am = await art.query_selector(".am"); await am.scroll_into_view_if_needed(); await pg.wait_for_timeout(900)
                dados = await am.evaluate(JS)
                h = await pg.add_style_tag(content=ESCONDE)
                for _ in range(3 if await am.query_selector("canvas") else 1):
                    im = np.asarray(Image.open(io.BytesIO(await am.screenshot())).convert("RGB")).astype(float)
                    for d in dados:
                        l,t,r,bt = [max(0,int(round(v))) for v in d["r"]]; reg = im[t:bt,l:r]
                        if not reg.size: continue
                        for c in d["cores"]:
                            v = [float(x) for x in re.findall(r"[\d.]+", c)]; al = v[3] if len(v)>3 else 1
                            if c.startswith("color("): v = [x*255 for x in v[:3]]
                            lf = lum(al*np.array(v[:3])+(1-al)*reg); lb = lum(reg)
                            k = float(np.percentile((np.maximum(lf,lb)+.05)/(np.minimum(lf,lb)+.05), 3))
                            alvo = 3 if d["fs"]>=24 or (d["fs"]>=18.66 and d["fw"]>=700) or d["nome"]=="ícone" else 4.5
                            if k < alvo:
                                q = ruins.setdefault(slug,{}); q[d["nome"]] = min(k, q.get(d["nome"],99))
                    await pg.wait_for_timeout(500)
                await h.evaluate("e=>e.remove()")
        await b.close()
    for s,q in ruins.items(): print(s, " · ".join(f"{n} {k:.2f}" for n,k in q.items()))
    print(len(ruins), "estilo(s) com falha")
asyncio.run(main())
