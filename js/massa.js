/* A massa de sorvete: um shader que desenha a mescla dentro das letras do topo.
   Parado não gasta bateria: só desenha quando o sabor muda ou alguém mexe. */
const FRAG_MASSA = `
precision highp float;
uniform vec2 r; uniform float t,temP,letras; uniform vec3 a,b,p;
uniform sampler2D relevo; uniform vec4 dedo[12]; uniform float forca[12];
float h(vec2 v){v=fract(v*vec2(123.34,456.21));v+=dot(v,v+45.32);return fract(v.x*v.y);}
float n(vec2 v){vec2 i=floor(v),f=fract(v);f=f*f*f*(f*(f*6.-15.)+10.);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float f(vec2 v){float s=0.,m=.5;for(int i=0;i<3;i++){s+=m*n(v);v=v*2.03+7.1;m*=.45;}return s;}
/* cada passada do dedo arrasta a massa em volta dela */
vec2 mexe(vec2 v){for(int i=0;i<12;i++){vec2 d=v-dedo[i].xy;
  v-=dedo[i].zw*forca[i]*exp(-dot(d,d)*9.);}return v;}
vec2 dobra(vec2 v){vec2 q=vec2(f(v*1.5+t*.35),f(v*1.5+vec2(5.2,1.3)-t*.2));return v*1.2+2.3*q;}
float calda(vec2 w){float k=f(w*1.5+3.);return smoothstep(.06,.0,abs(k-.47)-.012-.045*n(w*1.3));}
float alt(vec2 v){vec2 w=dobra(v);
  float pregas=.5+.5*sin(w.x*6.5+w.y*4.+3.*n(w*1.4));
  return pregas*.075+f(w*2.2)*.16-calda(w)*.035;}
float rel(vec2 u){return texture2D(relevo,u).r;}
void main(){
  vec2 u=gl_FragCoord.xy/r; vec2 v0=(gl_FragCoord.xy*2.-r)/r.y; v0.x+=7.;
  float borda=letras>.5?texture2D(relevo,vec2(u.x,1.-u.y)).g:1.;
  if(borda<.01){gl_FragColor=vec4(0);return;}
  vec2 v=mexe(v0); float e=.008;
  float z=alt(v); vec2 g=vec2(alt(mexe(v0+vec2(e,0)))-z,alt(mexe(v0+vec2(0,e)))-z)/e;
  vec2 q=vec2(0); float z0=1.;
  if(letras>.5){vec2 k=vec2(u.x,1.-u.y),o=6./vec2(2048.,830.); z0=rel(k);
    q=vec2(rel(k+vec2(o.x,0))-rel(k-vec2(o.x,0)),-(rel(k+vec2(0,o.y))-rel(k-vec2(0,o.y))))*7.;}
  vec3 N=normalize(vec3(-g*.6-q,1.)),L=normalize(vec3(-.5,.75,.75));
  vec2 w=dobra(v); float c=calda(w);
  vec3 massa=mix(a,mix(a,b,.3),smoothstep(.45,.75,f(w*1.1+9.))*.5);
  vec3 cor=mix(massa,b,c);
  if(temP>.5){vec2 k=w*5.;vec2 id=floor(k);float s=h(id);vec2 o=fract(k)-.5-(vec2(h(id+3.),h(id+8.))-.5)*.4;
    float d=length(o*vec2(1.,1.+s))+.1*n(k*3.);cor=mix(cor,p,step(.7,s)*smoothstep(.25,.2,d));}
  float dif=clamp(dot(N,L),0.,1.);
  vec3 sombra=cor*mix(vec3(.74,.6,.66),a,.4);
  cor=mix(sombra,cor*1.07,smoothstep(.12,.8,dif));
  cor*=mix(.86,1.,smoothstep(.0,.55,z0));
  vec3 H=normalize(L+vec3(0,0,1)); float br=clamp(dot(N,H),0.,1.);
  cor+=pow(br,mix(22.,80.,c))*mix(.07,.32,c)+pow(br,140.)*.35*step(.5,letras);
  gl_FragColor=vec4(clamp(cor,0.,1.)*borda,borda);
}`;

