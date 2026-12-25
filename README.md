# site-facci-sorvetes-e-acai

Site da Facci Sorvetes, sorveteria de fabricação própria em Campo Grande, MS.
No ar em https://facci-sorvetes.vercel.app

Site estático, sem dependências nem etapa de build. A Vercel publica a raiz do repositório; `vercel.json` cuida das URLs e dos cabeçalhos de segurança.

## Como editar

- **Textos e páginas:** os arquivos `.html` são gerados. Edite `ferramentas/gerar.py` e rode `python3 ferramentas/gerar.py`.
- **Sabores, cores e WhatsApp:** início de `js/site.js`. O número e as descrições dos sabores também estão em `ferramentas/gerar.py`.
- **Tema claro e escuro:** variáveis no início de `css/site.css`; a troca fica em `js/tema.js`.
- **Prévia para aprovação:** `python3 ferramentas/previa.py` cria a pasta `previa/`, que não é versionada.

## Antes do lançamento

- Preencher os campos marcados com `<mark>`: razão social, CNPJ, e-mail, horário, encarregado de dados e prazos.
- Revisar os textos legais com um advogado. São modelos.
- Confirmar com a loja as descrições dos sabores e a afirmação sobre gordura vegetal.
- Remover `X-Robots-Tag: noindex` de `vercel.json` para o Google listar o site.

## Origem dos materiais

- **Fotos e logo:** recortes de prints do Instagram, do Google e do Facebook da própria loja. Falta confirmar a autorização de uso e trocar pelos originais em alta, com os mesmos nomes, em `img/`.
- **Fontes:** Shrikhand e Figtree, licença SIL OFL, hospedadas no próprio site.
