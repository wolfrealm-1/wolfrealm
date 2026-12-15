// WolfRealm — roteamento mínimo sobre os assets estáticos.
// html_handling = "none" no wrangler.jsonc: só o caminho exato do arquivo
// responde 200. Este script resolve os dois casos que não têm extensão:
//   /        -> /index.html
//   /livro   -> /livro.html
// Qualquer outro caminho sem extensão tenta o mesmo nome com ".html".
// Também consolida o domínio canônico: www -> apex e http -> https.
// robots.txt servido pelo Worker para evitar a injeção do robots.txt gerenciado
// do Cloudflare, que bloqueava crawlers de IA (GPTBot, ClaudeBot, CCBot etc.).
const ROBOTS = `User-agent: *
Allow: /

# Buscadores e bots de IA: permissão explícita para rastrear e citar o site.
User-agent: Googlebot
Allow: /

User-agent: Googlebot-Image
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: Applebot
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: CCBot
Allow: /

User-agent: Amazonbot
Allow: /

User-agent: meta-externalagent
Allow: /

User-agent: cohere-ai
Allow: /

User-agent: MistralAI-User
Allow: /

User-agent: DuckAssistBot
Allow: /

Sitemap: https://realsociety.dev.br/sitemap.xml
`;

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

    if (url.pathname === "/robots.txt") {
      return new Response(ROBOTS, {
        headers: {
          "Content-Type": "text/plain; charset=utf-8",
          "Cache-Control": "public, max-age=300",
        },
      });
    }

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
