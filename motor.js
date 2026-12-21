/* Fundos: motor WebGL2 próprio. Um contexto só, desenhado em quantos canvas forem preciso.
   Uso: Fundos.montar(canvas, fundo, ajustes?) -> {parar(), ajustar(ajustes), quadro()}
   fundo = {slug, glsl, params:{cores:[4 hex], velocidade, grao, escala}} */
(function(){
"use strict";
const PRELUDIO=`#version 300 es
precision highp float;out vec4 O;
uniform vec2 u_res,u_mouse;uniform float u_t,u_vel,u_grao,u_esc,u_dpr,u_ativo;uniform vec3 u_c0,u_c1,u_c2,u_c3;
#define T (u_t*u_vel)
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float ruido(vec2 p){vec2 i=floor(p),f=fract(p);vec2 u=f*f*f*(f*(f*6.-15.)+10.);
 return mix(mix(h21(i),h21(i+vec2(1,0)),u.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),u.x),u.y);}
float fbm(vec2 p){float s=0.,a=.5;mat2 m=mat2(1.6,1.2,-1.2,1.6);for(int i=0;i<5;i++){s+=a*ruido(p);p=m*p+vec2(17.3,9.1);a*=.5;}return s;}
vec3 paleta(float x){x=clamp(x,0.,1.)*3.;vec3 c=mix(u_c0,u_c1,smoothstep(0.,1.,x));c=mix(c,u_c2,smoothstep(1.,2.,x));return mix(c,u_c3,smoothstep(2.,3.,x));}
vec3 fundo(vec2 uv,vec2 p);
void main(){vec2 uv=gl_FragCoord.xy/u_res;vec2 p=(gl_FragCoord.xy-.5*u_res)/min(u_res.x,u_res.y)*u_esc;
 vec3 c=fundo(uv,p);c+=(h21(gl_FragCoord.xy+fract(u_t*7.)*311.)-.5)*u_grao;c+=(h21(gl_FragCoord.xy*1.7+3.)-.5)/255.;
 O=vec4(clamp(c,0.,1.),1.);}
`;
const VS="#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0.,1.);}";
const UN=["u_res","u_mouse","u_t","u_vel","u_grao","u_esc","u_dpr","u_ativo","u_c0","u_c1","u_c2","u_c3"];
let cv,gl,progs=new Map();const F=window.Fundos={erro:"",linhasPreludio:PRELUDIO.split("\n").length-1};
function contexto(){
 if(gl&&!gl.isContextLost())return gl;
 if(!cv){cv=document.createElement("canvas");cv.addEventListener("webglcontextlost",e=>{e.preventDefault();progs.clear()})}
 gl=cv.getContext("webgl2",{antialias:false,alpha:false,depth:false,premultipliedAlpha:false});
 if(!gl){F.erro="sem webgl2";return null}
 const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW);
 gl.enableVertexAttribArray(0);gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0);progs.clear();return gl}
function programa(f){
 const k=f.slug+"\n"+f.glsl;if(progs.has(k))return progs.get(k);
 const p=gl.createProgram();let ok=true;
 for(const[t,s]of[[gl.VERTEX_SHADER,VS],[gl.FRAGMENT_SHADER,PRELUDIO+f.glsl]]){const o=gl.createShader(t);gl.shaderSource(o,s);gl.compileShader(o);
  if(!gl.getShaderParameter(o,gl.COMPILE_STATUS)){F.erro=f.slug+": "+gl.getShaderInfoLog(o);console.error(F.erro);ok=false}gl.attachShader(p,o)}
 gl.bindAttribLocation(p,0,"a");gl.linkProgram(p);
 const r=ok&&gl.getProgramParameter(p,gl.LINK_STATUS)?{p,u:Object.fromEntries(UN.map(n=>[n,gl.getUniformLocation(p,n)]))}:null;
 progs.set(k,r);return r}
