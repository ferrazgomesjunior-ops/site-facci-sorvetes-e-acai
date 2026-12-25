import json
# Gera index.html e as páginas legais na raiz do projeto.
from pathlib import Path
P=str(Path(__file__).resolve().parent.parent)+'/'
ANOTA='https://pedido.anota.ai/loja/facci-sorvetes-e-aai'
D='Fabricação própria de sorvetes, picolés e açaí no bairro Pioneiros, em Campo Grande (MS). Massa à base de leite em pó. Peça pelo WhatsApp ou delivery.'
def head(t,d,x=''): return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="#fbd0e0">
<link rel="icon" href="/img/icon.png">
<link rel="apple-touch-icon" href="/img/icon.png">
<link rel="preload" href="/fonts/shrikhand.woff2" as="font" type="font/woff2" crossorigin>
<script src="/js/tema.js"></script>
<link rel="stylesheet" href="/css/site.css">
{x}</head>
<body>
'''
TOPO='''<header class="topo">
  <a class="logo" href="/" aria-label="Facci Sorvetes, início"><img src="/img/logo.webp" width="60" height="60" alt=""><span>Facci Sorvetes</span></a>
  <nav id="menu" aria-label="Principal">
    <a href="/#sabores-da-casa">Sabores</a>
    <a href="/#tamanhos">Tamanhos</a>
    <a href="/#picoles">Picolés</a>
    <a href="/#como-pedir">Como pedir</a>
    <a href="/#caixas">Festas e revenda</a>
    <a href="/#onde">Onde fica</a>
  </nav>
  <button type="button" class="tema" id="tema" aria-label="Mudar para tema escuro">
    <svg class="lua" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path d="M20.5 14.6A8.8 8.8 0 0 1 9.4 3.5a8.8 8.8 0 1 0 11.1 11.1z"/></svg>
    <svg class="sol" viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><circle cx="12" cy="12" r="4.6"/><path d="M12 1.8v3M12 19.2v3M1.8 12h3M19.2 12h3M4.8 4.8l2.1 2.1M17.1 17.1l2.1 2.1M4.8 19.2l2.1-2.1M17.1 6.9l2.1-2.1"/></svg>
    <span>Escuro</span>
  </button>
  <a class="botao cta" href="/#pedido">Fazer pedido</a>
  <button type="button" class="abrir" id="abrir" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg><span>Menu</span></button>
</header>
'''
FOOT='''<footer class="rodape">
  <p class="lema"><img src="/img/logo.webp" width="96" height="96" loading="lazy" alt="Facci Sorvetes">Sabor que fascina</p>
  <dl>
    <div><dt>Razão social:</dt><dd><mark>[preencher]</mark></dd></div>
    <div><dt>CNPJ:</dt><dd><mark>[00.000.000/0000-00]</mark></dd></div>
    <div><dt>Endereço:</dt><dd>Rua Francisco dos Anjos, 1075, Pioneiros, Campo Grande, MS, CEP 79070-190</dd></div>
    <div><dt>E-mail:</dt><dd><mark>[preencher]</mark></dd></div>
    <div><dt>WhatsApp:</dt><dd>(67) 99207-5203</dd></div>
  </dl>
  <ul>
    <li><a href="/privacidade">Política de Privacidade</a></li>
    <li><a href="/termos">Termos de Serviço</a></li>
    <li><a href="/reembolso">Política de Reembolso</a></li>
    <li><button type="button" id="rever">Preferências de cookies</button></li>
  </ul>
  <p class="alergia">Os sorvetes de massa contêm leite. Alguns sabores podem conter glúten, soja, amendoim, castanhas ou ovos. Tem alergia ou intolerância? Confirme os ingredientes no WhatsApp antes de pedir.</p>
</footer>

