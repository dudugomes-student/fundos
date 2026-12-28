/* Fundos: motor WebGL2 próprio. Um contexto só, desenhado em quantos canvas forem preciso.
   Uso: Fundos.montar(canvas, fundo, ajustes?, opcoes?) -> {parar(), ajustar(a), trocar(f,a), pausar(b), quadro()}
   fundo = {slug, glsl, modo:"tela"|"pontos", interativo, params:{cores:[4 hex], velocidade, grao, escala, pontos?}}
   modo "tela": o glsl define  vec3 fundo(vec2 uv, vec2 p)
   modo "pontos": o glsl define  void ponto(float id, out vec2 pos, out float tam, out vec4 cor)  (cor.a = brilho)
   Disponível nos dois: T, u_c0..u_c3, u_mouse (cursor suavizado), u_ativo (0 a 1), u_puxa (velocidade do cursor),
   u_clique (x, y, segundos desde o último toque), u_dpr, u_res, h21(), ruido(), fbm(), paleta(). */
(function(){
"use strict";
const COMUM=`
uniform vec2 u_res,u_mouse,u_puxa;uniform vec3 u_clique;uniform float u_t,u_vel,u_grao,u_esc,u_dpr,u_ativo;uniform vec3 u_c0,u_c1,u_c2,u_c3;
#define T (u_t*u_vel)
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float ruido(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*f*(f*(f*6.-15.)+10.);
 return mix(mix(h21(i),h21(i+vec2(1,0)),u.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),u.x),u.y);}
float fbm(vec2 p){float s=0.,a=.5;mat2 m=mat2(1.6,1.2,-1.2,1.6);for(int i=0;i<5;i++){s+=a*ruido(p);p=m*p+vec2(17.3,9.1);a*=.5;}return s;}
vec3 paleta(float x){x=clamp(x,0.,1.)*3.;vec3 c=mix(u_c0,u_c1,smoothstep(0.,1.,x));c=mix(c,u_c2,smoothstep(1.,2.,x));return mix(c,u_c3,smoothstep(2.,3.,x));}
`;
const TELA_VS="#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0.,1.);}";
const TELA_FS=`#version 300 es
precision highp float;out vec4 O;${COMUM}
vec3 fundo(vec2 uv,vec2 p);
void main(){vec2 uv=gl_FragCoord.xy/u_res;vec2 p=(gl_FragCoord.xy-.5*u_res)/min(u_res.x,u_res.y)*u_esc;
 vec3 c=fundo(uv,p);c+=(h21(gl_FragCoord.xy+fract(u_t*7.)*311.)-.5)*u_grao;c+=(h21(gl_FragCoord.xy*1.7+3.)-.5)/255.;
 O=vec4(clamp(c,0.,1.),1.);}
`;
const PONTO_VS=`#version 300 es
precision highp float;out vec4 v_cor;${COMUM}
void ponto(float id,out vec2 pos,out float tam,out vec4 cor);
void main(){vec2 pos;float tam;vec4 cor;ponto(float(gl_VertexID),pos,tam,cor);
 float m=min(u_res.x,u_res.y);gl_Position=vec4(pos/u_esc*2.*m/u_res,0.,1.);gl_PointSize=max(tam*u_dpr,0.);v_cor=cor;}
`;
const PONTO_FS=`#version 300 es
precision highp float;in vec4 v_cor;out vec4 O;
void main(){float d=length(gl_PointCoord-.5);float a=1.-smoothstep(.22,.5,d);O=vec4(v_cor.rgb*v_cor.a*a,1.);}`;
const UN=["u_res","u_mouse","u_puxa","u_clique","u_t","u_vel","u_grao","u_esc","u_dpr","u_ativo","u_c0","u_c1","u_c2","u_c3"];
let cv,gl,progs=new Map();const F=window.Fundos={erro:""};
/* o sistema pode tomar o contexto (celular em segundo plano): enquanto isso o último quadro fica na tela; quando ele volta, tudo é refeito */
function contexto(){
 if(gl)return gl.isContextLost()?null:gl;
 if(!cv){cv=document.createElement("canvas");cv.addEventListener("webglcontextlost",e=>{e.preventDefault();progs.clear();fila.clear()});
  cv.addEventListener("webglcontextrestored",()=>{prepara();for(const m of vivos)m.quadro();acorda()})}
 gl=cv.getContext("webgl2",{antialias:false,alpha:false,depth:false,premultipliedAlpha:false});
 if(!gl){F.erro="sem webgl2";return null}
 return prepara()}
function prepara(){const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);progs.clear();fila.clear();return gl}
const chaveDe=f=>(f.modo==="pontos"?"p:":"t:")+f.slug+"\n"+f.glsl,fila=new Map();
function comeca(f){const pontos=f.modo==="pontos",p=gl.createProgram(),os=[];
 const fontes=pontos?[[gl.VERTEX_SHADER,PONTO_VS+f.glsl],[gl.FRAGMENT_SHADER,PONTO_FS]]:[[gl.VERTEX_SHADER,TELA_VS],[gl.FRAGMENT_SHADER,TELA_FS+f.glsl]];
 for(const[t,s]of fontes){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);gl.attachShader(p,o);os.push(o)}
 gl.bindAttribLocation(p,0,"a");gl.linkProgram(p);return{p,os,pontos}}
