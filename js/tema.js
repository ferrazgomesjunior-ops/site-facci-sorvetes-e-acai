/* Carrega antes do CSS para a página já abrir no tema certo.
   Sem escolha salva, segue o tema do aparelho. */
(() => {
  const raiz = document.documentElement;
  const sistema = matchMedia('(prefers-color-scheme: dark)');
  const salvo = () => { try { return localStorage.getItem('facci-tema'); } catch { return null; } };
  const aplicar = (tema) => {
    raiz.dataset.tema = tema;
    document.querySelector('meta[name=theme-color]')?.setAttribute('content', tema === 'escuro' ? '#210816' : '#fffdfc');
    const botao = document.getElementById('tema');
    if (!botao) return;
    const outro = tema === 'escuro' ? 'claro' : 'escuro';
    botao.setAttribute('aria-label', `Mudar para tema ${outro}`);
    botao.querySelector('span').textContent = outro === 'claro' ? 'Claro' : 'Escuro';
  };
  const atual = () => salvo() || (sistema.matches ? 'escuro' : 'claro');
  aplicar(atual());
  sistema.addEventListener('change', () => aplicar(atual()));
  document.addEventListener('DOMContentLoaded', () => {
    aplicar(atual());
    document.getElementById('tema').addEventListener('click', () => {
      const novo = raiz.dataset.tema === 'escuro' ? 'claro' : 'escuro';
      try { localStorage.setItem('facci-tema', novo); } catch { /* vale só nesta visita */ }
      aplicar(novo);
    });
  });
})();
