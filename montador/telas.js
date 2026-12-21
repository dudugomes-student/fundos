/* telas.js — as plantas de composição em código. Telas.pagina(cfg) devolve o HTML completo de uma primeira tela.
   O montador usa a mesma saída na prévia e no "copiar": o que se vê é o que se leva. */
(function(){
"use strict";
const T=window.Telas={};
const hex=h=>{h=h.replace("#","");if(h.length===3)h=h.replace(/./g,"$&$&");const n=parseInt(h,16);return[n>>16&255,n>>8&255,n&255]};
const paraHex=v=>"#"+v.map(x=>Math.round(Math.max(0,Math.min(255,x))).toString(16).padStart(2,"0")).join("");
const mix=(a,b,k)=>{a=hex(a);b=hex(b);return paraHex(a.map((v,i)=>v+(b[i]-v)*k))};
const lum=h=>{const f=v=>{v/=255;return v<=.04045?v/12.92:Math.pow((v+.055)/1.055,2.4)};const c=hex(h);return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
const contraste=(a,b)=>{a=lum(a);b=lum(b);return(Math.max(a,b)+.05)/(Math.min(a,b)+.05)};
/* leva a cor em direção ao texto até passar no contraste sobre o fundo */
const legivel=(c,fundo,alvo)=>{const para=lum(fundo)>.4?"#000000":"#ffffff";for(let k=0;k<=1;k+=.05){const m=mix(c,para,k);if(contraste(m,fundo)>=alvo)return m}return para};
Object.assign(T,{hex,mix,lum,contraste,legivel});
/* as 4 cores do fundo animado a partir do fundo da página e do acento */
T.coresFundo=(f,a)=>lum(f)<.3?[f,mix(a,f,.62),a,mix(a,"#ffffff",.82)]:[mix(f,a,.42),mix(f,a,.2),mix(f,"#ffffff",.75),a];

/* fundos que já são um objeto sozinho no escuro: não recebem recorte de forma */
T.OBJETOS=["bolha-de-vidro","buraco-negro","eclipse","lua","anel-de-fumaca","globo-de-pontos","galaxia","aneis-neon","orbitas"];
/* objeto fora do centro da caixa quadrada: [desloca x %, desloca y %, amplia] */
T.CENTRO={lua:[-18,12,1.9]};
/* fundos que já têm horizonte próprio: na planta Horizonte ocupam a tela toda */
T.PAISAGENS=["campo-de-flores","mar","dunas","cordilheira","crepusculo","horizonte-neon","nuvens","ceu","miragem"];

const BASE=`
*{box-sizing:border-box;margin:0}
html{background:var(--f);color:var(--t);font-family:var(--fonte);font-size:16px;-webkit-font-smoothing:antialiased;-webkit-text-size-adjust:100%}
a{color:inherit;text-decoration:none}
:focus-visible{outline:2px solid var(--t);outline-offset:3px}
.tela{--margem:clamp(20px,5vw,120px);--barra:72px;--botao:52px;--fs-apoio:clamp(17px,calc(16px + .278vw),20px);
 --v:color-mix(in srgb,var(--f) 82%,transparent);
 position:relative;height:100svh;min-height:640px;overflow:hidden;isolation:isolate;background:var(--f)}
.palco{position:absolute;inset:0;width:100%;height:100%;z-index:-3;isolation:isolate;background:var(--f);overflow:hidden}
.palco canvas{position:absolute;inset:0;width:100%;height:100%;display:block}
.escuro .palco canvas{mix-blend-mode:lighten}   /* o preto do fundo animado vira a cor da página */
.claro:not(.obj) .palco::after{content:"";position:absolute;inset:0;background:var(--piso,transparent);mix-blend-mode:lighten}   /* e, na página clara, vira o tom mais escuro da paleta */
.obj .palco canvas{transform:var(--ajuste,none)}
.calma{position:absolute;inset:0;z-index:-2;pointer-events:none}
.barra{position:absolute;inset:0 0 auto;height:var(--barra);padding:0 var(--margem);display:grid;grid-template-columns:1fr auto 1fr;align-items:center;z-index:5}
.tela::before{content:"";position:absolute;inset:0 0 auto;height:150px;z-index:-1;pointer-events:none;background:linear-gradient(color-mix(in srgb,var(--f) 78%,transparent) 35%,transparent)}
.nome{font-size:18px;font-weight:600;letter-spacing:-.015em;padding:12px 0;justify-self:start}
.links{display:flex;gap:clamp(24px,2.8vw,40px);font-size:15px}
.links a{padding:12px 0;opacity:.9;transition:opacity .15s}.links a:hover{opacity:1}
.am-btn{appearance:none;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:10px;white-space:nowrap;font-size:15px;font-weight:500}
.tela .am-btn{height:var(--botao)}
.tela .barra .am-btn{height:44px;justify-self:end;padding:0 20px;font-size:15px}
.menu{display:none;justify-self:end}
.menu summary{list-style:none;cursor:pointer;height:44px;padding:0 4px 0 16px;display:flex;align-items:center;gap:10px;font-size:15px;font-weight:500}
.menu summary::-webkit-details-marker{display:none}
.menu summary i{width:20px;height:10px;border-top:2px solid;border-bottom:2px solid;transition:height .2s}
.menu[open] summary i{height:2px}
.menu nav{position:absolute;inset:var(--barra) 0 auto;padding:12px var(--margem) 28px;background:var(--f);display:grid;box-shadow:0 30px 40px -30px rgba(0,0,0,.5)}
.menu nav a{padding:16px 0;font-size:22px;border-bottom:1px solid color-mix(in srgb,var(--t) 14%,transparent)}
.titulo{font-weight:400;letter-spacing:-.045em;line-height:.98;text-wrap:balance;font-size:clamp(44px,calc(24px + 5.556vw),104px)}
.titulo span{display:block}
.apoio{font-size:var(--fs-apoio);line-height:1.5;max-width:44ch;text-wrap:pretty}
.acoes{display:flex;gap:12px;flex-wrap:wrap}
@media (max-width:899px){.links,.tela .barra .am-btn{display:none}.barra{grid-template-columns:1fr auto}.menu{display:block}}
@media (max-width:767px){.tela{--barra:60px;--botao:50px}.acoes{flex-direction:column;width:100%;max-width:340px}.acoes .am-btn{width:100%}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
.sem-webgl .palco{filter:none}
`;
/* disco: qualquer textura vira um objeto redondo; um fundo que já é objeto só perde a borda da caixa */
const DISCO=`.palco{inset:auto;border-radius:50%;aspect-ratio:1;height:auto}
.obj .palco{border-radius:0;-webkit-mask:radial-gradient(closest-side,#000 82%,transparent);mask:radial-gradient(closest-side,#000 82%,transparent)}
`;
const P=T.PLANTAS={
"centro-radial":{nome:"Centro radial",css:`
.calma{background:radial-gradient(ellipse min(74vw,940px) clamp(270px,42svh,400px) at 50% 50%,var(--v) 30%,transparent 78%)}
.meio{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:var(--barra) var(--margem) 6svh}
.titulo{max-width:16ch}.apoio{margin-top:clamp(24px,2.2vw,32px)}.acoes{margin-top:clamp(32px,3.3vw,48px);justify-content:center}
@media (max-width:767px){.calma{background:radial-gradient(ellipse 96vw 46svh at 50% 48%,var(--v) 48%,transparent 88%)}}`,
 html:t=>`<div class="meio">${t.titulo}${t.apoio}${t.acoes}</div>`},

"horizonte":{nome:"Horizonte",css:`
.palco{inset:62% -8% 0;width:116%;height:38%;clip-path:ellipse(62% 100% at 50% 100%)}
.paisagem .palco{inset:0;width:100%;height:100%;clip-path:none}
.calma{background:radial-gradient(ellipse 60% 26% at 50% 64%,color-mix(in srgb,var(--a) 38%,transparent),transparent 70%)}
.paisagem .calma{background:radial-gradient(ellipse min(74vw,960px) 46svh at 50% 40%,var(--v) 52%,transparent 88%)}
.ceu{position:absolute;inset:0 var(--margem) calc(38% + var(--botao)/2 + 26px);display:flex;flex-direction:column;align-items:center;justify-content:flex-end;text-align:center;padding-top:var(--barra)}
.titulo{max-width:15ch;font-size:clamp(40px,min(calc(24px + 4.8vw),11.5svh),96px)}.apoio{margin-top:clamp(16px,2svh,28px)}
.linha{position:absolute;left:50%;top:62%;transform:translate(-50%,-50%)}
@media (max-width:767px){.palco{inset:66% -30% 0;width:160%;height:34%}.paisagem .palco{inset:52% 0 0;width:100%;height:48%;-webkit-mask:linear-gradient(transparent,#000 45%);mask:linear-gradient(transparent,#000 45%)}.ceu{bottom:calc(34% + var(--botao)/2 + 22px)}.linha{top:66%}}`,
 html:t=>`<div class="ceu">${t.titulo}${t.apoio}</div><div class="linha">${t.principal}</div>`},

"diagonal-editorial":{nome:"Diagonal editorial",serifa:1,css:`
.calma{background:linear-gradient(to top,color-mix(in srgb,var(--f) 86%,transparent) 12%,transparent 62%),linear-gradient(100deg,var(--v),transparent 46%)}
.nota{position:absolute;top:calc(var(--barra) + 48px);left:var(--margem);max-width:32ch;font-size:16px}
.titulo{position:absolute;left:var(--margem);bottom:clamp(40px,7svh,96px);font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;letter-spacing:-.015em;line-height:.92;text-transform:none;font-size:min(calc(33.3px + 6.6vw),var(--vwe),130px);white-space:nowrap}
.titulo span{padding-left:.9em}
.canto{position:absolute;right:var(--margem);bottom:clamp(40px,7svh,96px)}
@media (max-width:767px){.nota{max-width:28ch;top:calc(var(--barra) + 24px)}.titulo{bottom:calc(6svh + var(--botao) + 28px)}.titulo{font-size:max(38px,min(var(--vwm),15vw));white-space:normal}.titulo span{padding-left:.5em}.canto{right:auto;left:var(--margem);bottom:6svh}}`,
 html:t=>`${t.apoio.replace('class="apoio"','class="apoio nota"')}${t.titulo}<div class="canto">${t.principal}</div>`},

"tercos":{nome:"Terços",css:DISCO+`
.palco{width:min(84svh,47vw);left:72%;top:44%;transform:translate(-50%,-50%)}
.obj .palco{width:min(110svh,66vw)}
.bloco{position:absolute;left:var(--margem);top:50%;transform:translateY(-46%);width:min(43vw,600px)}
.calma{background:linear-gradient(90deg,color-mix(in srgb,var(--f) 84%,transparent) 40%,transparent 56%)}
.titulo{font-size:clamp(40px,calc(24px + 3.5vw),76px)}.apoio{margin-top:clamp(20px,2vw,28px)}.acoes{margin-top:clamp(28px,2.8vw,40px)}
@media (max-width:767px){.palco{width:min(88vw,40svh);left:50%;top:calc(var(--barra) + 20svh)}.obj .palco{width:min(108vw,50svh)}.bloco{width:auto;right:var(--margem);top:auto;bottom:5svh;transform:none}.calma{background:linear-gradient(to top,var(--f) 42%,transparent 62%)}.acoes .am-s{display:none}}`,
 html:t=>`<div class="bloco">${t.titulo}${t.apoio}${t.acoes}</div>`},

"letreiro-atras":{nome:"Letreiro atrás do objeto",palavra:.86,css:`
.palavra{position:absolute;left:0;right:0;top:calc(var(--barra) + 1.5svh);text-align:center;white-space:nowrap;font-size:min(var(--vw),50svh);line-height:1;letter-spacing:-.045em;z-index:0}
.palco{z-index:1;inset:auto -2%;width:104%;top:calc(var(--barra) + 1.5svh + min(var(--vw),50svh)*.66);height:40svh;clip-path:url(#fita)}
.obj .palco{clip-path:none;height:62svh;top:20svh;-webkit-mask:radial-gradient(ellipse closest-side,#000 70%,transparent);mask:radial-gradient(ellipse closest-side,#000 70%,transparent)}
.escuro.obj .palco{mix-blend-mode:lighten;background:#000}
.pe{position:absolute;left:var(--margem);right:var(--margem);bottom:clamp(28px,5svh,56px);display:flex;justify-content:space-between;align-items:flex-end;gap:32px;z-index:2}
.pe .titulo{font-family:"Instrument Serif",Georgia,serif;font-style:italic;font-weight:400;letter-spacing:-.01em;line-height:1.02;text-transform:none;font-size:clamp(32px,calc(24px + 1.9vw),52px);max-width:16em}
@media (max-width:767px){.palco{height:38svh}.pe{flex-direction:column;align-items:flex-start}.palavra{top:calc(var(--barra) + 5svh)}.palco{top:calc(var(--barra) + 5svh + min(var(--vw),50svh)*.68)}.pe>.am-btn{width:100%;max-width:340px}}`,
 html:t=>`<svg width="0" height="0" style="position:absolute" aria-hidden="true"><clipPath id="fita" clipPathUnits="objectBoundingBox"><path d="M0 .16C.12 .1 .2 .02 .3 .04C.42 .07 .44 .36 .53 .36C.62 .36 .62 .03 .73 .02C.84 .01 .92 .1 1 .13L1 .86C.9 .98 .8 1 .7 .97C.6 .94 .58 .7 .5 .7C.41 .7 .38 .9 .28 .97C.18 1.02 .08 .93 0 .88Z"/></clipPath></svg><p class="palavra">${t.palavra}</p><div class="pe">${t.titulo}${t.principal}</div>`},

"ceu":{nome:"Céu",css:DISCO+`
.palco{width:min(108svh,96vw);left:50%;top:-4svh;transform:translate(-50%,-50%)}
.obj .palco{width:min(120svh,110vw);top:16svh}
.calma{background:linear-gradient(to top,var(--f) 36%,transparent 60%)}
.chao{position:absolute;inset:auto var(--margem) clamp(32px,6svh,72px);display:flex;flex-direction:column;align-items:center;text-align:center}
.titulo{max-width:17ch;font-size:clamp(42px,min(calc(24px + 4.4vw),10.5svh),90px)}.apoio{margin-top:clamp(16px,2.2svh,28px)}.acoes{margin-top:clamp(24px,3.6svh,40px);justify-content:center}
@media (max-width:767px){.palco{width:118vw;top:6svh}.obj .palco{width:120vw;top:22svh}.acoes .am-s{display:none}}`,
 html:t=>`<div class="chao">${t.titulo}${t.apoio}${t.acoes}</div>`},

"escala-dramatica":{nome:"Escala dramática",css:DISCO+`
.palco{width:max(150svh,84vw);left:62%;top:52%;transform:translate(-50%,-50%)}
.obj .palco{width:max(150svh,90vw)}
.calma{background:radial-gradient(ellipse 52% 62% at 8% 100%,color-mix(in srgb,var(--f) 94%,transparent) 48%,transparent)}
.pequeno{position:absolute;left:var(--margem);bottom:clamp(32px,6svh,64px);max-width:380px}
.titulo{font-size:clamp(30px,calc(26.7px + .926vw),40px);letter-spacing:-.03em;line-height:1.05}.apoio{margin-top:14px;font-size:16px;max-width:36ch}.acoes{margin-top:24px}
@media (max-width:767px){.palco{width:150vw;left:60%;top:34%}.obj .palco{width:165vw}.calma{background:linear-gradient(to top,var(--f) 24%,transparent 54%)}.acoes .am-s{display:none}}`,
 html:t=>`<div class="pequeno">${t.titulo}${t.apoio}<div class="acoes">${t.principal}</div></div>`},

"tipografia-objeto":{nome:"Tipografia como objeto",linhas:.9,css:`
.palco{-webkit-mask:radial-gradient(ellipse 46% 44% at 62% 44%,#000 30%,transparent);mask:radial-gradient(ellipse 46% 44% at 62% 44%,#000 30%,transparent)}
.titulo{position:absolute;left:var(--margem);right:var(--margem);top:calc(var(--barra) + 3svh);height:calc(100% - var(--barra) - 24svh);display:flex;flex-direction:column;justify-content:center;white-space:nowrap;font-size:min(var(--vw),31svh);line-height:.96;letter-spacing:-.05em}
.pe{position:absolute;left:var(--margem);right:var(--margem);bottom:clamp(28px,5svh,56px);display:flex;justify-content:space-between;align-items:flex-end;gap:32px}
.calma{background:color-mix(in srgb,var(--f) 12%,transparent)}.escuro .calma{background:color-mix(in srgb,var(--f) 50%,transparent)}
@media (max-width:767px){.palco{-webkit-mask-image:radial-gradient(ellipse 80% 40% at 60% 40%,#000 30%,transparent);mask-image:radial-gradient(ellipse 80% 40% at 60% 40%,#000 30%,transparent)}.titulo{white-space:normal;font-size:min(var(--vwm),15svh);height:auto;top:calc(var(--barra) + 9svh);line-height:.94}.pe{flex-direction:column;align-items:flex-start;gap:22px}.pe>.am-btn{width:100%;max-width:340px}}`,
 html:t=>`${t.titulo}<div class="pe">${t.apoio}${t.principal}</div>`},

"texto-janela":{nome:"Texto-janela",linhas:.9,css:`
.janela{position:absolute;inset:0;z-index:-1;background:#000;color:#fff;mix-blend-mode:multiply;display:flex;align-items:center;padding:0 var(--margem) 24svh;padding-top:var(--barra)}
.claro .janela{background:#fff;color:#000;mix-blend-mode:screen}
.piso{position:absolute;inset:0;z-index:-2;background:var(--luz)}
.escuro .piso{mix-blend-mode:lighten}.claro .piso{mix-blend-mode:darken}
.fora{position:absolute;inset:0;z-index:-1;pointer-events:none;background:var(--f)}.escuro .fora{mix-blend-mode:lighten}.claro .fora{mix-blend-mode:darken}
.titulo{width:100%;white-space:nowrap;text-align:center;font-weight:800;font-size:min(var(--vw),30svh);line-height:.98;letter-spacing:-.05em}
.pe{position:absolute;left:var(--margem);right:var(--margem);bottom:clamp(32px,6svh,72px);display:flex;flex-direction:column;align-items:center;text-align:center;gap:26px}
.tela::before{display:none}
@media (max-width:767px){.titulo{white-space:normal;font-size:min(var(--vwm),15svh);line-height:.94;text-align:left}.janela{align-items:flex-start;padding-top:calc(var(--barra) + 8svh)}}`,
 html:t=>`<div class="piso" aria-hidden="true"></div><div class="janela">${t.titulo}</div><div class="fora" aria-hidden="true"></div><div class="pe">${t.apoio}${t.principal}</div>`},

"moldura":{nome:"Moldura",css:`
.palco{inset:auto;width:min(88svh,60vw);height:auto;aspect-ratio:1;left:50%;top:53%;transform:translate(-50%,-50%);-webkit-mask:radial-gradient(closest-side,transparent 85%,#000 85.4% 99.4%,transparent);mask:radial-gradient(closest-side,transparent 85%,#000 85.4% 99.4%,transparent)}
.obj .palco{width:min(120svh,84vw);-webkit-mask:radial-gradient(closest-side,#000 82%,transparent);mask:radial-gradient(closest-side,#000 82%,transparent)}
.calma{background:radial-gradient(circle at 50% 53%,transparent min(30svh,20vw),color-mix(in srgb,var(--a) 16%,transparent) min(46svh,31vw),transparent min(62svh,44vw))}
.obj .calma{background:radial-gradient(circle min(44svh,30vw) at 50% 53%,var(--v) 45%,transparent)}
.dentro{position:absolute;left:50%;top:53%;transform:translate(-50%,-50%);width:min(62svh,43vw);display:flex;flex-direction:column;align-items:center;text-align:center}
.titulo{font-size:min(clamp(34px,calc(22px + 3vw),66px),8.4svh)}.apoio{margin-top:2.4svh;font-size:17px;max-width:34ch}.acoes{margin-top:3.4svh}
@media (max-width:767px){.palco{width:min(94vw,54svh);top:44%}.obj .palco{width:min(118vw,64svh)}.calma{display:none}.obj .calma{display:block;background:radial-gradient(circle 46vw at 50% 44%,var(--v) 45%,transparent)}.dentro{top:44%;width:min(72vw,40svh)}.dentro .apoio{display:none}.titulo{font-size:min(10.4vw,5.6svh)}.dentro .acoes{display:none}.fora{display:flex!important}}
.fora{display:none;position:absolute;inset:auto var(--margem) 5svh;flex-direction:column;align-items:center;text-align:center;gap:22px}`,
 html:t=>`<div class="dentro">${t.titulo}${t.apoio}<div class="acoes">${t.principal}</div></div><div class="fora">${t.apoio}${t.principal}</div>`}
};

const esc=s=>String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
/* palavra de até 2 letras não fica sozinha na linha */
const cola=t=>String(t).replace(/ (\S{1,2})(?= |$)/g,"\u00a0$1");
/* largura do texto em 100 px, para o título encher a tela exatamente */
const cv=document.createElement("canvas").getContext("2d");
function largura(txt,e,peso,esp){cv.font=`${e.italico?"italic ":""}${peso} 100px ${e.fonteTitulo||e.fonte}`;if(e.caixaAlta)txt=txt.toUpperCase();return Math.max(1,cv.measureText(txt).width)/100+esp*txt.length}

/* cfg: {planta, estilo:{...}, slugEstilo, fundo:{slug,glsl,modo,interativo,params}, f, a, coresFundo, corMarca, textos:{marca,t1,t2,apoio,b1,b2,links[],zap}} · links: "url" ou {motor,vidroJs,vidroCss,dm,serif} embutidos */
T.pagina=function(c,r){
 const p=P[c.planta],e=c.estilo,x=c.textos,escuro=lum(c.f)<.3,t=escuro?(contraste(e.t,c.f)>=7?e.t:"#ffffff"):(contraste(e.t,c.f)>=7?e.t:"#141418");
 const sobre=contraste("#ffffff",c.a)>=4.5?"#ffffff":(contraste("#0a0a10",c.a)>=4.5?"#0a0a10":"#ffffff");
 const tm=e.vidro?` data-tom="${escuro?"escuro":"claro"}" data-tom-fixo=""`:"";
 const v=e.vidro?" vidro":"",f=e.vidro?" vidro forte":"";
 const zap=(x.zap||"").replace(/\D/g,""),href=zap?`https://wa.me/${zap.length<=11?"55"+zap:zap}`:"#contato";
 const principal=`<a class="am-btn am-p${f}" href="${href}">${esc(x.b1)}</a>`,sec=x.b2?`<a class="am-btn am-s${v}"${tm} href="#como">${esc(x.b2)}</a>`:"";
 const nav=x.links.filter(Boolean).map((l,i)=>`<a href="#s${i+1}">${esc(l)}</a>`).join("");
 const tx={titulo:`<h1 class="titulo">${cola(esc(x.t1))}${x.t2?` <span>${cola(esc(x.t2))}</span>`:""}</h1>`,apoio:x.apoio?`<p class="apoio">${esc(x.apoio)}</p>`:"",principal,acoes:`<div class="acoes">${principal}${sec}</div>`,palavra:esc(x.marca)};
 let vars="";
 const peso=c.planta==="texto-janela"?800:(e.peso||400);
 if(p.palavra)vars+=`--vw:${(p.palavra*100/largura(x.marca,e,Math.max(peso,500),-.045)).toFixed(2)}vw;`;
 if(p.linhas){const ls=[x.t1,x.t2].filter(Boolean),pal=ls.flatMap(l=>cola(l).split(" "));
  vars+=`--vw:${(p.linhas*98/Math.max(...ls.map(l=>largura(l,e,peso,-.05)))).toFixed(2)}vw;--vwm:${Math.min(24,86/Math.max(...pal.map(l=>largura(l,e,peso,-.05)))).toFixed(2)}vw;`}
 if(p.serifa){const es={fonteTitulo:'"Instrument Serif",Georgia,serif',italico:true},ls=[largura(x.t1,es,400,-.015),x.t2?largura(x.t2,es,400,-.015)+.9:0];
  vars+=`--vwe:${(70/Math.max(...ls)).toFixed(2)}vw;--vwm:${(88/Math.max(...ls)).toFixed(2)}vw;`}
 const cen=/tercos|ceu|escala|moldura/.test(c.planta)&&T.CENTRO[c.fundo.slug];
 const obj=T.OBJETOS.includes(c.fundo.slug),pais=T.PAISAGENS.includes(c.fundo.slug);
 const titCor=e.corTitulo&&!c.corMarca&&c.planta!=="texto-janela"?`.titulo{${e.corTitulo}}`:"";
 const marca=c.corMarca?(e.vidro?`.tela .am-p.vidro,.tela .am-p.vidro[data-tom],.tela .am-p.vidro[data-tom]:hover{--vd-tinta:linear-gradient(180deg,${mix(c.a,"#ffffff",.06)},${c.a});--vd-texto:${sobre}}`:
  `.tela .am-p{background:${c.a};color:${sobre}}.tela .am-s{background:color-mix(in srgb,var(--t) 10%,var(--f));color:var(--t)}`):"";
 const cores=c.planta==="texto-janela"&&!escuro?[mix(c.a,"#000000",.55),mix(c.a,"#000000",.25),c.a,mix(c.a,"#ffffff",.3)]:c.coresFundo;
 if(!escuro&&c.planta!=="texto-janela"&&lum(cores[0])>.25)vars+=`--piso:${mix(cores[0],"#000000",.12)};`;
 const def={slug:c.fundo.slug,glsl:c.fundo.glsl,modo:c.fundo.modo,interativo:c.fundo.interativo,params:{...c.fundo.params,cores}};
 const js=JSON.stringify(def).replace(/</g,"\\u003c");
 const tag=(u,cont)=>cont?`<script>\n${cont}\n<\/script>`:`<script src="${u}"><\/script>`;
 return `<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(x.marca)}: ${esc([x.t1,x.t2].filter(Boolean).join(" "))}</title>
<meta name="description" content="${esc(x.apoio)}">
<meta name="theme-color" content="${c.f}">
<!-- Planta: ${p.nome} · Estilo: ${e.nome} · Fundo: ${c.fundo.nome||c.fundo.slug} -->
${e.vidro?(r.cssVidro?`<style>\n${r.cssVidro}</style>`:`<link rel="stylesheet" href="${r.vidroCss}">`):""}
<style>
@font-face{font-family:"DM Sans";src:url(${r.dm}) format("woff2");font-weight:100 1000;font-display:swap}
@font-face{font-family:"Instrument Serif";font-style:italic;src:url(${r.serif}) format("woff");font-display:swap}
:root{--f:${c.f};--t:${t};--a:${c.a};--fonte:${e.fonte}}
${BASE.trim()}
/* voz do estilo: ${e.nome} */
.titulo,.palavra{${e.titulo}}
${titCor}
/* planta: ${p.nome} */${p.css}
/* botões do estilo */
${e.botoes}
${marca}
</style>
</head>
<body>
<main class="tela ${escuro?"escuro":"claro"}${obj?" obj":""}${pais?" paisagem":""} est-${c.slugEstilo}" style="${vars}--luz:${legivel(mix(c.a,c.f,escuro?.45:.2),c.f,escuro?3.3:3.6)}${cen?`;--ajuste:scale(${cen[2]}) translate(${cen[0]}%,${cen[1]}%)`:""}">
 <div class="palco" aria-hidden="true"><canvas id="palco"${/tercos|ceu|escala|moldura|horizonte/.test(c.planta)&&!pais?' data-vidro-ignora=""':""}></canvas></div>
 <div class="calma" aria-hidden="true"></div>
 <header class="barra">
  <a class="nome" href="#">${esc(x.marca)}</a>
  <nav class="links" aria-label="Seções">${nav}</nav>
  <a class="am-btn am-s${v}"${tm} href="${href}">${esc(x.contato||"Falar com a gente")}</a>
  <details class="menu"><summary>Menu <i aria-hidden="true"></i></summary><nav aria-label="Seções">${nav}<a href="${href}">${esc(x.contato||"Falar com a gente")}</a></nav></details>
 </header>
 ${p.html(tx)}
</main>
${tag(r.motor,r.jsMotor)}
<script>
const FUNDO=${js};
Fundos.montar(document.getElementById("palco"),FUNDO,null,{fps:30,cursor:document.querySelector(".tela")});
if(Fundos.erro)document.documentElement.classList.add("sem-webgl");
<\/script>
${e.vidro?tag(r.vidroJs,r.jsVidro):""}
</body>
</html>`};
})();