<section class="cookies" id="cookies" aria-label="Consentimento de cookies" hidden>
  <p>O mapa do Google usa cookies e só carrega se você aceitar. O resto do site funciona sem ele. <a href="/privacidade">Saiba mais</a></p>
  <div id="c-prefs" hidden>
    <label><input type="checkbox" checked disabled> Essencial: guarda esta escolha e o tema claro ou escuro</label>
    <label><input type="checkbox" id="c-mapa"> Mapa do Google</label>
  </div>
  <div class="acoes">
    <button type="button" class="botao" id="c-aceitar">Aceitar</button>
    <button type="button" class="botao" id="c-recusar">Recusar</button>
    <button type="button" class="botao vazado" id="c-abrir">Preferências</button>
    <button type="button" class="botao vazado" id="c-salvar" hidden>Salvar escolha</button>
  </div>
</section>
<script src="/js/site.js" defer></script>
</body>
</html>
'''
ld=json.dumps({"@context":"https://schema.org","@type":"IceCreamShop","name":"Facci Sorvetes","description":D,"telephone":"+55 67 99207-5203","address":{"@type":"PostalAddress","streetAddress":"Rua Francisco dos Anjos, 1075","addressLocality":"Campo Grande","addressRegion":"MS","postalCode":"79070-190","addressCountry":"BR"},"hasMenu":ANOTA,"sameAs":["https://www.instagram.com/faccisorvetes/","https://www.facebook.com/faccisorvetes/"]},ensure_ascii=False)
tam=[('1 L','pote de 1 litro'),('1,5 L premium','pote premium de 1,5 litro'),('2 L','pote de 2 litros'),('Caixa 5 L','caixa de 5 litros'),('Caixa 10 L','caixa de 10 litros')]
tams='\n'.join(f'            <label><input type="radio" name="tamanho" value="{v}"{" checked" if i==0 else ""}><span>{n}</span></label>' for i,(n,v) in enumerate(tam))
idx=head('Facci Sorvetes | Sorvete de fabricação própria em Campo Grande, MS',D,f'''<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="Facci Sorvetes: sabor que fascina">
<meta property="og:description" content="{D}">
<script type="application/ld+json">{ld}</script>
''')+f'''<a class="pular" href="#conteudo">Pular para o conteúdo</a>
{TOPO}
<main id="conteudo">
  <section class="abertura">
    <div class="pedido">
      <h1>Sorvete à base de leite, feito no Pioneiros</h1>
      <p>Fabricação própria em Campo Grande, com leite em pó na massa em vez de gordura vegetal. Escolha o sabor e peça.</p>
      <div class="pote" aria-hidden="true"><canvas id="pote"></canvas></div>
      <div class="escolha" id="pedido">
        <fieldset>
          <legend>Sabor</legend>
          <div class="opcoes" id="sabores"></div>
        </fieldset>
        <fieldset>
          <legend>Tamanho</legend>
          <div class="opcoes tamanhos">
{tams}
          </div>
        </fieldset>
        <div class="enviar">
          <a class="botao" id="enviar" href="https://wa.me/5567992075203" target="_blank" rel="noopener">Pedir no WhatsApp</a>
          <a class="botao vazado" href="{ANOTA}" target="_blank" rel="noopener">Ver cardápio de delivery</a>
        </div>
        <p class="nota">Preço e disponibilidade são confirmados na conversa. Caixas são feitas sob encomenda.</p>
      </div>
    </div>
  </section>

  <section class="secao fatos" aria-label="Por que Facci">
    <svg class="calda" viewBox="0 0 3124 230" width="3124" height="230" aria-hidden="true"><path d="M0 0V52a33.0 19.8 0 0 1 66 0V113.0a17.0 17.0 0 0 0 34 0V52a26.0 15.6 0 0 1 52 0V73.0a11.0 11.0 0 0 0 22 0V52a37.0 22.2 0 0 1 74 0V167.0a23.0 23.0 0 0 0 46 0V52a30.0 18.0 0 0 1 60 0V91.0a13.0 13.0 0 0 0 26 0V52a35.0 21.0 0 0 1 70 0V137.0a19.0 19.0 0 0 0 38 0V52a25.0 15.0 0 0 1 50 0V66.0a10.0 10.0 0 0 0 20 0V52a40.0 24.0 0 0 1 80 0V198.0a27.0 27.0 0 0 0 54 0V52a29.0 17.4 0 0 1 58 0V101.0a15.0 15.0 0 0 0 30 0V52a27.0 16.2 0 0 1 54 0V76.0a12.0 12.0 0 0 0 24 0V52a36.0 21.6 0 0 1 72 0V150.0a22.0 22.0 0 0 0 44 0V52a31.0 18.6 0 0 1 62 0V94.0a14.0 14.0 0 0 0 28 0V52a33.0 19.8 0 0 1 66 0V126.0a18.0 18.0 0 0 0 36 0V52a26.0 15.6 0 0 1 52 0V69.0a11.0 11.0 0 0 0 22 0V52a35.0 21.0 0 0 1 70 0V176.0a24.0 24.0 0 0 0 48 0V52a30.0 18.0 0 0 1 60 0V97.0a15.0 15.0 0 0 0 30 0V52a37.0 22.2 0 0 1 74 0V140.0a20.0 20.0 0 0 0 40 0V52a33.0 19.8 0 0 1 66 0V113.0a17.0 17.0 0 0 0 34 0V52a26.0 15.6 0 0 1 52 0V73.0a11.0 11.0 0 0 0 22 0V52a37.0 22.2 0 0 1 74 0V167.0a23.0 23.0 0 0 0 46 0V52a30.0 18.0 0 0 1 60 0V91.0a13.0 13.0 0 0 0 26 0V52a35.0 21.0 0 0 1 70 0V137.0a19.0 19.0 0 0 0 38 0V52a25.0 15.0 0 0 1 50 0V66.0a10.0 10.0 0 0 0 20 0V52a40.0 24.0 0 0 1 80 0V198.0a27.0 27.0 0 0 0 54 0V52a29.0 17.4 0 0 1 58 0V101.0a15.0 15.0 0 0 0 30 0V52a27.0 16.2 0 0 1 54 0V76.0a12.0 12.0 0 0 0 24 0V52a36.0 21.6 0 0 1 72 0V150.0a22.0 22.0 0 0 0 44 0V52a31.0 18.6 0 0 1 62 0V94.0a14.0 14.0 0 0 0 28 0V52a33.0 19.8 0 0 1 66 0V126.0a18.0 18.0 0 0 0 36 0V52a26.0 15.6 0 0 1 52 0V69.0a11.0 11.0 0 0 0 22 0V52a35.0 21.0 0 0 1 70 0V176.0a24.0 24.0 0 0 0 48 0V52a30.0 18.0 0 0 1 60 0V97.0a15.0 15.0 0 0 0 30 0V52a37.0 22.2 0 0 1 74 0V140.0a20.0 20.0 0 0 0 40 0V52V0Z"/></svg>
    <ul>
      <li><h2>Fabricação própria</h2><p>Massa, caldas e recheios preparados aqui, no Pioneiros.</p></li>
      <li><h2>Base de leite</h2><p>Usamos leite em pó na massa, em vez de gordura vegetal.</p></li>
      <li><h2>Retire ou receba</h2><p>Busque na loja ou peça a entrega pelo WhatsApp.</p></li>
    </ul>
  </section>

  <section class="base">
    <img src="/img/massa.webp" width="698" height="784" loading="lazy" alt="Massa de sorvete cor-de-rosa sendo batida na produção">
    <div>
      <h2>A diferença começa na massa</h2>
      <p>A base do nosso sorvete é leite em pó. Batemos cada massa aqui mesmo, com atenção à qualidade dos recheios, das caldas e de cada componente.</p>
      <p>A calda entra mesclada: aparece na lateral e no fundo do pote, não só por cima.</p>
    </div>
  </section>

  <section class="secao vitrine" id="sabores-da-casa">
    <div class="centro">
      <h2>Escolha pelo olhar</h2>
      <p>Fotos dos nossos sorvetes, do jeito que saem da produção.</p>
    </div>
    <ul class="fotos">
      <li><img src="/img/iogurte-amarena.webp" width="699" height="632" loading="lazy" alt="Sorvete branco com calda escura de amarena e uma cereja inteira"><h3>Iogurte grego com amarena</h3></li>
      <li><img src="/img/frutas-vermelhas.webp" width="698" height="686" loading="lazy" alt="Pote transparente de sorvete rosa com calda de frutas vermelhas na lateral e no fundo"><h3>Frutas vermelhas</h3></li>
      <li><img src="/img/creme-chocolate.webp" width="656" height="818" loading="lazy" alt="Pote de sorvete claro com chocolate mesclado por cima e na lateral"><h3>Creme com chocolate</h3></li>
      <li><img src="/img/abacaxi-frances.webp" width="694" height="454" loading="lazy" alt="Close de sorvete claro mesclado com calda cor de vinho"><h3>Abacaxi francês</h3></li>
    </ul>
    <div class="centro cabeca-menu">
      <h2>Sabores da casa</h2>
      <p>Toque em um sabor para montar o seu pedido.</p>
    </div>
    <ul class="menu">
      <li><button type="button" data-sabor="0"><i aria-hidden="true"></i><span><strong>Frutas Vermelhas</strong><span>Massa rosa mesclada com calda de frutas vermelhas.</span></span></button></li>
      <li><button type="button" data-sabor="1"><i aria-hidden="true"></i><span><strong>Iogurte Grego com Amarena</strong><span>Massa de iogurte grego com calda de amarena.</span></span></button></li>
      <li><button type="button" data-sabor="2"><i aria-hidden="true"></i><span><strong>Leite em Pó com Creme de Avelã</strong><span>Massa de leite em pó com creme de avelã e cacau.</span></span></button></li>
      <li><button type="button" data-sabor="3"><i aria-hidden="true"></i><span><strong>Chocolate Suíço</strong><span>Para quem prefere chocolate do começo ao fim.</span></span></button></li>
      <li><button type="button" data-sabor="4"><i aria-hidden="true"></i><span><strong>Maracujá</strong><span>Azedinho e refrescante.</span></span></button></li>
      <li><button type="button" data-sabor="5"><i aria-hidden="true"></i><span><strong>Coco com Chocolate</strong><span>A dupla clássica dos bombons.</span></span></button></li>
      <li><button type="button" data-sabor="6"><i aria-hidden="true"></i><span><strong>Biscoito com Chocolate</strong><span>Massa clara com biscoito de chocolate.</span></span></button></li>
      <li><button type="button" data-sabor="7"><i aria-hidden="true"></i><span><strong>Abacaxi</strong><span>Com pedacinhos da fruta.</span></span></button></li>
    </ul>
    <p class="centro fim">Tem mais sabores, açaí e copos montados no <a href="{ANOTA}" target="_blank" rel="noopener">cardápio de delivery</a>.</p>
  </section>

  <section class="secao tamanhos-casa" id="tamanhos">
    <div class="centro">
      <h2>Do pote à caixa de 10 litros</h2>
      <p>Toque no tamanho que combina com a ocasião.</p>
    </div>
    <ul class="escala">
      <li><button type="button" data-tamanho="0"><span class="des" style="--h:92px"><svg viewBox="0 0 100 104" aria-hidden="true"><path class="m" d="M10 16h80l-9 78q-1 8-9 8H28q-8 0-9-8z"/><path class="c" d="M12 34q14-10 26 2t24 2 26-6l-2 14q-12 8-24-2t-25 2-23-2zM16 68q16-8 28 2t38-4l-2 14q-20 8-34-1t-28 1z"/><path class="v" d="M10 16h80l-9 78q-1 8-9 8H28q-8 0-9-8z"/><path class="b" d="M17 24l8 66"/><ellipse class="m" cx="50" cy="14" rx="42" ry="11"/><path class="c" d="M28 14q10-8 22-3t20 2q-6 9-18 6t-24-5z"/><ellipse class="v" cx="50" cy="14" rx="42" ry="11"/></svg></span><strong>1 L</strong><span>Pote</span><span>Para a sobremesa do dia.</span></button></li>
      <li><button type="button" data-tamanho="1"><span class="des" style="--h:105px"><svg viewBox="0 0 100 104" aria-hidden="true"><path class="m" d="M10 16h80l-9 78q-1 8-9 8H28q-8 0-9-8z"/><path class="c" d="M12 34q14-10 26 2t24 2 26-6l-2 14q-12 8-24-2t-25 2-23-2zM16 68q16-8 28 2t38-4l-2 14q-20 8-34-1t-28 1z"/><path class="v" d="M10 16h80l-9 78q-1 8-9 8H28q-8 0-9-8z"/><path class="b" d="M17 24l8 66"/><ellipse class="m" cx="50" cy="14" rx="42" ry="11"/><path class="c" d="M28 14q10-8 22-3t20 2q-6 9-18 6t-24-5z"/><ellipse class="v" cx="50" cy="14" rx="42" ry="11"/></svg></span><strong>1,5 L</strong><span>Pote premium</span><span>Da linha premium da casa.</span></button></li>
      <li><button type="button" data-tamanho="2"><span class="des" style="--h:116px"><svg viewBox="0 0 100 104" aria-hidden="true"><path class="m" d="M10 16h80l-9 78q-1 8-9 8H28q-8 0-9-8z"/><path class="c" d="M12 34q14-10 26 2t24 2 26-6l-2 14q-12 8-24-2t-25 2-23-2zM16 68q16-8 28 2t38-4l-2 14q-20 8-34-1t-28 1z"/><path class="v" d="M10 16h80l-9 78q-1 8-9 8H28q-8 0-9-8z"/><path class="b" d="M17 24l8 66"/><ellipse class="m" cx="50" cy="14" rx="42" ry="11"/><path class="c" d="M28 14q10-8 22-3t20 2q-6 9-18 6t-24-5z"/><ellipse class="v" cx="50" cy="14" rx="42" ry="11"/></svg></span><strong>2 L</strong><span>Pote</span><span>Para dividir com a família.</span></button></li>
      <li><button type="button" data-tamanho="3"><span class="des" style="--h:157px"><svg viewBox="0 0 100 104" aria-hidden="true"><path class="m" d="M8 22q10-14 26-8t30-4 28 12z"/><path class="c" d="M24 18q14-8 26-1t26-1l-4 7H28z"/><path class="x" d="M6 22h88v74q0 6-6 6H12q-6 0-6-6z"/><path class="a" d="M6 22h88v9H6z"/><circle class="m" cx="39" cy="57" r="11"/><circle class="c" cx="61" cy="57" r="11"/><circle class="m" cx="50" cy="46" r="11"/><path class="a" d="M22 74h56v13H22z"/></svg></span><strong>5 L</strong><span>Caixa</span><span>Sob encomenda.</span></button></li>
      <li><button type="button" data-tamanho="4"><span class="des" style="--h:198px"><svg viewBox="0 0 100 104" aria-hidden="true"><path class="m" d="M8 22q10-14 26-8t30-4 28 12z"/><path class="c" d="M24 18q14-8 26-1t26-1l-4 7H28z"/><path class="x" d="M6 22h88v74q0 6-6 6H12q-6 0-6-6z"/><path class="a" d="M6 22h88v9H6z"/><circle class="m" cx="39" cy="57" r="11"/><circle class="c" cx="61" cy="57" r="11"/><circle class="m" cx="50" cy="46" r="11"/><path class="a" d="M22 74h56v13H22z"/></svg></span><strong>10 L</strong><span>Caixa</span><span>Sob encomenda, para festa ou revenda.</span></button></li>
    </ul>
  </section>

  <section class="secao picoles" id="picoles">
    <div class="dupla">
      <img src="/img/picole-azul.webp" width="694" height="762" loading="lazy" alt="Picolés azuis do sabor Pinta Língua empilhados">
      <img src="/img/picoles.webp" width="694" height="752" loading="lazy" alt="Picolés embalados de limão, milho verde, uva, coco e morango">
    </div>
    <div class="texto">
      <h2>Picolé para todo gosto, até para pintar a língua</h2>
      <h3>De fruta</h3>
      <p>Morango, uva, limão, coco, milho verde e groselha.</p>
      <h3>Cremosos e divertidos</h3>
      <p>Chocolate branco, leite condensado e Pinta Língua.</p>
      <p>Os sabores variam conforme a produção.</p>
      <a class="botao" data-zap="Olá! Quais sabores de picolé vocês têm hoje?" href="https://wa.me/5567992075203" target="_blank" rel="noopener">Perguntar sabores de hoje</a>
    </div>
  </section>

  <section class="secao passos" id="como-pedir">
    <h2 class="centro">Como pedir</h2>
    <ol>
      <li><h3>Escolha</h3><p>Selecione o sabor e o tamanho no topo do site.</p></li>
      <li><h3>Envie</h3><p>O WhatsApp abre com o pedido escrito. É só mandar.</p></li>
      <li><h3>Combine</h3><p>Confirmamos o valor, a disponibilidade e a retirada ou entrega.</p></li>
    </ol>
    <p class="centro"><a class="botao" href="#pedido">Montar meu pedido</a></p>
  </section>

  <section class="secao volume" id="caixas">
    <div class="centro">
      <h2>Para a festa e para o seu balcão</h2>
      <p>Caixas de 5 e 10 litros, direto de quem fabrica.</p>
    </div>
    <div class="par">
      <article>
        <img src="/img/caixa-frutas.webp" width="694" height="768" loading="lazy" alt="Caixa aberta de sorvete rosa com calda vermelha">
        <div>
          <h3>Festas e encomendas</h3>
          <p>Diga a data, o número de convidados e os sabores preferidos. Ajudamos a calcular a quantidade.</p>
          <a class="botao" data-zap="Olá! Quero encomendar sorvete para uma festa. Data: ... Número de convidados: ..." href="https://wa.me/5567992075203" target="_blank" rel="noopener">Encomendar para festa</a>
        </div>
      </article>
      <article>
        <img src="/img/caixas.webp" width="680" height="776" loading="lazy" alt="Quatro caixas de 10 litros abertas, com sorvetes de cores diferentes">
        <div>
          <h3>Seja um revendedor</h3>
          <p>Compre direto da fábrica e venda no seu comércio. Combinamos as condições de revenda pelo WhatsApp.</p>
          <a class="botao" data-zap="Olá! Quero saber como revender os sorvetes da Facci." href="https://wa.me/5567992075203" target="_blank" rel="noopener">Falar sobre revenda</a>
        </div>
      </article>
    </div>
  </section>

  <section class="secao duvidas">
    <h2 class="centro">Dúvidas comuns</h2>
    <div>
      <details><summary>Vocês entregam?</summary><p>Sim. Peça pelo WhatsApp ou pelo cardápio de delivery. A taxa e o prazo dependem do seu endereço e são informados antes de você confirmar.</p></details>
      <details><summary>Preciso encomendar as caixas de 5 e 10 litros?</summary><p>Sim, as caixas são feitas sob encomenda. Chame no WhatsApp com a data em mente para combinarmos o prazo.</p></details>
      <details><summary>Tem sorvete sem leite?</summary><p>Os sorvetes de massa levam leite. Se você tem alergia ou intolerância, fale com a gente antes de pedir para confirmar os ingredientes.</p></details>
      <details><summary>Onde vejo os preços?</summary><p>No cardápio de delivery ou na conversa pelo WhatsApp, onde confirmamos o valor do sabor e do tamanho que você escolheu.</p></details>
    </div>
  </section>

  <section class="secao onde" id="onde">
    <div>
      <h2>Venha buscar o seu</h2>
      <address>Rua Francisco dos Anjos, 1075<br>Pioneiros, Campo Grande, MS<br>CEP 79070-190</address>
      <dl>
        <div><dt>Horário</dt><dd><mark>[preencher]</mark></dd></div>
        <div><dt>WhatsApp</dt><dd><a href="tel:+5567992075203">(67) 99207-5203</a></dd></div>
        <div><dt>Redes</dt><dd><a href="https://www.instagram.com/faccisorvetes/" target="_blank" rel="noopener">Instagram</a> e <a href="https://www.facebook.com/faccisorvetes/" target="_blank" rel="noopener">Facebook</a></dd></div>
      </dl>
      <a class="botao" href="https://www.google.com/maps/dir/?api=1&amp;destination=Rua%20Francisco%20dos%20Anjos%2C%201075%2C%20Pioneiros%2C%20Campo%20Grande%2C%20MS" target="_blank" rel="noopener">Traçar rota</a>
    </div>
    <div class="mapa" id="mapa">
      <p>O mapa é do Google e usa cookies.</p>
      <button type="button" class="botao vazado" id="ver-mapa">Aceitar e ver o mapa</button>
    </div>
  </section>
