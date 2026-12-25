/* Edite aqui: contato e sabores do topo.
   a = massa, b = calda, p = pedaços (opcional), fundo = cor da página */
const WHATSAPP = '5567992075203';
const SABORES = [
  { nome: 'Frutas Vermelhas', a: '#f7a3c4', b: '#8d0b2c', fundo: '#fbd0e0' },
  { nome: 'Iogurte Grego com Amarena', a: '#fbf3ea', b: '#5e1033', fundo: '#efd3e2' },
  { nome: 'Leite em Pó com Creme de Avelã', a: '#fbf0d6', b: '#4b2413', fundo: '#f7dfb8' },
  { nome: 'Chocolate Suíço', a: '#9a6242', b: '#33160c', fundo: '#ecd0bd' },
  { nome: 'Maracujá', a: '#fce694', b: '#e89a0c', p: '#33200f', fundo: '#fdeaa0' },
  { nome: 'Coco com Chocolate', a: '#fdfaf3', b: '#3d1c10', p: '#ffffff', fundo: '#c9ecf2' },
  { nome: 'Biscoito com Chocolate', a: '#f4efe8', b: '#4a2a1d', p: '#211715', fundo: '#cfe3f3' },
  { nome: 'Abacaxi', a: '#fdf4cf', b: '#e0a92c', fundo: '#fbeeb0' },
];

const $ = (s) => document.querySelector(s);
const zap = (texto) => `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(texto)}`;
document.querySelectorAll('[data-zap]').forEach((a) => { a.href = zap(a.dataset.zap); });

/* ---------- Cabeçalho ---------- */
const menu = $('#menu'), abrir = $('#abrir');
const alternar = (aberto) => {
  menu.classList.toggle('aberto', aberto);
  abrir.setAttribute('aria-expanded', aberto);
  abrir.querySelector('span').textContent = aberto ? 'Fechar' : 'Menu';
};
abrir.onclick = () => alternar(!menu.classList.contains('aberto'));
menu.addEventListener('click', (e) => { if (e.target.closest('a')) alternar(false); });
document.addEventListener('click', (e) => { if (!e.target.closest('.topo')) alternar(false); });
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && menu.classList.contains('aberto')) { alternar(false); abrir.focus(); }
});
/* Marca no menu a seção que está na tela. */
const naTela = new IntersectionObserver((itens) => itens.forEach((e) => {
  const link = menu.querySelector(`a[href$="#${e.target.id}"]`);
  if (e.isIntersecting) link.setAttribute('aria-current', 'true');
  else link.removeAttribute('aria-current');
}), { rootMargin: '-45% 0px -54%' });
menu.querySelectorAll('a').forEach((a) => {
  const secao = document.getElementById(a.hash.slice(1));
  if (secao) naTela.observe(secao);
});

/* ---------- Pote ---------- */
const FRAG = `
precision highp float;
uniform vec2 r; uniform float t; uniform vec3 a,b,p; uniform float temP;
float h(vec2 v){v=fract(v*vec2(123.34,456.21));v+=dot(v,v+45.32);return fract(v.x*v.y);}
float n(vec2 v){vec2 i=floor(v),f=fract(v);f=f*f*f*(f*(f*6.-15.)+10.);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float f(vec2 v){float s=0.,m=.5;for(int i=0;i<3;i++){s+=m*n(v);v=v*2.03+7.1;m*=.45;}return s;}
vec2 dobra(vec2 v){
  float ang=t*.9+1.7*exp(-dot(v,v)*1.6); float c=cos(ang),s=sin(ang); v=mat2(c,-s,s,c)*v;
  vec2 q=vec2(f(v*1.5+t*.35),f(v*1.5+vec2(5.2,1.3)));
  return v*1.25+2.3*q;}
float calda(vec2 w){float k=f(w*1.55+3.);return smoothstep(.055,.0,abs(k-.47)-.018-.05*n(w*1.3));}
float alt(vec2 v){vec2 w=dobra(v);
  float pregas=.5+.5*sin(w.x*6.5+w.y*4.+3.*n(w*1.4));
  return pregas*.075+f(w*2.2)*.16-calda(w)*.035;}
void main(){
  vec2 v=(gl_FragCoord.xy/r)*2.-1.; float e=.006;
  float z=alt(v); vec2 g=vec2(alt(v+vec2(e,0))-z,alt(v+vec2(0,e))-z)/e;
  vec3 N=normalize(vec3(-g*.62,1.)),L=normalize(vec3(-.55,.65,.75));
  vec2 w=dobra(v); float c=calda(w);
  vec3 massa=mix(a,mix(a,b,.3),smoothstep(.45,.75,f(w*1.1+9.))*.55);
  vec3 cor=mix(massa,b,c);
  if(temP>.5){vec2 k=w*7.;vec2 id=floor(k);float s=h(id);vec2 o=fract(k)-.5-(vec2(h(id+3.),h(id+8.))-.5)*.4;
    float d=length(o*vec2(1.,1.+s))+.1*n(k*3.);cor=mix(cor,p,step(.7,s)*smoothstep(.25,.2,d));}
  float dif=clamp(dot(N,L),0.,1.); cor=mix(cor*mix(vec3(.8),a,.55)*mix(vec3(1.),vec3(1.04,.93,.86),1.-c)*.92,cor*1.08,smoothstep(.25,.85,dif));
  float esp=pow(clamp(dot(N,normalize(L+vec3(0,0,1))),0.,1.),mix(18.,70.,c));
  cor+=esp*mix(.03,.3,c);
  gl_FragColor=vec4(cor,1.);
}`;

