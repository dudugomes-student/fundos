#!/usr/bin/env python3
"""Monta plantas x fundos recomendados x marcas no navegador e confere: contraste dos textos pelos pixels, textos que se batem,
texto fora da tela, área de toque e erros de código. Uso: auditoria.py [planta ...]  (sai em /tmp/montador-auditoria)"""
import asyncio, io, re, sys, pathlib, threading, functools, http.server
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
REPO = pathlib.Path(__file__).resolve().parents[2]; SAI = pathlib.Path("/tmp/montador-auditoria"); SAI.mkdir(exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Q, directory=str(REPO))); B = f"http://127.0.0.1:{srv.server_port}"
threading.Thread(target=srv.serve_forever, daemon=True).start()
JS = r"""()=>{const o=[];for(const [n,q] of [['titulo','.titulo'],['apoio','.apoio'],['palavra','.palavra'],['principal','main>.pe .am-p,main .acoes .am-p,.linha .am-p,.canto .am-p,.fora .am-p'],['secundario','.acoes .am-s'],['nome','.nome'],['links','.links a'],['menu','.menu summary'],['contato','.barra .am-btn']])
 for(const el of document.querySelectorAll(q)){const b=el.getBoundingClientRect(),s=getComputedStyle(el);if(b.width<2||s.visibility==='hidden')continue;
  const rs=[];const w=document.createTreeWalker(el,4);let t;while(t=w.nextNode()){if(!t.textContent.trim())continue;const g=document.createRange();g.selectNodeContents(t);for(const r of g.getClientRects())if(r.width>2)rs.push([r.left,r.top,r.right,r.bottom])}
  const cl=(s.webkitBackgroundClip||s.backgroundClip)==='text';
  if(rs.length)o.push({n,rs,cx:[b.left,b.top,b.right,b.bottom],toca:/principal|secund|links|menu|contato/.test(n),cores:cl?s.backgroundImage.match(/rgba?\([^)]+\)/g):[s.color],op:+s.opacity,fs:parseFloat(s.fontSize)})}return o}"""
ESC = "*{color:transparent!important;-webkit-text-fill-color:transparent!important;text-shadow:none!important}.titulo,.palavra{background-image:none!important}.menu i{opacity:0}"
def lum(a):
    c=a/255.;c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4);return c@np.array([.2126,.7152,.0722])
async def um(b, chave, pagina, larg, alt, sem, ruins):
    async with sem:
        pg = await b.new_page(viewport={"width":larg,"height":alt}); er=[]; pg.on("pageerror",lambda e:er.append("ERRO "+str(e)[:80]))
        async def serve(r): await r.fulfill(body=pagina, content_type="text/html")
        await pg.route("**/_t.html", serve); await pg.goto(B+"/_t.html"); await pg.wait_for_timeout(2500)
        await pg.screenshot(path=str(SAI/f"{chave}-{larg}.png")); d = await pg.evaluate(JS); f = er[:1]
        janela = "texto-janela" in chave
        if await pg.evaluate("document.scrollingElement.scrollWidth>innerWidth"): f.append("rolagem lateral")
        for x in d:
            l,t,r,bt = min(k[0] for k in x["rs"]),min(k[1] for k in x["rs"]),max(k[2] for k in x["rs"]),max(k[3] for k in x["rs"])
            if l<-1 or r>larg+1 or bt>alt+1 or t<-1: f.append(f'{x["n"]} fora da tela')
            if x["toca"] and x["cx"][3]-x["cx"][1]<43.5: f.append(f'{x["n"]} toque {x["cx"][3]-x["cx"][1]:.0f}px')
        for i,x in enumerate(d):
            for y in d[i+1:]:
                if {x["n"],y["n"]}=={"links"}: continue
                bat=any(min(p[2],q[2])-max(p[0],q[0])>3 and min(p[3],q[3])-max(p[1],q[1])>max(4,.12*max(x["fs"],y["fs"])) for p in (x["rs"] if not x["toca"] else [x["cx"]]) for q in (y["rs"] if not y["toca"] else [y["cx"]]))
                if bat and not {"palavra"}&{x["n"],y["n"]}: f.append(f'{x["n"]} bate em {y["n"]}')
        await pg.add_style_tag(content=ESC); pior={}
        for _ in range(2):
            im=np.asarray(Image.open(io.BytesIO(await pg.screenshot())).convert("RGB")).astype(float)
            for x in d:
                if x["n"]=="palavra" or (janela and x["n"]=="titulo"): continue
                for rr in x["rs"]:
                    l,t,r,bt=[max(0,int(round(v))) for v in rr];e=int((bt-t)*.16);reg=im[t+e:bt-e,l:r]
                    if not reg.size: continue
                    for c in x["cores"]:
                        v=[float(z) for z in re.findall(r"[\d.]+",c)]
                        if c.startswith("color("): v=[z*255 for z in v[:3]]+v[3:]
                        al=(v[3] if len(v)>3 else 1)*x["op"];lf=lum(al*np.array(v[:3])+(1-al)*reg);lb=lum(reg)
                        k=float(np.percentile((np.maximum(lf,lb)+.05)/(np.minimum(lf,lb)+.05),3))
                        if k<(3 if x["fs"]>=24 else 4.5): pior[x["n"]]=min(k,pior.get(x["n"],99))
            await pg.wait_for_timeout(1200)
        f+= [f"contraste {n} {k:.2f}" for n,k in pior.items()]
        if f: ruins.append((chave,larg,f))
        await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"])
        pg=await b.new_page(); await pg.goto(B+"/montador/index.html"); await pg.wait_for_function("window.Montador")
        L=await pg.evaluate("""(so)=>{const M=Montador,o=[];for(const pl of Object.keys(Telas.PLANTAS)){if(so.length&&!so.includes(pl))continue;
          for(const [i,k] of [0,1,3,5].entries()){const m=M.marcas[k],fs=M.plantas[pl].fundos,l=[...new Set([m.fundo,fs[i%fs.length],fs[(i+4)%fs.length]])];
           for(const fu of l){const fundo=M.cat.find(x=>x.slug===fu);o.push([`${pl}-${m.nome}-${fu}`.replace(/ /g,''),Telas.pagina({planta:pl,estilo:M.ests[m.estilo],slugEstilo:m.estilo,fundo,f:m.f,a:m.a,coresFundo:m.originais&&fu===m.fundo?fundo.params.cores:Telas.coresFundo(m.f,m.a),corMarca:true,textos:m.t},M.R)])}}}return o}""", sys.argv[1:])
        await pg.close(); sem=asyncio.Semaphore(2); ruins=[]
        await asyncio.gather(*[um(b,k,h,w,a,sem,ruins) for k,h in L for w,a in ((1440,900),(390,844))])
        for r in sorted(ruins): print(r[0],r[1],"|"," · ".join(dict.fromkeys(r[2])))
        print(len(L)*2,"telas,",len(ruins),"com problema"); await b.close()
asyncio.run(main())
