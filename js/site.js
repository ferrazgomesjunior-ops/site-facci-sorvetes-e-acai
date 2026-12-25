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

/* ---------- Letras do topo e pedido ----------
   Sabores, tamanhos e WhatsApp vêm do HTML: edite em ferramentas/gerar.py. */
const sabores = [...document.querySelectorAll('[name=sabor]')];
if (sabores.length) {
  const caixa = $('#letras'), poster = caixa.querySelector('img');
  const bolas = document.querySelectorAll('.bolas button');
  let massa = null, letra = 0;

  const pintar = (i) => {
    letra = i;
    bolas.forEach((b, k) => b.setAttribute('aria-pressed', k === i));
    $('#prova-nome').textContent = sabores[i].dataset.nome;
    massa?.trocar(sabores[i].dataset);
  };
  bolas.forEach((b, i) => { b.onclick = () => pintar(i); });

  /* Sem WebGL ou sem massa.js, fica a imagem pronta das letras. */
  const relevo = new Image();
  relevo.onload = () => {
    if (typeof criarMassa !== 'function') return;
    const canvas = document.createElement('canvas');
    caixa.append(canvas);
    massa = criarMassa(canvas, relevo);
    if (!massa) { canvas.remove(); return; }
    pintar(letra);
    poster.style.visibility = 'hidden';
    canvas.addEventListener('webglcontextlost', () => { massa = null; poster.style.visibility = ''; });
    setTimeout(() => massa?.mostrar(), 700);
  };
  relevo.src = 'img/relevo.webp';

  /* Cada cuba marcada vira uma linha, com tamanho e quantidade próprios. */
  const enviar = $('#enviar'), zap = enviar.href.split('?')[0], semItens = enviar.href;
  const lista = $('#itens'), total = $('#c-total'), aviso = total.textContent, fixo = $('#fixo');
  const MAX = 50;
  let unidades = 0;

  function resumir() {
    const itens = [...lista.children].map((li) => ({
      nome: li.dataset.nome,
      tam: li.querySelector('input:checked').value,
      n: +li.querySelector('output').value,
    }));
    unidades = itens.reduce((s, x) => s + x.n, 0);
    total.textContent = !unidades ? aviso
      : `${itens.length} ${itens.length > 1 ? 'sabores' : 'sabor'}, ${unidades} ${unidades > 1 ? 'unidades' : 'unidade'}`;
    enviar.href = !unidades ? semItens
      : `${zap}?text=${encodeURIComponent(`Olá! Quero pedir:\n${itens.map((x) => `- ${x.n}x ${x.nome}, ${x.tam}`).join('\n')}\nTem disponível? Qual o valor total?`)}`;
    fixo.textContent = unidades ? `Ver pedido (${unidades})` : 'Montar pedido';
    fixo.hash = unidades ? 'comanda' : 'pedido';
    mostrarFixo();
  }
  function incluir(cuba) {
    const { nome, texto, a, b } = cuba.dataset;
    const li = $('#item').content.firstElementChild.cloneNode(true);
    const q = (s) => li.querySelector(s);
    li.dataset.nome = nome;
    li.dataset.sabor = cuba.value;
    li.style.setProperty('--sabor-a', a);
    li.style.setProperty('--sabor-b', b);
    q('strong').textContent = nome;
    q('small').textContent = texto;
    q('legend').textContent = `Tamanho de ${nome}`;
    q('.qtd').setAttribute('aria-label', `Quantidade de ${nome}`);
    q('.tirar').setAttribute('aria-label', `Tirar ${nome} do pedido`);
    const desenhar = () => {
      const r = q('input:checked');
      q('.des').replaceChildren(r.parentElement.querySelector('template').content.cloneNode(true));
      q('.des').style.setProperty('--h', `${r.dataset.h}rem`);
    };
    li.querySelectorAll('input').forEach((r) => { r.name = `tamanho-${cuba.value}`; });
    li.addEventListener('change', () => { desenhar(); resumir(); });
    const somar = (d) => {
      const n = Math.min(MAX, Math.max(1, +q('output').value + d));
      q('output').value = n;
      q('.menos').setAttribute('aria-disabled', n === 1);
      q('.mais').setAttribute('aria-disabled', n === MAX);
      resumir();
    };
    q('.menos').onclick = () => somar(-1);
    q('.mais').onclick = () => somar(1);
    q('.tirar').onclick = () => {
      const vizinho = li.nextElementSibling || li.previousElementSibling;
      cuba.checked = false;
      li.remove();
      resumir();
      (vizinho?.querySelector('.tirar') || cuba).focus({ preventScroll: true });
    };
    q('.menos').setAttribute('aria-disabled', true);
    desenhar();
    lista.append(li);
  }
  sabores.forEach((cuba, i) => {
    cuba.addEventListener('change', () => {
      if (cuba.checked) { incluir(cuba); pintar(i); }
      else lista.querySelector(`[data-sabor="${cuba.value}"]`).remove();
      resumir();
    });
  });

  /* Botão fixo do celular: some onde já existe botão de pedido.
     Durante a escolha das cubas, leva ao pedido que já tem itens. */
  const visiveis = new Set();
  function mostrarFixo() {
    const v = (s) => visiveis.has($(s));
    fixo.hidden = v('.abertura') || v('.volume') || v('.onde') || v('.rodape') || v('.comanda') || (v('.freezer') && !unidades);
  }
  const olho = new IntersectionObserver((itens) => {
    itens.forEach((e) => visiveis[e.isIntersecting ? 'add' : 'delete'](e.target));
    mostrarFixo();
  });
  /* o pedido só conta quando já subiu até o meio da tela */
  const meio = new IntersectionObserver((itens) => {
    visiveis[itens.at(-1).isIntersecting ? 'add' : 'delete']($('.comanda'));
    mostrarFixo();
  }, { rootMargin: '0px 0px -55%' });
  meio.observe($('.comanda'));
  ['.abertura', '.freezer', '.volume', '.onde', '.rodape'].forEach((s) => olho.observe($(s)));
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
