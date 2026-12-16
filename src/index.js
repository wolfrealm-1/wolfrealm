// WolfRealm — roteamento sobre os assets estáticos + cabeçalhos de SEO na borda.
// html_handling = "none" no wrangler.jsonc: só o caminho exato do arquivo
// responde 200. Este script resolve:
//   /           -> /index.html
//   /livro      -> /livro.html
//   /lore       -> /lore/          (301)
//   /lore/x/    -> /lore/x         (301) -> /lore/x.html
//   /blog/x     -> /blog/x.html
// Também consolida o domínio canônico (www -> apex e http -> https), envia
// headers Link canonical / X-Robots-Tag e registra visitas de bots no log.
const BOT_RE = /googlebot|bingbot|yandexbot|duckduckbot|gptbot|oai-searchbot|perplexitybot|claudebot|applebot|indexnow|ahrefsbot|semrushbot|mj12bot|ccbot/i;

function withSeoHeaders(request, response, url) {
  const headers = new Headers(response.headers);
  const ct = headers.get("content-type") || "";
  const path = url.pathname;

  if (path === "/llms.txt" || path === "/llms-full.txt") {
    headers.set("content-type", "text/plain; charset=utf-8");
    headers.set("cache-control", "public, max-age=3600");
  }

  if (path === "/blog/feed.xml") {
    headers.set("content-type", "application/rss+xml; charset=utf-8");
    headers.set("cache-control", "public, max-age=3600");
  }

  if (response.status === 200 && ct.includes("text/html")) {
    // Cabeçalho HTTP equivalente ao <link rel="canonical"> da página.
    // Só em URLs canônicas (.html ou a raiz); atalhos como /livro ou
    // /lore/nexus-0 usam o canonical que está no próprio HTML.
    if (path === "/" || path.endsWith(".html")) {
      headers.set("Link", `<https://realsociety.dev.br${path}>; rel="canonical"`);
    }
    headers.set("X-Robots-Tag", "index, follow, max-image-preview:large");
  } else if (response.status === 404) {
    headers.set("X-Robots-Tag", "noindex");
  }

  return new Response(response.body, {
    status: response.status,
    statusText: response.statusText,
    headers,
  });
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    // Domínio canônico: https://realsociety.dev.br (sem www).
    if (url.hostname.startsWith("www.") || url.protocol !== "https:") {
      const canonical = new URL(url);
      canonical.protocol = "https:";
      canonical.hostname = url.hostname.replace(/^www\./, "");
      return Response.redirect(canonical.toString(), 301);
    }

    let path = url.pathname;

    // Normaliza a raiz das rotas de lore.
    if (path === "/lore") {
      return Response.redirect(new URL("/lore/", url).toString(), 301);
    }
    if (path.startsWith("/lore/") && path !== "/lore/" && path.endsWith("/")) {
      return Response.redirect(
        new URL(path.slice(0, -1) + url.search, url).toString(),
        301
      );
    }

    if (path === "/" || path.endsWith("/")) {
      path += "index.html";
    }

    const assetUrl = new URL(path + url.search, url);
    let response = await env.ASSETS.fetch(new Request(assetUrl, request));

    if (response.status === 404 && !/\.[a-z0-9]+$/i.test(path)) {
      const htmlUrl = new URL(path + ".html" + url.search, url);
      const html = await env.ASSETS.fetch(new Request(htmlUrl, request));
      if (html.status === 200) response = html;
    }

    const ua = request.headers.get("user-agent") || "";
    if (BOT_RE.test(ua)) {
      // Visível em `wrangler tail` e nos logs de observabilidade do Worker.
      console.log(
        JSON.stringify({
          bot: ua.slice(0, 80),
          path: url.pathname,
          status: response.status,
        })
      );
    }

    return withSeoHeaders(request, response, url);
  },
};
