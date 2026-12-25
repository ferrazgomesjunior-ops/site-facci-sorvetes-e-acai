import json
from urllib.parse import quote
# Gera index.html e as páginas legais na raiz do projeto.
from pathlib import Path
P=str(Path(__file__).resolve().parent.parent)+'/'

# ---------- Edite aqui ----------
WHATSAPP='5567992075203'
ANOTA='https://pedido.anota.ai/loja/facci-sorvetes-e-aai'
SITE='https://facci-sorvetes.vercel.app'
FRASE='Sorvete com calda até o fundo do pote'   # título do topo
# nome, descrição, cor da massa, cor da calda, cor dos pedaços (ou '').
# Mudou sabor ou cor? Rode também: node ferramentas/texturas.js
SABORES=[
 ('Frutas Vermelhas','Massa rosa mesclada com calda de frutas vermelhas.','#f7a3c4','#8d0b2c',''),
 ('Iogurte Grego com Amarena','Massa de iogurte grego com calda de amarena.','#fbf3ea','#5e1033',''),
 ('Leite em Pó com Creme de Avelã','Massa de leite em pó com creme de avelã e cacau.','#fbf0d6','#4b2413',''),
 ('Chocolate Suíço','Para quem prefere chocolate do começo ao fim.','#9a6242','#33160c',''),
 ('Maracujá','Azedinho e refrescante.','#fce694','#e89a0c','#33200f'),
 ('Coco com Chocolate','A dupla clássica dos bombons.','#fdfaf3','#3d1c10','#ffffff'),
 ('Biscoito com Chocolate','Massa clara com biscoito de chocolate.','#f4efe8','#4a2a1d','#211715'),
 ('Abacaxi','Com pedacinhos da fruta.','#fdf4cf','#e0a92c',''),
]
# rótulo, texto do pedido, altura do desenho em rem, é caixa?
TAMANHOS=[('1 L','pote de 1 litro',2.2,0),('1,5 L','pote premium de 1,5 litro',2.5,0),('2 L','pote de 2 litros',2.8,0),('5 L','caixa de 5 litros',3.2,1),('10 L','caixa de 10 litros',3.8,1)]
# nome, cor do picolé, cor do texto
PICOLES=[('Morango','#ff8f8a','#3d0a27'),('Uva','#5b2a91','#fff'),('Limão','#b7dd5b','#3d0a27'),('Coco','#ffffff','#3d0a27'),('Milho verde','#ffd84d','#3d0a27'),('Groselha','#7d0b28','#fff'),('Chocolate branco','#fff1cf','#3d0a27'),('Leite condensado','#ffe3a6','#3d0a27'),('Pinta Língua','#1a5fc4','#fff')]
# --------------------------------

D='Fabricação própria de sorvetes, picolés e açaí no bairro Pioneiros, em Campo Grande (MS). Massa à base de leite em pó. Peça pelo WhatsApp ou delivery.'
zap=lambda t:f'https://wa.me/{WHATSAPP}?text={quote(t)}'
NOVA='target="_blank" rel="noopener"'
def head(t,d,x=''): return f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<meta name="theme-color" content="#8fdfea">
<link rel="icon" href="/img/icon.png">
<link rel="apple-touch-icon" href="/img/icon.png">
<link rel="preload" href="/fonts/bagel.woff2" as="font" type="font/woff2" crossorigin>
<script src="/js/tema.js"></script>
<link rel="stylesheet" href="/css/site.css">
{x}</head>
<body>
'''
TOPO='''<header class="topo">
  <a class="logo" href="/" aria-label="Facci Sorvetes, início"><img src="/img/logo.webp" width="52" height="52" alt=""><span>Facci Sorvetes</span></a>
  <nav id="menu" aria-label="Principal">
    <a href="/#massa">A massa</a>
    <a href="/#picoles">Picolés</a>
    <a href="/#caixas">Festas e revenda</a>
    <a href="/#duvidas">Dúvidas</a>
    <a href="/#onde">Onde fica</a>
  </nav>
  <button type="button" class="tema" id="tema" aria-label="Mudar para tema escuro">
    <svg class="lua" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M20.5 14.6A8.8 8.8 0 0 1 9.4 3.5a8.8 8.8 0 1 0 11.1 11.1z"/></svg>
    <svg class="sol" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="12" cy="12" r="4.6"/><path d="M12 1.8v3M12 19.2v3M1.8 12h3M19.2 12h3M4.8 4.8l2.1 2.1M17.1 17.1l2.1 2.1M4.8 19.2l2.1-2.1M17.1 6.9l2.1-2.1"/></svg>
    <span>Escuro</span>
  </button>
  <a class="botao cta" href="/#pedido">Montar pedido</a>
  <button type="button" class="abrir" id="abrir" aria-expanded="false" aria-controls="menu"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true"><path class="l1" d="M4 8h16"/><path class="l2" d="M4 16h16"/></svg><span>Menu</span></button>
