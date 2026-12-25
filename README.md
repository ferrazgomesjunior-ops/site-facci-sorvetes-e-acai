# site-facci-sorvetes-e-acai

Site da Facci Sorvetes, sorveteria de fabricação própria em Campo Grande, MS.
No ar em https://facci-sorvetes.vercel.app

Site estático, sem dependências nem etapa de build. A Vercel publica a raiz do repositório; `vercel.json` cuida das URLs e dos cabeçalhos de segurança.

## Como editar

- **Textos, sabores, tamanhos, picolés e WhatsApp:** os arquivos `.html` são gerados. Edite `ferramentas/gerar.py` (as listas ficam no início) e rode `python3 ferramentas/gerar.py`.
- **Cor de um sabor:** depois de gerar o HTML, rode `node ferramentas/texturas.js` para refazer as imagens das cubas, das letras e de compartilhamento.
- **Letras do topo:** `ferramentas/letras.py` cria o relevo `img/relevo.webp`; `js/massa.js` desenha a mescla dentro dele. Sem WebGL, aparece a imagem pronta `img/letras.webp`.
- **Tema claro e escuro:** variáveis no início de `css/site.css`; a troca fica em `js/tema.js`.
- **Prévia para aprovação:** `python3 ferramentas/previa.py` cria a pasta `previa/`, que não é versionada.

## Antes do lançamento

- Preencher os campos marcados com `<mark>`: razão social, CNPJ, e-mail, horário, encarregado de dados e prazos.
- Revisar os textos legais com um advogado. São modelos.
- Confirmar com a loja as descrições dos sabores e a afirmação sobre gordura vegetal.
- Remover `X-Robots-Tag: noindex` de `vercel.json` para o Google listar o site.

## Origem dos materiais

- **Fotos e logo:** recortes de prints do Instagram, do Google e do Facebook da própria loja. Falta confirmar a autorização de uso e trocar pelos originais em alta, com os mesmos nomes, em `img/`.
- **Cubas e letras de sorvete:** ilustrações geradas pelo próprio projeto, não são fotos.
- **Fontes:** Bagel Fat One e Figtree, licença SIL OFL, hospedadas no próprio site.
