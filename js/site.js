const $ = (s) => document.querySelector(s);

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

/* ---------- Pedido e letras do topo ----------
   Sabores, tamanhos e WhatsApp vêm do HTML: edite em ferramentas/gerar.py. */
const sabores = [...document.querySelectorAll('[name=sabor]')];
if (sabores.length) {
  const caixa = $('#letras'), poster = caixa.querySelector('img');
  const bolas = document.querySelectorAll('.bolas button');
  const enviar = $('#enviar'), zap = enviar.href.split('?')[0];
  let massa = null;

  const atualizar = () => {
    const s = sabores.find((r) => r.checked).dataset;
    const i = sabores.findIndex((r) => r.checked);
    const tam = $('[name=tamanho]:checked').value;
    const cores = document.documentElement.style;
    cores.setProperty('--sabor-a', s.a);
    cores.setProperty('--sabor-b', s.b);
    bolas.forEach((b, k) => b.setAttribute('aria-pressed', k === i));
    $('#prova-nome').textContent = s.nome;
    $('#c-nome').textContent = s.nome;
    $('#c-texto').textContent = s.texto;
    enviar.href = `${zap}?text=${encodeURIComponent(`Olá! Quero pedir sorvete de ${s.nome}, ${tam}. Tem disponível? Qual o valor?`)}`;
    if (massa && massa.sabor !== i) { massa.sabor = i; massa.trocar(s); }
  };
  $('#pedido').addEventListener('change', atualizar);
  bolas.forEach((b, i) => { b.onclick = () => { sabores[i].checked = true; atualizar(); }; });
  atualizar();

  /* Sem WebGL ou sem massa.js, fica a imagem pronta das letras. */
  const relevo = new Image();
  relevo.onload = () => {
    if (typeof criarMassa !== 'function') return;
    const canvas = document.createElement('canvas');
    caixa.append(canvas);
    massa = criarMassa(canvas, relevo);
    if (!massa) { canvas.remove(); return; }
    atualizar();
    poster.style.visibility = 'hidden';
    canvas.addEventListener('webglcontextlost', () => { massa = null; poster.style.visibility = ''; });
    setTimeout(() => massa?.mostrar(), 700);
  };
  relevo.src = 'img/relevo.webp';

  /* Botão fixo do celular: some onde já existe botão de pedido. */
  const visiveis = new Set();
  const olho = new IntersectionObserver((itens) => {
    itens.forEach((e) => visiveis[e.isIntersecting ? 'add' : 'delete'](e.target));
    $('#fixo').hidden = visiveis.size > 0;
  });
  ['.abertura', '.pedido', '.volume', '.onde', '.rodape'].forEach((s) => olho.observe($(s)));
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