function criarPote(canvas) {
  const gl = canvas.getContext('webgl', { preserveDrawingBuffer: true, antialias: false });
  if (!gl) return null;
  const prog = gl.createProgram();
  for (const [tipo, src] of [[gl.VERTEX_SHADER, 'attribute vec2 v;void main(){gl_Position=vec4(v,0,1);}'], [gl.FRAGMENT_SHADER, FRAG]]) {
    const s = gl.createShader(tipo);
    gl.shaderSource(s, src);
    gl.compileShader(s);
    gl.attachShader(prog, s);
  }
  gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return null;
  gl.useProgram(prog);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.bindAttribLocation(prog, 0, 'v');
  gl.vertexAttribPointer(gl.getAttribLocation(prog, 'v'), 2, gl.FLOAT, false, 0, 0);

  const u = (nome) => gl.getUniformLocation(prog, nome);
  const loc = { r: u('r'), t: u('t'), a: u('a'), b: u('b'), p: u('p'), temP: u('temP') };
  const rgb = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255);
  const calmo = matchMedia('(prefers-reduced-motion: reduce)');
  let de, para, giro = 0, quadro;

  function desenhar(k) {
    const lado = Math.min(1100, Math.round(canvas.clientWidth * Math.min(devicePixelRatio, 1.5)));
    if (canvas.width !== lado) canvas.width = canvas.height = lado;
    gl.viewport(0, 0, lado, lado);
    const m = (x, y) => x.map((c, i) => c + (y[i] - c) * k);
    gl.uniform2f(loc.r, lado, lado);
    gl.uniform1f(loc.t, giro);
    gl.uniform3fv(loc.a, m(de.a, para.a));
    gl.uniform3fv(loc.b, m(de.b, para.b));
    gl.uniform3fv(loc.p, para.p);
    gl.uniform1f(loc.temP, para.temP && k > 0.5 ? 1 : 0);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  }

  /* Só desenha quando o sabor muda; parado, não gasta bateria. */
  function trocar(s) {
    const novo = { a: rgb(s.a), b: rgb(s.b), p: rgb(s.p || s.b), temP: !!s.p };
    cancelAnimationFrame(quadro);
    const primeira = !para;
    de = para || novo;
    para = novo;
    if (primeira) desenhar(1);
    if (calmo.matches) return desenhar(1);
    const inicio = performance.now(), giro0 = giro;
    const passo = (agora) => {
      const x = Math.min(1, Math.max(0, (agora - inicio) / 1100)), k = 1 - (1 - x) ** 3;
      giro = giro0 + k * 0.9;
      desenhar(k);
      if (x < 1) quadro = requestAnimationFrame(passo);
    };
    quadro = requestAnimationFrame(passo);
  }
  addEventListener('resize', () => para && desenhar(1));
  canvas.addEventListener('webglcontextlost', () => canvas.remove());
  return { trocar };
}

