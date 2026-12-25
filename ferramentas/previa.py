import re,os,shutil
# Gera em previa/ a versão com faixa de aprovação e páginas legais em uma só tela.
from pathlib import Path
P=str(Path(__file__).resolve().parent.parent)+'/'
O=P+'previa/'
shutil.rmtree(O,ignore_errors=True)
for d in('img','fonts','css','js'):shutil.copytree(P+d,O+d)
def rep(t,a,b,n=1):
    assert t.count(a)>=1,a
    return t.replace(a,b)
h=open(P+'index.html').read()
h=re.sub(r'<link rel="preload"[^>]*>\n','',h)
h=re.sub(r'(src|href)="/(img|css|js)/',r'\1="\2/',h).replace('href="/#','href="#').replace('class="logo" href="/"','class="logo" href="#conteudo"')
h=rep(h,'</title>','</title>\n<meta name="claude:search" content="Prévia do site de uma sorveteria de fabricação própria em Campo Grande, MS. A pessoa escolhe sabor e tamanho, vê as letras de sorvete mudarem de sabor e abre o pedido no WhatsApp. Traz picolés, caixas para festa, revenda, endereço e textos legais.">\n<meta name="robots" content="noindex">')
h=rep(h,'<a class="pular"','<p class="aviso">Prévia para aprovação. Dados em amarelo ainda serão preenchidos.</p>\n<a class="pular"')
views=''
for s in('privacidade','termos','reembolso'):
    b=re.search(r'<main class="legal">(.*?)</main>',open(P+s+'.html').read(),re.S)[1]
    b=re.sub(r'(src)="/img/',r'\1="img/',b).replace('<a class="marca" href="/">','<a class="marca" href="#conteudo">').replace('<h1>','<h1 tabindex="-1">')
    views+=f'<main class="legal vista" id="{s}" hidden>{b}</main>\n'
h=rep(h,'</main>\n','</main>\n'+views)
h=re.sub(r'href="/(privacidade|termos|reembolso)"',r'href="#\1"',h)
h=rep(h,'<script src="js/site.js" defer></script>','<script src="js/site.js" defer></script>\n<script src="js/previa.js" defer></script>')
open(O+'index.html','w').write(h)
j=open(O+'js/site.js').read()
i=j.index("  const f = document.createElement('iframe');");k=j.index("  caixa.replaceChildren(f);")
j=j[:i]+"  const f = document.createElement('p');\n  f.textContent = 'Nesta prévia o mapa não carrega. No site final ele aparece aqui.';\n"+j[k:]
j=rep(j,"  caixa.classList.add('aberto');","  caixa.dataset.aberto = '1';")
open(O+'js/site.js','w').write(j)
open(O+'js/previa.js','w').write('''/* Só na prévia: páginas legais viram telas trocadas pelo endereço (#termos etc.) */
const LEGAIS = ['privacidade', 'termos', 'reembolso'];
function rota(e) {
  const alvo = location.hash.slice(1), legal = LEGAIS.includes(alvo);
  document.getElementById('conteudo').hidden = legal;
  LEGAIS.forEach((id) => { document.getElementById(id).hidden = id !== alvo; });
  if (legal) { scrollTo({ top: 0, behavior: 'instant' }); if (e) document.querySelector(`#${alvo} h1`).focus(); }
  else if (e && alvo) document.getElementById(alvo)?.scrollIntoView();
}
addEventListener('hashchange', rota);
rota();
''')
open(O+'css/site.css','a').write('''
/* Só na prévia */
[hidden]{display:none!important}
.aviso{max-width:none;padding:.5rem 1rem;background:#ffe27a;color:#3a2a00;text-align:center;font-weight:600;font-size:.9375rem}
''')
