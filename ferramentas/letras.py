# Gera img/relevo.webp: o relevo das letras "Facci" usado pelo topo do site.
# Precisa de: pip install fonttools brotli pillow numpy scipy
# Canal R = altura do relevo, G = contorno.
import tempfile
from pathlib import Path
import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import distance_transform_edt, gaussian_filter

R = Path(__file__).resolve().parent.parent
f = TTFont(R / 'fonts/bagel.woff2'); f.flavor = None
ttf = tempfile.NamedTemporaryFile(suffix='.ttf').name; f.save(ttf)
W, H, E = 2048, 830, 2                      # largura, altura, escala de trabalho
fonte = ImageFont.truetype(ttf, 1000)
x, pos = 0, []
for c in 'Facci':
    b = fonte.getbbox(c, anchor='ls'); pos.append((c, x - b[0])); x += b[2] - b[0] - 6
topo = min(fonte.getbbox(c, anchor='ls')[1] for c in 'Facci')
k = (W * E - 48 * E) / x
fonte = ImageFont.truetype(ttf, int(1000 * k))
base = int(-topo * k) + 24 * E
im = Image.new('L', (W * E, H * E)); d = ImageDraw.Draw(im)
for c, px in pos: d.text((24 * E + px * k, base), c, 255, font=fonte, anchor='ls')
# Sem gota embaixo dos dois 'c': vira 'ç'.
# calda que escorre: (x, comprimento, raio) em fração da largura
for px, comp, r in ((.075, .072, .021), (.118, .03, .012), (.335, .058, .017), (.446, .03, .013), (.916, .034, .012), (.948, .075, .019)):
    a, r = px * W * E, r * W * E; y = base + comp * W * E
    d.rounded_rectangle((a - r, base - .06 * W * E, a + r, y), r, fill=255)
m = gaussian_filter(np.asarray(im, float), 9 * E) > 118      # funde calda e letra
m = m | (np.asarray(im) > 127)
m = gaussian_filter(m.astype(float), 4 * E) > .5
dist = distance_transform_edt(m); raio = 78 * E
alt = np.sqrt(1 - (1 - np.clip(dist / raio, 0, 1)) ** 2)
alt = gaussian_filter(alt, 7 * E)
red = lambda a: np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype('uint8')).resize((W, H), Image.LANCZOS))
g = red(gaussian_filter(m.astype(float), .8 * E))
Image.fromarray(np.dstack([red(alt), g, np.zeros_like(g)])).resize((1536, H * 3 // 4), Image.LANCZOS).save(R / 'img/relevo.webp', lossless=True, quality=100, method=6)
print('relevo.webp', W, H, 'linha de base', base / E, 'folga', H - np.where(g.max(1) > 0)[0].max())