</main>
<a class="botao fixo" id="fixo" data-zap="Olá! Quero fazer um pedido." href="https://wa.me/5567992075203" target="_blank" rel="noopener" hidden>Pedir no WhatsApp</a>
'''+FOOT
open(P+'index.html','w').write(idx)
def legal(slug,t,d,body):
    open(P+slug+'.html','w').write(head(t+' | Facci Sorvetes',d)+TOPO+f'''<main class="legal">
<a class="marca" href="/"><img src="/img/logo.webp" width="60" height="60" alt="">Voltar para o site</a>
<h1>{t}</h1>
<p>Atualizado em 25 de dezembro de 2026.</p>
{body}
</main>
'''+FOOT)
legal('privacidade','Política de Privacidade','Como a Facci Sorvetes trata dados pessoais, conforme a LGPD.','''
<p>Esta política explica como a Facci Sorvetes (<mark>[razão social]</mark>, CNPJ <mark>[preencher]</mark>) trata dados pessoais, conforme a Lei nº 13.709/2018 (LGPD).</p>
<h2>Dados que tratamos e para quê</h2>
<ul>
<li><strong>Neste site:</strong> não há cadastro nem formulário com dados pessoais. O sabor e o tamanho escolhidos só entram no texto da mensagem que você decide enviar.</li>
<li><strong>No WhatsApp:</strong> nome, telefone, endereço de entrega e conteúdo da conversa, para atender, produzir e entregar o pedido.</li>
<li><strong>No delivery (Anota AI):</strong> os dados pedidos naquela plataforma, para processar o pedido.</li>
<li><strong>Dados técnicos:</strong> o serviço de hospedagem pode registrar endereço IP, data e hora do acesso, por segurança.</li>
</ul>
<p>Usamos esses dados para executar o pedido que você faz, cumprir obrigações legais e proteger o site. Mensagens de divulgação só com o seu consentimento.</p>
<h2>Cookies e armazenamento</h2>
<p>Guardamos no seu aparelho apenas a sua escolha sobre cookies e o tema claro ou escuro que você preferir. O mapa do Google é opcional: só carrega depois do aceite e, então, o Google pode receber seu IP e usar cookies próprios. Não usamos Google Analytics nem pixels de anúncio. Você pode mudar a escolha em “Preferências de cookies”, no rodapé.</p>
<h2>Com quem compartilhamos</h2>
<p>Com os serviços necessários ao atendimento: WhatsApp (Meta), Anota AI, hospedagem do site, entregadores e meios de pagamento, além de autoridades quando a lei exigir. Alguns podem tratar dados fora do Brasil. Não vendemos dados pessoais.</p>
<h2>Por quanto tempo guardamos</h2>
<p>Conversas e dados de pedidos: <mark>[definir prazo, ex.: 12 meses]</mark>. Documentos fiscais: pelo prazo exigido em lei. Depois disso, os dados são apagados.</p>
<h2>Seus direitos</h2>
<p>Você pode pedir confirmação do tratamento, acesso, correção, portabilidade, exclusão, informação sobre compartilhamento e retirar o consentimento. Também pode reclamar à Autoridade Nacional de Proteção de Dados (ANPD).</p>
<h2>Encarregado de dados (DPO)</h2>
<p>Nome: <mark>[preencher]</mark>. E-mail: <mark>[preencher]</mark>. WhatsApp: (67) 99207-5203.</p>''')
legal('termos','Termos de Serviço','Condições de uso do site e de pedidos da Facci Sorvetes.','''
<h2>Sobre o site</h2>
<p>Este site apresenta os produtos da Facci Sorvetes e encaminha você ao WhatsApp ou ao cardápio na Anota AI. A compra não é concluída aqui.</p>
<h2>Pedidos e preços</h2>
<p>Preço, sabor disponível, taxa e prazo de entrega são informados antes da confirmação. O pedido vale depois que as duas partes confirmam. Caixas de 5 e 10 litros dependem de encomenda e de data combinada.</p>
<h2>Fotos e sabores</h2>
<p>As fotos e a ilustração do topo mostram a aparência aproximada. O produto é artesanal e pode variar em cor e mescla.</p>
<h2>Alergias</h2>
<p>Informe alergias e intolerâncias antes de confirmar o pedido e peça a lista de ingredientes do sabor.</p>
<h2>Serviços de terceiros</h2>
<p>WhatsApp, Anota AI, Google, Instagram e Facebook têm termos próprios.</p>
<h2>Marca e conteúdo</h2>
<p>A marca, os textos e as fotos da Facci Sorvetes não podem ser usados comercialmente sem autorização.</p>
<h2>Trocas e legislação</h2>
<p>Veja a <a href="/reembolso">Política de Reembolso</a>. Valem as leis brasileiras, inclusive o Código de Defesa do Consumidor.</p>''')
legal('reembolso','Política de Reembolso','Cancelamento, arrependimento e reembolso de pedidos da Facci Sorvetes.','''
<h2>Direito de arrependimento</h2>
<p>Em compras feitas fora da loja, como por WhatsApp ou delivery, você pode desistir em até 7 dias a partir do pedido ou do recebimento, com devolução do valor pago, inclusive a entrega (art. 49 do Código de Defesa do Consumidor).</p>
<p>Sorvete é perecível. Avise o quanto antes e mantenha o produto congelado e fechado até combinarmos a devolução.</p>
<h2>Produto errado, derretido ou com problema</h2>
<p>Fale conosco assim que receber e, se puder, envie uma foto. Você pode escolher a troca, o abatimento ou a devolução do valor, conforme o Código de Defesa do Consumidor.</p>
<h2>Encomendas</h2>
<p>Para cancelar uma encomenda de caixa, avise assim que possível. As condições combinadas não limitam os direitos previstos em lei.</p>
<h2>Como pedir</h2>
<p>Envie nome e dados do pedido pelo WhatsApp (67) 99207-5203. O reembolso é feito pelo mesmo meio de pagamento, em até <mark>[definir prazo]</mark>.</p>''')