const rgb=h=>{h=h.replace("#","");if(h.length===3)h=h.replace(/./g,"$&$&");const n=parseInt(h,16);return[(n>>16&255)/255,(n>>8&255)/255,(n&255)/255]};
F.rgb=rgb;
/* desenha um quadro no canvas alvo (2D); devolve false se não houver WebGL2 */
F.desenha=function(alvo,f,a,t,rato){
 if(!contexto())return false;const P=programa(f);if(!P)return false;
 const w=alvo.width,h=alvo.height;if(!w||!h)return true;if(cv.width<w)cv.width=w;if(cv.height<h)cv.height=h;
 gl.viewport(0,0,w,h);gl.useProgram(P.p);const u=P.u;
 gl.uniform2f(u.u_res,w,h);gl.uniform1f(u.u_t,t);gl.uniform1f(u.u_vel,a.velocidade);gl.uniform1f(u.u_grao,a.grao);gl.uniform1f(u.u_esc,a.escala);
 gl.uniform1f(u.u_dpr,alvo._dpr||1);gl.uniform1f(u.u_ativo,rato?1:0);gl.uniform2f(u.u_mouse,rato?rato[0]:0,rato?rato[1]:0);
 a.cores.forEach((c,i)=>gl.uniform3fv(u["u_c"+i],rgb(c)));
 gl.drawArrays(gl.TRIANGLES,0,3);
 const c=alvo._2d||(alvo._2d=alvo.getContext("2d"));c.drawImage(cv,0,cv.height-h,w,h,0,0,w,h);return true};
/* controle de um canvas: tamanho, ritmo, pausa fora da tela, movimento reduzido, cursor */
const vivos=new Set(),calmo=matchMedia("(prefers-reduced-motion: reduce)");let laco=0;
function gira(agora){laco=0;let algum=false;
 for(const m of vivos){if(!m.visivel||m.pausado||document.hidden)continue;algum=true;
  if(agora-m.ult>=1000/m.fps-2){m.ult=agora;m.quadro(agora)}}
 if(algum&&!calmo.matches)laco=requestAnimationFrame(gira)}
function acorda(){if(!laco&&!calmo.matches)laco=requestAnimationFrame(gira)}
document.addEventListener("visibilitychange",acorda);
F.montar=function(canvas,f,ajustes,op={}){
 const m={f,a:Object.assign(JSON.parse(JSON.stringify(f.params)),ajustes||{}),fps:op.fps||30,res:op.res||1,visivel:true,ult:0,rato:null,t0:performance.now()-(op.inicio||0)*1000};
 const tamanho=()=>{const r=canvas.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2)*m.res;
  const w=Math.max(1,Math.round(r.width*d)),h=Math.max(1,Math.round(r.height*d));
  if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h;canvas._dpr=d;m.quadro()}};
 m.quadro=(agora)=>{const t=calmo.matches?6:((agora||performance.now())-m.t0)/1000;
  if(F.desenha(canvas,m.f,m.a,t,m.rato)===false){reserva();m.parar()}};
 const reserva=()=>{const c=m.a.cores;if(op.capa){canvas.style.background=`center/cover no-repeat url(${op.capa})`;return}canvas.style.background=`radial-gradient(120% 90% at 20% 30%,${c[1]},transparent 60%),radial-gradient(90% 90% at 85% 70%,${c[2]},transparent 55%),${c[0]}`};
 m.ajustar=a=>{Object.assign(m.a,a);m.quadro()};
 m.pausar=b=>{m.pausado=b;if(!b)acorda()};
 m.trocar=(f2,a,capa)=>{m.f=f2;op.capa=capa||op.capa;if(canvas.style.background)reserva();m.a=Object.assign(JSON.parse(JSON.stringify(f2.params)),a||{});m.quadro()};
 const ro=new ResizeObserver(tamanho);ro.observe(canvas);
 const io=new IntersectionObserver(e=>{m.visivel=e[0].isIntersecting;if(m.visivel)acorda()});io.observe(canvas);
 if(op.cursor){const alvo=op.cursor===true?canvas:op.cursor;
  m._mv=e=>{const r=canvas.getBoundingClientRect(),w=r.width,h=r.height,x=e.clientX-r.left,y=r.bottom-e.clientY;
   m.rato=[(x-w/2)/Math.min(w,h)*m.a.escala,(y-h/2)/Math.min(w,h)*m.a.escala];if(calmo.matches)m.quadro()};
  m._sai=()=>{m.rato=null};alvo.addEventListener("pointermove",m._mv);alvo.addEventListener("pointerleave",m._sai);m._alvo=alvo}
 m.parar=()=>{vivos.delete(m);ro.disconnect();io.disconnect();if(m._alvo){m._alvo.removeEventListener("pointermove",m._mv);m._alvo.removeEventListener("pointerleave",m._sai)}};
 vivos.add(m);tamanho();acorda();return m};
calmo.addEventListener("change",()=>{for(const m of vivos)m.quadro();acorda()});
})();