function programa(f){const k=chaveDe(f);if(progs.has(k))return progs.get(k);
 const{p,os,pontos}=fila.get(k)||comeca(f);fila.delete(k);let ok=true;
 for(const o of os)if(!gl.getShaderParameter(o,gl.COMPILE_STATUS)){F.erro=f.slug+": "+gl.getShaderInfoLog(o);console.error(F.erro);ok=false}
 const r=ok&&gl.getProgramParameter(p,gl.LINK_STATUS)?{p,pontos,u:Object.fromEntries(UN.map(n=>[n,gl.getUniformLocation(p,n)]))}:null;
 progs.set(k,r);return r}
/* prepara um fundo antes de mostrar, sem travar a página (compilação em paralelo quando o navegador tem) */
F.aquece=f=>new Promise(fim=>{if(!contexto())return fim();const k=chaveDe(f);if(progs.has(k))return fim();if(!fila.has(k))fila.set(k,comeca(f));
 const x=gl.getExtension("KHR_parallel_shader_compile"),t0=performance.now(),ve=()=>{const e=fila.get(k);if(!e||gl.isContextLost())return fim();
  if(!x||performance.now()-t0>4000||gl.getProgramParameter(e.p,x.COMPLETION_STATUS_KHR)){programa(f);fim()}else setTimeout(ve,12)};setTimeout(ve,0)});
