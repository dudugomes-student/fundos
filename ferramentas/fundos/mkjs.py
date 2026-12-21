import json,sys
L=json.load(open(sys.argv[1]))
t=sys.argv[2] if len(sys.argv)>2 else "8"
js="""const L=%s;
document.getElementById('teste')?.remove();
const g=document.createElement('div');g.id='teste';g.style.cssText='position:fixed;inset:0;z-index:99999;background:#222;display:grid;grid-template-columns:repeat(4,1fr);gap:4px;padding:4px;overflow:auto';
document.body.appendChild(g);const erros=[];
for(const f of L){f.modo='tela';const w=document.createElement('div');w.style.cssText='position:relative';
const c=document.createElement('canvas');c.width=400;c.height=250;c.style.cssText='width:100%%;display:block';
const s=document.createElement('span');s.textContent=f.slug;s.style.cssText='position:absolute;left:4px;top:2px;color:#fff;font:11px sans-serif;background:#0008;padding:1px 3px';
w.append(c,s);g.appendChild(w);Fundos.erro='';const ok=Fundos.desenha(c,f,f.params,%s);if(Fundos.erro||!ok)erros.push(f.slug+': '+Fundos.erro);}
JSON.stringify(erros)""" % (json.dumps(L,ensure_ascii=False),t)
print(js)
