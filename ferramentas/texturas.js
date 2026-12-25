// Gera img/cubas/*.webp, img/letras.webp e img/og.jpg a partir de js/massa.js e dos sabores do index.html.
// Uso: node ferramentas/texturas.js (precisa do playwright)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const raiz = path.resolve(__dirname, '..'), ler = (p) => fs.readFileSync(path.join(raiz, p));
const uri = (p, t) => `data:${t};base64,${ler(p).toString('base64')}`;
(async () => {
  const sabores = [...ler('index.html').toString().matchAll(/data-a="(.*?)" data-b="(.*?)" data-p="(.*?)"/g)].map(([, a, b, p]) => ({ a, b, p }));
  const b = await chromium.launch(), pg = await b.newPage({ viewport: { width: 1600, height: 900 } });
  await pg.setContent('<body style="margin:0"></body>');
  await pg.addScriptTag({ content: ler('js/massa.js').toString() });
  const salvar = (p, d) => fs.writeFileSync(path.join(raiz, p), Buffer.from(d.split(',')[1], 'base64'));
  const tirar = (w, h, s, giro, relevo) => pg.evaluate(async ([w, h, s, giro, relevo]) => {
    const c = document.createElement('canvas');
    c.style.cssText = `width:${w}px;height:${h}px;display:block`;
    document.body.replaceChildren(c);
    let im = null;
    if (relevo) { im = new Image(); im.src = relevo; await im.decode(); }
    criarMassa(c, im, giro).trocar(s);
    return c.toDataURL('image/webp', 0.84);
  }, [w, h, s, giro, relevo]);
  fs.mkdirSync(path.join(raiz, 'img/cubas'), { recursive: true });
  for (const [i, s] of sabores.entries()) salvar(`img/cubas/${i}.webp`, await tirar(640, 480, s, i * 2.3, null));
  const letras = await tirar(1536, 622, sabores[0], 0, uri('img/relevo.webp', 'image/webp'));
  salvar('img/letras.webp', letras);
  await pg.setViewportSize({ width: 1200, height: 630 });
  await pg.setContent(`<style>@font-face{font-family:B;src:url(${uri('fonts/bagel.woff2', 'font/woff2')})}</style><body style="margin:0;background:#8fdfea;color:#3d0a27;font:52px/1.1 B;text-align:center"><img src="${letras}" style="width:1060px;margin:42px 0 26px"><div>${ler('index.html').toString().match(/<h1>(.*?)<\/h1>/)[1]}</div></body>`);
  await pg.evaluate(() => document.fonts.ready);
  await pg.screenshot({ path: path.join(raiz, 'img/og.jpg'), type: 'jpeg', quality: 84 });
  await b.close();
})();