const lista = $('#sabores');
if (lista) {
  lista.innerHTML = SABORES.map((s, i) =>
    `<label><input type="radio" name="sabor" value="${i}"${i ? '' : ' checked'}><span><i style="--a:${s.a};--b:${s.b}"></i>${s.nome}</span></label>`).join('');
  const canvas = $('#pote');
  const pote = criarPote(canvas);
  if (!pote) canvas.remove();

  const atualizar = (e) => {
    const s = SABORES[$('[name=sabor]:checked').value];
    const tam = $('[name=tamanho]:checked').value;
    if (!e || e.target.name === 'sabor') {
      /* a cor do sabor também pinta a calda que escorre e os potes da seção de tamanhos */
      const cores = document.documentElement.style;
      cores.setProperty('--fundo', s.fundo);
      cores.setProperty('--sabor-a', s.a);
      cores.setProperty('--sabor-b', s.b);
      pote?.trocar(s);
    }
    $('#enviar').href = zap(`Olá! Quero pedir sorvete de ${s.nome}, ${tam}. Tem disponível? Qual o valor?`);
  };
  $('.escolha').addEventListener('change', atualizar);
  atualizar();

  /* Tocar em um sabor ou tamanho mais abaixo leva de volta ao pedido, já marcado. */
  const marcar = (nome, i) => {
    const alvo = document.querySelectorAll(`[name=${nome}]`)[i];
    alvo.checked = true;
    alvo.dispatchEvent(new Event('change', { bubbles: true }));
    alvo.focus({ preventScroll: true });
    $('.escolha').scrollIntoView({ block: 'center' });
  };
  document.querySelectorAll('[data-sabor]').forEach((b) => {
    const s = SABORES[b.dataset.sabor];
    b.style.setProperty('--a', s.a);
    b.style.setProperty('--b', s.b);
    b.onclick = () => marcar('sabor', b.dataset.sabor);
  });
  document.querySelectorAll('[data-tamanho]').forEach((b) => { b.onclick = () => marcar('tamanho', b.dataset.tamanho); });

  /* Botão fixo: só entre o topo e o rodapé, para não cobrir nada. */
  const visiveis = new Set();
  const olho = new IntersectionObserver((itens) => {
    itens.forEach((e) => visiveis[e.isIntersecting ? 'add' : 'delete'](e.target));
    $('#fixo').hidden = visiveis.size > 0;
  });
  olho.observe($('.abertura'));
  olho.observe($('.rodape'));
}

/* ---------- Consentimento (LGPD) ----------
   Hoje só o mapa do Google é não essencial. Scripts novos (Analytics, Pixel)
   devem ganhar uma categoria própria e só carregar depois do aceite. */
const CHAVE = 'facci-consentimento';
const banner = $('#cookies');
const ler = () => { try { return JSON.parse(localStorage.getItem(CHAVE)); } catch { return null; } };

function abrirMapa() {
  const caixa = $('#mapa');
  if (!caixa || caixa.classList.contains('aberto')) return;
  const f = document.createElement('iframe');
  f.title = 'Mapa: Facci Sorvetes, Rua Francisco dos Anjos, 1075';
  f.loading = 'lazy';
  f.src = 'https://www.google.com/maps?q=' + encodeURIComponent('Rua Francisco dos Anjos, 1075, Pioneiros, Campo Grande, MS') + '&output=embed';
  caixa.replaceChildren(f);
  caixa.classList.add('aberto');
}
function salvar(mapa) {
  const antes = ler();
  try { localStorage.setItem(CHAVE, JSON.stringify({ mapa, em: new Date().toISOString() })); } catch { /* sem armazenamento: vale só nesta visita */ }
  banner.hidden = true;
  if (mapa) abrirMapa();
  else if (antes?.mapa) location.reload();
}
function preferencias() {
  $('#c-prefs').hidden = false;
  $('#c-salvar').hidden = false;
  $('#c-abrir').hidden = true;
  $('#c-mapa').checked = !!ler()?.mapa;
  $('#c-mapa').focus();
}
if (banner) {
  $('#c-aceitar').onclick = () => salvar(true);
  $('#c-recusar').onclick = () => salvar(false);
  $('#c-salvar').onclick = () => salvar($('#c-mapa').checked);
  $('#c-abrir').onclick = preferencias;
  $('#rever').onclick = () => { banner.hidden = false; preferencias(); };
  $('#ver-mapa')?.addEventListener('click', () => salvar(true));
  const c = ler();
  if (!c) banner.hidden = false;
  else if (c.mapa) abrirMapa();
}