</header>
'''
FOOT='''<footer class="rodape">
  <p class="lema">Sabor que fascina</p>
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
<script src="/js/massa.js" defer></script>
<script src="/js/site.js" defer></script>
</body>
</html>
'''
ld=json.dumps({"@context":"https://schema.org","@type":"IceCreamShop","name":"Facci Sorvetes","description":D,"url":SITE,"image":SITE+"/img/og.jpg","telephone":"+55 67 99207-5203","address":{"@type":"PostalAddress","streetAddress":"Rua Francisco dos Anjos, 1075","addressLocality":"Campo Grande","addressRegion":"MS","postalCode":"79070-190","addressCountry":"BR"},"hasMenu":ANOTA,"sameAs":["https://www.instagram.com/faccisorvetes/","https://www.facebook.com/faccisorvetes/"]},ensure_ascii=False)

POTE='<svg viewBox="0 0 100 104" aria-hidden="true"><path class="m" d="M10 16h80l-9 78q-1 8-9 8H28q-8 0-9-8z"/><path class="c" d="M12 34q14-10 26 2t24 2 26-6l-2 14q-12 8-24-2t-25 2-23-2zM16 68q16-8 28 2t38-4l-2 14q-20 8-34-1t-28 1z"/><path class="v" d="M10 16h80l-9 78q-1 8-9 8H28q-8 0-9-8z"/><ellipse class="m" cx="50" cy="14" rx="42" ry="11"/><path class="c" d="M28 14q10-8 22-3t20 2q-6 9-18 6t-24-5z"/><ellipse class="v" cx="50" cy="14" rx="42" ry="11"/></svg>'
CAIXA='<svg viewBox="0 0 100 104" aria-hidden="true"><path class="m" d="M8 22q10-14 26-8t30-4 28 12z"/><path class="c" d="M24 18q14-8 26-1t26-1l-4 7H28z"/><path class="x" d="M6 22h88v74q0 6-6 6H12q-6 0-6-6z"/><path class="a" d="M6 22h88v9H6z"/><circle class="m" cx="39" cy="57" r="11"/><circle class="c" cx="61" cy="57" r="11"/><circle class="m" cx="50" cy="46" r="11"/><path class="a" d="M22 74h56v13H22z"/></svg>'
bolas='\n'.join(f'        <button type="button" data-sabor="{i}" aria-label="{s[0]}" aria-pressed="{"false" if i else "true"}"><img src="/img/cubas/{i}.webp" width="640" height="480" alt=""></button>' for i,s in enumerate(SABORES))
cubas='\n'.join(f'        <label class="cuba"><input type="checkbox" name="sabor" value="{i}" autocomplete="off" data-nome="{s[0]}" data-texto="{s[1]}" data-a="{s[2]}" data-b="{s[3]}" data-p="{s[4]}"><span class="gelo"><img src="/img/cubas/{i}.webp" width="640" height="480" loading="lazy" alt=""></span><span class="placa">{s[0]}</span></label>' for i,s in enumerate(SABORES))
tams='\n'.join(f'            <label><input type="radio" value="{v}" data-h="{h}"{"" if i else " checked"}><span>{n}</span><template>{CAIXA if cx else POTE}</template></label>' for i,(n,v,h,cx) in enumerate(TAMANHOS))
palitos='\n'.join(f'      <li style="--cor:{c};--txt:{x}"><span>{n}</span></li>' for n,c,x in PICOLES)
frase=' '.join(f'<span>{w}</span>' for w in 'A calda entra mesclada: aparece na lateral e no fundo do pote, não só por cima.'.split())
idx=head('Facci Sorvetes | Sorvete de fabricação própria em Campo Grande, MS',D,f'''<link rel="preload" href="/img/letras.webp" as="image" type="image/webp">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<meta property="og:title" content="Facci Sorvetes: sabor que fascina">
<meta property="og:description" content="{D}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{ld}</script>
''')+f'''<a class="pular" href="#conteudo">Pular para o conteúdo</a>
{TOPO}
<main id="conteudo">
  <section class="abertura">
    <div class="letras" id="letras" aria-hidden="true"><img src="/img/letras.webp" width="1536" height="622" alt="" fetchpriority="high"></div>
    <div class="frente">
      <h1>{FRASE}</h1>
      <div>
        <p>Fabricação própria no Pioneiros, em Campo Grande, com leite em pó na massa em vez de gordura vegetal.</p>
        <div class="acoes">
          <a class="botao" href="#pedido">Montar pedido</a>
          <a class="botao vazado" href="{ANOTA}" {NOVA}>Ver cardápio</a>
        </div>
      </div>
    </div>
    <div class="prova">
      <p>Troque o sabor das letras: <strong id="prova-nome">{SABORES[0][0]}</strong></p>
      <div class="bolas" role="group" aria-label="Sabor das letras">
{bolas}
      </div>
    </div>
  </section>

  <section class="secao pedido" id="pedido">
    <div class="titulo">
      <h2>Monte o seu pedido</h2>
      <p>Escolha um ou mais sabores, com o tamanho e a quantidade de cada um. O WhatsApp abre com a lista pronta, e lá confirmamos valor, disponibilidade e entrega.</p>
    </div>
    <div class="balcao">
      <fieldset class="freezer">
        <legend>Marque quantos sabores quiser</legend>
        <div class="cubas">
{cubas}
        </div>
      </fieldset>
      <div class="comanda" id="comanda">
        <h3>Seu pedido</h3>
        <p id="c-total" role="status">Toque nas cubas para escolher os sabores.</p>
        <ul class="itens" id="itens"></ul>
        <a class="botao" id="enviar" href="{zap('Olá! Quero fazer um pedido.')}" {NOVA}>Pedir no WhatsApp</a>
        <p class="nota">Caixas de 5 e 10 litros são feitas sob encomenda. Mais sabores, açaí e copos montados no <a href="{ANOTA}" {NOVA}>cardápio de delivery</a>.</p>
      </div>
      <template id="item">
        <li>
          <div class="linha"><span class="des"></span><div><strong></strong><small></small></div><button type="button" class="tirar"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
          <fieldset class="tams"><legend class="oculto"></legend>
{tams}
          </fieldset>
          <div class="qtd" role="group"><span aria-hidden="true">Quantidade</span><button type="button" class="menos" aria-label="Diminuir">&minus;</button><output>1</output><button type="button" class="mais" aria-label="Aumentar">+</button></div>
        </li>
      </template>
    </div>
  </section>

  <section class="secao massa" id="massa">
    <div class="prova-calda">
      <img src="/img/frutas-vermelhas.webp" width="698" height="686" loading="lazy" alt="Pote transparente de sorvete rosa com calda de frutas vermelhas na lateral e no fundo">
      <h2 class="frase">{frase}</h2>
    </div>
    <div class="galeria">
      <figure><img src="/img/iogurte-amarena.webp" width="699" height="632" loading="lazy" alt="Sorvete branco com calda escura de amarena e uma cereja inteira"><figcaption>Iogurte grego com amarena</figcaption></figure>
      <figure><img src="/img/creme-chocolate.webp" width="656" height="818" loading="lazy" alt="Pote de sorvete claro com chocolate mesclado por cima e na lateral"><figcaption>Creme com chocolate</figcaption></figure>
      <div class="texto">
        <h3>Batida aqui, com leite em pó</h3>
        <p>A base do nosso sorvete é leite em pó, em vez de gordura vegetal. Preparamos massa, caldas e recheios na nossa produção, no Pioneiros.</p>
      </div>
      <figure><img src="/img/abacaxi-frances.webp" width="694" height="454" loading="lazy" alt="Close de sorvete claro mesclado com calda cor de vinho"><figcaption>Abacaxi francês</figcaption></figure>
      <figure><img src="/img/massa.webp" width="698" height="784" loading="lazy" alt="Massa de sorvete cor-de-rosa sendo batida na produção"><figcaption>Massa saindo da produção</figcaption></figure>
    </div>
  </section>

  <section class="secao picoles" id="picoles">
    <div class="cima">
      <div>
        <h2>Picolé para todo gosto, até para pintar a língua</h2>
        <p>De fruta ou cremoso. Os sabores variam conforme a produção.</p>
        <a class="botao claro" href="{zap('Olá! Quais sabores de picolé vocês têm hoje?')}" {NOVA}>Perguntar sabores de hoje</a>
      </div>
      <img src="/img/picoles.webp" width="694" height="752" loading="lazy" alt="Picolés embalados de limão, milho verde, uva, coco e morango">
      <img src="/img/picole-azul.webp" width="694" height="762" loading="lazy" alt="Picolés azuis do sabor Pinta Língua empilhados">
    </div>
    <ul class="palitos" aria-label="Sabores de picolé" tabindex="0">
{palitos}
    </ul>
  </section>

  <section class="secao volume" id="caixas">
    <h2>Caixa de 5 ou 10 litros, direto de quem fabrica</h2>
    <article>
      <img src="/img/caixa-frutas.webp" width="694" height="768" loading="lazy" alt="Caixa aberta de sorvete rosa com calda vermelha">
      <div>
        <h3>Para a sua festa</h3>
        <p>Diga a data, o número de convidados e os sabores preferidos. Ajudamos a calcular a quantidade.</p>
        <a class="botao" href="{zap('Olá! Quero encomendar sorvete para uma festa. Data: ... Número de convidados: ...')}" {NOVA}>Encomendar para festa</a>
      </div>
    </article>
    <article>
      <img src="/img/caixas.webp" width="680" height="776" loading="lazy" alt="Quatro caixas de 10 litros abertas, com sorvetes de cores diferentes">
      <div>
        <h3>Para o seu balcão</h3>
        <p>Compre direto da fábrica e venda no seu comércio. Combinamos as condições de revenda pelo WhatsApp.</p>
        <a class="botao" href="{zap('Olá! Quero saber como revender os sorvetes da Facci.')}" {NOVA}>Falar sobre revenda</a>
      </div>
    </article>
  </section>

  <section class="secao duvidas" id="duvidas">
    <h2>Dúvidas comuns</h2>
    <div>
      <details><summary>Vocês entregam?</summary><p>Sim. Peça pelo WhatsApp ou pelo cardápio de delivery. A taxa e o prazo dependem do seu endereço e são informados antes de você confirmar.</p></details>
      <details><summary>Preciso encomendar as caixas de 5 e 10 litros?</summary><p>Sim, as caixas são feitas sob encomenda. Chame no WhatsApp com a data em mente para combinarmos o prazo.</p></details>
      <details><summary>Tem sorvete sem leite?</summary><p>Os sorvetes de massa levam leite. Se você tem alergia ou intolerância, fale com a gente antes de pedir para confirmar os ingredientes.</p></details>
      <details><summary>Onde vejo os preços?</summary><p>No cardápio de delivery ou na conversa pelo WhatsApp, onde confirmamos o valor dos sabores e tamanhos que você escolheu.</p></details>
    </div>
  </section>

  <section class="secao onde" id="onde">
    <div>
      <h2>Venha buscar o seu</h2>
      <address>Rua Francisco dos Anjos, 1075<br>Pioneiros, Campo Grande, MS<br>CEP 79070-190</address>
      <dl>
        <div><dt>Horário</dt><dd><mark>[preencher]</mark></dd></div>
        <div><dt>WhatsApp</dt><dd><a href="tel:+{WHATSAPP}">(67) 99207-5203</a></dd></div>
        <div><dt>Redes</dt><dd><a href="https://www.instagram.com/faccisorvetes/" {NOVA}>Instagram</a> e <a href="https://www.facebook.com/faccisorvetes/" {NOVA}>Facebook</a></dd></div>
      </dl>
      <a class="botao" href="https://www.google.com/maps/dir/?api=1&amp;destination=Rua%20Francisco%20dos%20Anjos%2C%201075%2C%20Pioneiros%2C%20Campo%20Grande%2C%20MS" {NOVA}>Traçar rota</a>
    </div>
    <div class="mapa" id="mapa">
      <p>O mapa é do Google e usa cookies.</p>
      <button type="button" class="botao vazado" id="ver-mapa">Aceitar e ver o mapa</button>
    </div>
  </section>
  <a class="botao fixo" id="fixo" href="#pedido" hidden>Montar pedido</a>
</main>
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
<li><strong>Neste site:</strong> não há cadastro nem formulário com dados pessoais. Os sabores, tamanhos e quantidades escolhidos só entram no texto da mensagem que você decide enviar.</li>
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
<p>As fotos e as ilustrações de sabores mostram a aparência aproximada. O produto é artesanal e pode variar em cor e mescla.</p>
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