function criarMassa(canvas, relevo, giro = 0) {
  const gl = canvas.getContext('webgl', { premultipliedAlpha: true, preserveDrawingBuffer: true, antialias: false });
  if (!gl) return null;
  const prog = gl.createProgram();
  for (const [tipo, src] of [[gl.VERTEX_SHADER, 'attribute vec2 v;void main(){gl_Position=vec4(v,0,1);}'], [gl.FRAGMENT_SHADER, FRAG_MASSA]]) {
    const s = gl.createShader(tipo);
    gl.shaderSource(s, src);
    gl.compileShader(s);
    gl.attachShader(prog, s);
  }
  gl.bindAttribLocation(prog, 0, 'v');
  gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return null;
  gl.useProgram(prog);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  if (relevo) {
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, relevo);
    for (const p of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, p, gl.CLAMP_TO_EDGE);
    for (const p of [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER]) gl.texParameteri(gl.TEXTURE_2D, p, gl.LINEAR);
  }

  const u = (nome) => gl.getUniformLocation(prog, nome);
  const loc = Object.fromEntries(['r', 't', 'a', 'b', 'p', 'temP', 'letras', 'dedo', 'forca'].map((k) => [k, u(k)]));
  const rgb = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255);
  const calmo = matchMedia('(prefers-reduced-motion: reduce)');
  const DURA = 2600;                       // tempo para a massa voltar ao lugar, em ms
  const dedos = Array.from({ length: 12 }, () => ({ x: 0, y: 0, dx: 0, dy: 0, em: -1e9 }));
  let de, para, inicio = -1e9, giro0 = giro, giro1 = giro, quadro = 0, vez = 0;

  function desenhar(agora) {
    const larg = Math.min(1800, Math.round(canvas.clientWidth * Math.min(devicePixelRatio, 1.5)));
    const alt = Math.round(larg * canvas.clientHeight / canvas.clientWidth);
    if (canvas.width !== larg || canvas.height !== alt) { canvas.width = larg; canvas.height = alt; }
    gl.viewport(0, 0, larg, alt);
    const x = Math.min(1, Math.max(0, (agora - inicio) / 1100)), k = 1 - (1 - x) ** 3;
    giro = giro0 + (giro1 - giro0) * k;
    const m = (p, q) => p.map((c, i) => c + (q[i] - c) * k);
    gl.uniform2f(loc.r, larg, alt);
    gl.uniform1f(loc.t, giro);
    gl.uniform1f(loc.letras, relevo ? 1 : 0);
    gl.uniform3fv(loc.a, m(de.a, para.a));
    gl.uniform3fv(loc.b, m(de.b, para.b));
    gl.uniform3fv(loc.p, para.p);
    gl.uniform1f(loc.temP, para.temP && k > 0.5 ? 1 : 0);
    gl.uniform4fv(loc.dedo, dedos.flatMap((d) => [d.x, d.y, d.dx, d.dy]));
    let vivo = x < 1;
    gl.uniform1fv(loc.forca, dedos.map((d) => {
      const i = (agora - d.em) / DURA;
      if (i >= 1) return 0;
      vivo = true;
      if (i < 0) return 0;
      return Math.min(1, i * 18) * (1 - i) ** 2;
    }));
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    return vivo;
  }
  const laco = (agora) => { quadro = desenhar(agora) ? requestAnimationFrame(laco) : 0; };
  const acordar = () => { if (!quadro) quadro = requestAnimationFrame(laco); };

  const empurrar = (x, y, dx, dy, em = performance.now()) => {
    dedos[vez = (vez + 1) % 12] = { x, y, dx, dy, em };
    acordar();
  };
  let ultimo = null;
  if (relevo && !calmo.matches) {
    canvas.addEventListener('pointermove', (e) => {
      const c = canvas.getBoundingClientRect();
      const x = ((e.clientX - c.left) * 2 - c.width) / c.height + 7, y = 1 - (e.clientY - c.top) * 2 / c.height;
      if (!ultimo) { ultimo = { x, y }; return; }
      const dx = x - ultimo.x, dy = y - ultimo.y, d = Math.hypot(dx, dy);
      if (d < 0.07) return;
      const max = Math.min(1, 0.28 / d);
      empurrar(x, y, dx * max * 1.5, dy * max * 1.5);
      ultimo = { x, y };
    });
    canvas.addEventListener('pointerleave', () => { ultimo = null; });
  }
  addEventListener('resize', () => para && !quadro && desenhar(performance.now()));
  canvas.addEventListener('webglcontextlost', () => canvas.remove());

  return {
    /* uma mexida sozinha na abertura, para mostrar que a massa se move */
    mostrar() {
      if (calmo.matches) return;
      const meia = canvas.clientWidth / canvas.clientHeight, agora = performance.now();
      for (let i = 0; i < 9; i++) empurrar(7 - meia * 0.85 + i * meia * 0.21, 0.1 + Math.sin(i * 1.3) * 0.3, 0.3, Math.cos(i * 1.3) * 0.22, agora + i * 90);
    },
    trocar(s) {
      const novo = { a: rgb(s.a), b: rgb(s.b), p: rgb(s.p || s.b), temP: !!s.p };
      const primeira = !para;
      de = para || novo;
      para = novo;
      if (primeira || calmo.matches) { desenhar(performance.now()); return; }
      inicio = performance.now();
      giro0 = giro;
      giro1 = giro + 1.1;
      acordar();
    },
  };
}
