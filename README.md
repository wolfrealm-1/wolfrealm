# WolfRealm — A Origem

Site oficial do livro **WolfRealm — A Origem**: landing page (`index.html`) e leitor completo em 15 capítulos (`livro.html`).

100% estático — HTML, CSS e JavaScript puros, sem build, sem dependências e sem requisições externas (as fontes são locais em `assets/fonts`).

## Estrutura

```
netlify.toml        # publica a pasta site/ (headers, cache e redirect /livro)
site/               # ← pasta publicada
  index.html        # landing page
  livro.html        # leitor dos capítulos
  assets/           # css, js, fontes, imagens e o PDF
download/           # fontes do PDF e renders de página (não publicados)
```

## Rodar localmente

```bash
cd site
python3 -m http.server 8000
# abra http://localhost:8000
```

## Deploy no Cloudflare

O site é publicado como Worker com assets estáticos (`wrangler.jsonc`), em
`https://wolfrealm.wolfrealm.workers.dev`. O `html_handling` está em `none` para
manter as URLs terminadas em `.html`, e `src/index.js` resolve `/` e `/livro`.

Cada push na branch `main` publica sozinho pelo workflow
`.github/workflows/deploy.yml` (GitHub Actions + `wrangler deploy`). Para
publicar daqui sem esperar o GitHub:

```bash
CLOUDFLARE_API_TOKEN=... npx wrangler@3 deploy
```

O `netlify.toml` continua no repositório como referência, mas o Netlify está
sem créditos e não recebe mais deploys.