const rgb=h=>{h=h.replace("#","");if(h.length===3)h=h.replace(/./g,"$&$&");const n=parseInt(h,16);return[(n>>16&255)/255,(n>>8&255)/255,(n&255)/255]};
F.rgb=rgb;
const PARADO={x:0,y:0,ativo:0,vx:0,vy:0,cx:0,cy:0,ct:99};
/* desenha um quadro no canvas alvo (2D); devolve false se não houver WebGL2 */
F.desenha=function(alvo,f,a,t,r){
 if(!contexto())return !!gl;const P=programa(f);if(!P)return false;r=r||PARADO;
 const w=alvo.width,h=alvo.height;if(!w||!h)return true;if(cv.width<w)cv.width=w;if(cv.height<h)cv.height=h;
 gl.viewport(0,0,w,h);gl.useProgram(P.p);const u=P.u;
 /* com superamostragem, k pixels se juntam num só na tela e o grão some; o fator devolve a força dele */
 gl.uniform2f(u.u_res,w,h);gl.uniform1f(u.u_t,t);gl.uniform1f(u.u_vel,a.velocidade);gl.uniform1f(u.u_grao,a.grao*Math.max(1,alvo._ss||1));gl.uniform1f(u.u_esc,a.escala);
 gl.uniform1f(u.u_dpr,alvo._dpr||1);gl.uniform1f(u.u_ativo,r.ativo);gl.uniform2f(u.u_mouse,r.x,r.y);gl.uniform2f(u.u_puxa,r.vx,r.vy);gl.uniform3f(u.u_clique,r.cx,r.cy,r.ct);
 const cs=a.cores.map(rgb);cs.forEach((c,i)=>gl.uniform3fv(u["u_c"+i],c));
 if(P.pontos){gl.disableVertexAttribArray(0);gl.clearColor(cs[0][0],cs[0][1],cs[0][2],1);gl.clear(gl.COLOR_BUFFER_BIT);
  gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);gl.drawArrays(gl.POINTS,0,Math.round(a.pontos||30000));gl.disable(gl.BLEND)}
 else{gl.enableVertexAttribArray(0);gl.drawArrays(gl.TRIANGLES,0,3)}
 const c=alvo._2d||(alvo._2d=alvo.getContext("2d",{alpha:false}));c.drawImage(cv,0,cv.height-h,w,h,0,0,w,h);return true};
/* controle de um canvas: tamanho, ritmo, pausa fora da tela, movimento reduzido, cursor e toque */
const vivos=new Set(),calmo=matchMedia("(prefers-reduced-motion: reduce)");let laco=0;
function gira(agora){laco=0;let algum=false;
 for(const m of vivos){if(!m.visivel||m.pausado||document.hidden)continue;
  const mexendo=m.r.ativo>.002||m.r.ct<4;if(calmo.matches&&!mexendo)continue;algum=true;
  if(agora-m.ult>=1000/m.fps-2){if(m.ult)m.mede(agora-m.ult);m.ult=agora;m.quadro(agora)}}
 if(algum)laco=requestAnimationFrame(gira)}
