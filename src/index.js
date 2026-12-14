// WolfRealm — roteamento mínimo sobre os assets estáticos.
// html_handling = "none" no wrangler.jsonc: só o caminho exato do arquivo
// responde 200. Este script resolve os dois casos que não têm extensão:
//   /        -> /index.html
//   /livro   -> /livro.html
// Qualquer outro caminho sem extensão tenta o mesmo nome com ".html".
export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    let path = url.pathname;

    if (path === "/" || path.endsWith("/")) {
      path += "index.html";
    }

    const assetUrl = new URL(path + url.search, url);
    let response = await env.ASSETS.fetch(new Request(assetUrl, request));

    if (response.status === 404 && !/\.[a-z0-9]+$/i.test(path)) {
      const htmlUrl = new URL(path + ".html" + url.search, url);
      const html = await env.ASSETS.fetch(new Request(htmlUrl, request));
      if (html.status === 200) return html;
    }

    return response;
  },
};
