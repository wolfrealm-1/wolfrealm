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

## Deploy no Netlify

O repositório já traz `netlify.toml` com `publish = "site"`, então basta conectar
o repositório no Netlify e não configurar nada no painel:

- **Build command:** *(vazio)*
- **Publish directory:** `site`

Ou, sem Git:

```bash
npx netlify-cli deploy --prod --dir=site
```