function acorda(){if(!laco)laco=requestAnimationFrame(gira)}
document.addEventListener("visibilitychange",acorda);
F.montar=function(canvas,f,ajustes,op={}){
 const m={f,a:Object.assign(JSON.parse(JSON.stringify(f.params)),ajustes||{}),fps:op.fps||30,res:op.res||1,visivel:true,ult:0,
  t0:performance.now()-(op.inicio||0)*1000,alvo:null,r:{...PARADO},tq:-1e9,tq0:0,q:1,med:0,lentos:0,rapidos:0,nasce:performance.now()};
 /* resolução: desenha acima da tela (superamostragem) e o navegador reduz, o que alisa linhas finas e bordas.
    Tela 1x desenha em 2x; tela 2x em 2,5x; tela 3x fica em 3x. Há um teto de pixels por canvas
    (celular menor), e a qualidade cai sozinha se o aparelho não der conta do ritmo, e volta quando sobra fôlego. */
 const toque=matchMedia("(pointer: coarse)").matches;
 const tamanho=()=>{const r=canvas.getBoundingClientRect(),dpr=devicePixelRatio||1;
  const ss=op.ss!=null?op.ss:(dpr<1.5?2:dpr<2.5?1.25:1);
  let d=Math.min(dpr*ss,3)*m.res*m.q;
  const teto=op.tetoPx||(toque?2.4e6:5.5e6),px=r.width*r.height*d*d;if(px>teto)d*=Math.sqrt(teto/px);
  d=Math.max(d,.5);
  const w=Math.max(1,Math.round(r.width*d)),h=Math.max(1,Math.round(r.height*d));
  if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;canvas._dpr=d;canvas._ss=d/dpr;m.quadro()}};
 m.mede=dt=>{if(dt>1000||performance.now()-m.nasce<2000)return;   /* volta de uma pausa não é lentidão */
  const alvo=1000/m.fps;m.med=m.med?m.med*.85+dt*.15:dt;
  if(m.med>alvo*1.45){m.rapidos=0;if(++m.lentos>20&&m.q>.45){m.q=Math.max(.45,m.q*.8);m.lentos=0;m.med=0;tamanho()}}
  else if(m.med<alvo*1.12){m.lentos=0;if(++m.rapidos>240&&m.q<1){m.q=Math.min(1,m.q*1.12);m.rapidos=0;m.med=0;tamanho()}}
  else{m.lentos=0;m.rapidos=0}};
 /* o cursor anda suave atrás do dedo; ativo sobe e desce devagar, para nada pular */
 let ultQ=0;
 m.quadro=(agora)=>{agora=agora||performance.now();const dt=Math.min(.1,ultQ?(agora-ultQ)/1000:0);ultQ=agora;
  const r=m.r,k=1-Math.exp(-dt*9);
  if(m.alvo){const nx=r.x+(m.alvo[0]-r.x)*k,ny=r.y+(m.alvo[1]-r.y)*k;
   r.vx=dt?(nx-r.x)/dt:0;r.vy=dt?(ny-r.y)/dt:0;r.x=nx;r.y=ny;r.ativo+=(1-r.ativo)*(1-Math.exp(-dt*5))}
  else{r.ativo*=Math.exp(-dt*2.5);r.vx*=.85;r.vy*=.85}
  r.ct=(agora-m.tq)/1000;
  const t=calmo.matches?6:(agora-m.t0)/1000;
  if(F.desenha(canvas,m.f,m.a,t,r)===false){reserva();m.parar()}};
 const reserva=()=>{const c=m.a.cores;if(op.capa){canvas.style.background=`center/cover no-repeat url(${op.capa})`;return}canvas.style.background=`radial-gradient(120% 90% at 20% 30%,${c[1]},transparent 60%),radial-gradient(90% 90% at 85% 70%,${c[2]},transparent 55%),${c[0]}`};
 m.ajustar=a=>{Object.assign(m.a,a);m.quadro()};
 m.pausar=b=>{m.pausado=b;if(!b)acorda()};
 m.trocar=(f2,a,capa)=>{m.f=f2;op.capa=capa||op.capa;if(canvas.style.background)reserva();m.a=Object.assign(JSON.parse(JSON.stringify(f2.params)),a||{});m.quadro()};
 const ro=new ResizeObserver(tamanho);ro.observe(canvas);
 const io=new IntersectionObserver(e=>{m.visivel=e[0].isIntersecting;if(m.visivel)acorda()});io.observe(canvas);
 const ponto=e=>{const r=canvas.getBoundingClientRect(),w=r.width,h=r.height,s=Math.min(w,h);return[(e.clientX-r.left-w/2)/s*m.a.escala,(r.bottom-e.clientY-h/2)/s*m.a.escala]};
 if(op.cursor){const alvo=op.cursor===true?canvas:op.cursor;
  m._mv=e=>{const p=ponto(e);if(!m.alvo){m.r.x=p[0];m.r.y=p[1]}m.alvo=p;acorda()};
  m._sai=e=>{if(e.pointerType!=="mouse"||e.type==="pointerleave")m.alvo=null};
  m._toca=e=>{const p=ponto(e);m.r.cx=p[0];m.r.cy=p[1];m.tq=performance.now();m._mv(e)};
  alvo.addEventListener("pointermove",m._mv);alvo.addEventListener("pointerleave",m._sai);alvo.addEventListener("pointerup",m._sai);
  alvo.addEventListener("pointerdown",m._toca);m._alvo=alvo}
 m.parar=()=>{vivos.delete(m);ro.disconnect();io.disconnect();
  if(m._alvo){for(const[n,fn]of[["pointermove",m._mv],["pointerleave",m._sai],["pointerup",m._sai],["pointerdown",m._toca]])m._alvo.removeEventListener(n,fn)}};
 vivos.add(m);tamanho();acorda();return m};
calmo.addEventListener("change",()=>{for(const m of vivos)m.quadro();acorda()});
})();
