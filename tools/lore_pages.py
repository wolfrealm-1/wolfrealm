#!/usr/bin/env python3
"""Rotas limpas de lore: /lore/<entidade>.html e /lore/index.html.

Cada página resume uma entidade do universo de WolfRealm em linguagem própria,
aponta para o artigo completo do blog e conecta entidades entre si. O objetivo é
criar um silo de entidades com URLs curtas e canônicas próprias.
"""
from __future__ import annotations

BASE = "https://realsociety.dev.br"

PAGES = [
    {
        "slug": "nexus-0",
        "name": "NEXUS-0",
        "kind": "Cidade apagada",
        "title": "NEXUS-0: a cidade apagada de WolfRealm",
        "desc": "NEXUS-0 é a cidade removida dos registros oficiais em WolfRealm — A Origem. Entenda o setor nulo, o acesso de três minutos e o papel da cidade no mistério.",
        "article": "nexus-0-a-cidade-que-nunca-existiu",
        "body": [
            "<p><strong>NEXUS-0</strong> é a cidade que não existe nos registros oficiais de 2147. Ela não desapareceu por um desastre: foi removida por decisão. O detalhe inquietante é que continuou funcionando depois de ser apagada dos mapas e dos arquivos.</p>",
            "<p>Nos registros oficiais, o índice foi reescrito de modo que a ausência pareça natural. Kael percebe a falta porque compara versões de documentos. A cidade aparece associada ao chamado <em>setor nulo</em> e a um acesso com validade de três minutos, um limite que transforma a investigação em corrida contra o tempo.</p>",
            "<p>NEXUS-0 funciona como a prova de que o apagamento tem geografia. Uma pergunta removida da história deixa rastros em lugares concretos: ruas, arquivos, sistemas e pessoas que continuam vivendo onde os mapas oficiais dizem que não há nada.</p>",
        ],
        "related": ["nexus-0-a-cidade-que-nunca-existiu", "o-que-e-apagamento-historico", "megacidade-atlantica-sul"],
    },
    {
        "slug": "doze-coroas",
        "name": "As Doze Coroas",
        "kind": "Panteão",
        "title": "As Doze Coroas de WolfRealm: significado",
        "desc": "As Doze Coroas são os doze tronos de WolfRealm — A Origem, divididos entre seis tronos primordiais e seis de caça. Veja o significado de cada coroa e a relação com os Doze Reinos.",
        "article": "as-doze-coroas",
        "body": [
            "<p><strong>As Doze Coroas</strong> são os doze tronos do universo de WolfRealm — A Origem. Elas se dividem em dois grupos: seis tronos primordiais e seis tronos de caça. Cada coroa tem um nome e um domínio simbólico.</p>",
            "<p>Os seis tronos primordiais são Luxorion, Umbraeon, Noxevar, Pyraxis, Astralion e Vyridan. Os seis tronos de caça são Solaris Fang, Void Howler, Forest Queen, Neon Clash, Terra Fang e Celestial Howler. Juntos, eles formam os <strong>Doze Reinos</strong>, o mapa simbólico do universo.</p>",
            "<p>As coroas não são apenas títulos: cada uma representa uma forma de consciência e uma maneira de olhar para a unidade. A <em>Grande Separação</em>, evento central da história, está ligada à divisão entre os tronos e à perda de uma unidade original.</p>",
        ],
        "related": ["as-doze-coroas", "os-doze-reinos", "reino-dos-lobos"],
    },
    {
        "slug": "porta-34",
        "name": "Porta 34",
        "kind": "Símbolo",
        "title": "A Porta 34 em WolfRealm: o que significa",
        "desc": "A Porta 34 é um dos símbolos mais enigmáticos de WolfRealm — A Origem. Entenda o número, a função de limiar na trama e a ligação com a sequência 13-21-34.",
        "article": "porta-34",
        "body": [
            "<p><strong>A Porta 34</strong> é um dos símbolos mais enigmáticos de WolfRealm — A Origem. Mais do que uma passagem física, ela marca um limiar: o ponto em que uma pergunta deixa de ser proibida e passa a exigir resposta.</p>",
            "<p>O número 34 aparece junto com 12 e com a sequência 13-21-34. Em uma história que trabalha com doze coroas e nove fragmentos, os números não são decoração: eles organizam pistas e conectam o enigma principal a passagens específicas do texto.</p>",
            "<p>Ler a Porta 34 exige atenção ao contexto em que ela aparece. A porta não entrega a resposta; ela indica que o leitor está diante de uma escolha. Para entender o símbolo completo, leia o artigo sobre <a href=\"../blog/porta-34.html\">a Porta 34</a> e o guia <a href=\"../blog/significado-oculto-dos-numeros-12-e-34.html\">dos números 12 e 34</a>.</p>",
        ],
        "related": ["porta-34", "significado-oculto-dos-numeros-12-e-34", "o-enigma-dos-fragmentos"],
    },
    {
        "slug": "kael",
        "name": "Kael",
        "kind": "Personagem",
        "title": "Kael: o arquivista de WolfRealm",
        "desc": "Kael é o arquivista protagonista de WolfRealm — A Origem. Conheça sua função na trama, seu arco e por que ele é um herói improvável.",
        "article": "quem-e-kael",
        "body": [
            "<p><strong>Kael</strong> é o protagonista de WolfRealm — A Origem. Ele não é escolhido por uma profecia, não tem sangue real, arma ancestral nem treinamento secreto. Trabalha com arquivos, na Megacidade Atlântica Sul de 2147.</p>",
            "<p>A rotina dele é comparar, indexar e notar discrepâncias. É um trabalho de segunda categoria em uma civilização que considera o passado resolvido. Essa posição dá a Kael duas vantagens que ninguém valoriza: acesso aos registros e paciência para olhar duas vezes.</p>",
            "<p>Kael recebe um método, e não um poder. Ele avança porque não para de perguntar. Encontra o registro WOLFREALM_0001 e passa a investigar o que a humanidade esqueceu. O arco dele é o de um leitor que descobre que a pergunta é mais importante do que a resposta.</p>",
        ],
        "related": ["quem-e-kael", "o-primeiro-lobo", "o-enigma-dos-fragmentos"],
    },
    {
        "slug": "primeiro-lobo",
        "name": "O Primeiro Lobo",
        "kind": "Símbolo",
        "title": "O Primeiro Lobo de WolfRealm: o que significa",
        "desc": "Quem é o primeiro lobo de WolfRealm: símbolo da consciência que fareja o que foi apagado, sua ligação com a Fonte e com o enigma dos fragmentos.",
        "article": "o-primeiro-lobo",
        "body": [
            "<p><strong>O Primeiro Lobo</strong> é o símbolo central de WolfRealm — A Origem. Ele não é apenas um animal: representa a consciência que fareja o que foi apagado e a capacidade de perceber o que a maioria prefere ignorar.</p>",
            "<p>A imagem do lobo conecta o protagonista Kael à <em>Fonte</em> e ao núcleo do universo chamado <a href=\"../blog/reino-dos-lobos.html\">Reino dos Lobos</a>. O lobo é o guia que não se contenta com a resposta pronta e que segue o rastro de uma pergunta esquecida.</p>",
            "<p>Na estrutura do enigma, o Primeiro Lobo é a chave de leitura dos nove fragmentos: cada fragmento só significa algo quando lido em relação aos outros. Para saber mais, leia <a href=\"../blog/o-primeiro-lobo.html\">o primeiro lobo</a> e <a href=\"../blog/o-enigma-dos-fragmentos.html\">o enigma dos fragmentos</a>.</p>",
        ],
        "related": ["o-primeiro-lobo", "reino-dos-lobos", "o-enigma-dos-fragmentos"],
    },
    {
        "slug": "sociedade-dos-adormecidos",
        "name": "A Sociedade dos Adormecidos",
        "kind": "Organização",
        "title": "A Sociedade dos Adormecidos em WolfRealm",
        "desc": "A Sociedade dos Adormecidos é a estrutura que herda o segredo dos Fundadores em WolfRealm. Entenda seu funcionamento, sua ética e o preço de manter o mundo dormindo.",
        "article": "sociedade-dos-adormecidos",
        "body": [
            "<p><strong>A Sociedade dos Adormecidos</strong> é a estrutura que herda o segredo dos Fundadores em WolfRealm — A Origem. Ela mantém funcionando o apagamento que a humanidade de 2147 nem sabe que sofreu.</p>",
            "<p>Os Adormecidos não são vilões de desenho animado. Eles acreditam que o esquecimento é uma forma de proteção: certas perguntas teriam causado destruição, e a humanidade precisaria dormir para continuar em paz. A ética do grupo é o sacrifício da verdade em nome da estabilidade.</p>",
            "<p>O preço de manter o mundo dormindo aparece no modo como a sociedade age: arquivos são reescritos, cidades somem dos mapas e perguntas são classificadas como proibidas. Quem acorda dessas estruturas é o leitor, junto com Kael.</p>",
        ],
        "related": ["sociedade-dos-adormecidos", "quem-sao-os-fundadores", "nexus-0-a-cidade-que-nunca-existiu"],
    },
    {
        "slug": "fundadores",
        "name": "Os Fundadores",
        "kind": "Organização",
        "title": "Os Fundadores de WolfRealm: quem são",
        "desc": "Os Fundadores são a sociedade que decidiu o que a humanidade deveria esquecer em WolfRealm — A Origem. Entenda o projeto WolfRealm, o Livro da Unidade e a origem do segredo.",
        "article": "quem-sao-os-fundadores",
        "body": [
            "<p><strong>Os Fundadores</strong> são a sociedade que decidiu o que a humanidade deveria esquecer. Eles são anteriores à Sociedade dos Adormecidos e estão ligados ao projeto que deu nome ao registro <em>WOLFREALM_0001</em>.</p>",
            "<p>A decisão dos Fundadores deu origem ao mundo de 2147: uma civilização que acredita ter respondido a todas as perguntas, porque as perguntas incômodas foram removidas dos registros. O <a href=\"../blog/o-livro-da-unidade.html\">Livro da Unidade</a>, com seus sete princípios, é uma das chaves do que eles pretendiam.</p>",
            "<p>Os Fundadores não aparecem como um bloco único: o segredo se divide em camadas, e a Sociedade dos Adormecidos é uma delas. Para entender a origem do segredo, leia <a href=\"../blog/quem-sao-os-fundadores.html\">quem são os Fundadores</a> e <a href=\"../blog/sociedade-dos-adormecidos.html\">a Sociedade dos Adormecidos</a>.</p>",
        ],
        "related": ["quem-sao-os-fundadores", "sociedade-dos-adormecidos", "o-livro-da-unidade"],
    },
    {
        "slug": "reino-dos-lobos",
        "name": "O Reino dos Lobos",
        "kind": "Conceito",
        "title": "Reino dos Lobos: o que é e o que significa",
        "desc": "Reino dos Lobos é o núcleo simbólico de WolfRealm — A Origem. Entenda o que é, a origem do nome, os Doze Reinos, o primeiro lobo e como ler o livro.",
        "article": "reino-dos-lobos",
        "body": [
            "<p><strong>Reino dos Lobos</strong> é o nome simbólico do núcleo de WolfRealm — A Origem. Não é um território com fronteiras em um mapa: é uma forma de olhar o mundo e, ao mesmo tempo, o nome pelo qual o universo ficcional ficou conhecido.</p>",
            "<p>A expressão atravessa o prólogo, os capítulos, os fragmentos e as conversas de quem já leu o livro. Ela conecta o lobo como símbolo da consciência que fareja o apagado aos Doze Reinos e às Doze Coroas.</p>",
            "<p>Para o leitor que chega ao universo pelo termo, o caminho é entender que o título oficial da obra é <em>WolfRealm — A Origem</em>, de LUXORION, e que o Reino dos Lobos é o seu coração simbólico. O guia completo está em <a href=\"../blog/reino-dos-lobos.html\">Reino dos Lobos</a>.</p>",
        ],
        "related": ["reino-dos-lobos", "o-primeiro-lobo", "as-doze-coroas"],
    },
    {
        "slug": "livro-da-unidade",
        "name": "O Livro da Unidade",
        "kind": "Livro interno",
        "title": "O Livro da Unidade: os sete princípios de WolfRealm",
        "desc": "O Livro da Unidade reúne os sete princípios de WolfRealm — A Origem: sobrevivência, conhecimento, razão, consciência, conexão, unidade e revelação.",
        "article": "o-livro-da-unidade",
        "body": [
            "<p><strong>O Livro da Unidade</strong> é o texto que reúne os sete princípios do universo de WolfRealm — A Origem: sobrevivência, conhecimento, razão, consciência, conexão, unidade e revelação.</p>",
            "<p>Os princípios funcionam como uma escada: cada um prepara o seguinte. A sobrevivência garante o corpo; o conhecimento organiza o mundo; a razão examina; a consciência percebe; a conexão liga; a unidade integra; a revelação mostra o que estava além.</p>",
            "<p>O Livro da Unidade é uma das chaves do que os Fundadores pretendiam proteger. Ele não é um manual de respostas, mas um roteiro de perguntas. Para entender cada princípio, leia <a href=\"../blog/o-livro-da-unidade.html\">O Livro da Unidade</a>.</p>",
        ],
        "related": ["o-livro-da-unidade", "quem-sao-os-fundadores", "o-primeiro-lobo"],
    },
    {
        "slug": "ultima-letra",
        "name": "A Última Letra",
        "kind": "Símbolo",
        "title": "A Última Letra de WolfRealm: o símbolo final",
        "desc": "A Última Letra é a peça final do enigma de WolfRealm — A Origem. Entenda por que o livro escolheu uma letra e não uma arma, e como o símbolo atravessa a trama.",
        "article": "o-que-e-a-ultima-letra",
        "body": [
            "<p><strong>A Última Letra</strong> é a peça final do enigma de WolfRealm — A Origem. O livro escolheu uma letra, e não uma arma, porque a resposta do universo está ligada à compreensão, e não à força.</p>",
            "<p>A letra é o último elemento de uma sequência de nove fragmentos. Nenhum fragmento isolado é suficiente: o enigma é um protocolo de leitura, e a Última Letra só faz sentido quando o leitor entende a relação entre as partes.</p>",
            "<p>No fim, a palavra não abre a porta por si só; a compreensão abre. Para acompanhar o raciocínio sem spoiler da palavra final, leia <a href=\"../blog/como-resolver-o-enigma-de-wolfrealm.html\">como resolver o enigma</a> e <a href=\"../blog/o-que-e-a-ultima-letra.html\">a Última Letra</a>.</p>",
        ],
        "related": ["o-que-e-a-ultima-letra", "o-enigma-dos-fragmentos", "como-resolver-o-enigma-de-wolfrealm"],
    },
    {
        "slug": "enigma-dos-fragmentos",
        "name": "O Enigma dos Fragmentos",
        "kind": "Enigma",
        "title": "O enigma dos nove fragmentos de WolfRealm",
        "desc": "O que é o enigma dos nove fragmentos em WolfRealm — A Origem, de LUXORION: a função de cada fragmento, por que a ordem importa e a relação com as Doze Coroas e a Última Letra.",
        "article": "o-enigma-dos-fragmentos",
        "body": [
            "<p><strong>O enigma dos fragmentos</strong> é o protocolo de leitura de WolfRealm — A Origem. São nove fragmentos que só significam algo quando lidos em relação uns aos outros.</p>",
            "<p>Cada fragmento pode aparecer como trecho de registro antigo, sonho recorrente, símbolo num mural, inscrição em NEXUS-0 ou linha de código corrompida. O suporte muda; a função é sempre a mesma: ser uma condição de leitura para o próximo.</p>",
            "<p>O enigma não é um quebra-cabeça de palavras cruzadas. A ordem importa, e a palavra final é uma descoberta do leitor. Para começar sem spoiler, leia <a href=\"../blog/o-enigma-dos-fragmentos.html\">os 9 fragmentos</a> e <a href=\"../blog/como-resolver-o-enigma-de-wolfrealm.html\">o guia passo a passo</a>.</p>",
        ],
        "related": ["o-enigma-dos-fragmentos", "como-resolver-o-enigma-de-wolfrealm", "o-que-e-a-ultima-letra"],
    },
    {
        "slug": "megacidade-atlantica-sul",
        "name": "Megacidade Atlântica Sul",
        "kind": "Lugar",
        "title": "Megacidade Atlântica Sul: o cenário de WolfRealm",
        "desc": "Como é a Megacidade Atlântica Sul, o cenário de WolfRealm — A Origem em 2147: arquitetura, cotidiano, arquivos e o contraste com NEXUS-0.",
        "article": "megacidade-atlantica-sul",
        "body": [
            "<p><strong>A Megacidade Atlântica Sul</strong> é o cenário principal de WolfRealm — A Origem, em 2147. É uma cidade grande o suficiente para esconder cidades inteiras dentro do próprio esquecimento.</p>",
            "<p>O cotidiano é organizado por sistemas, arquivos e respostas rápidas. A cidade acredita ter resolvido os grandes problemas da humanidade. O contraste com <a href=\"../lore/nexus-0.html\">NEXUS-0</a>, a cidade apagada, mostra que o progresso também pode ser uma forma de cegueira.</p>",
            "<p>Para o leitor, a Megacidade é o ponto de partida realista de uma história que se torna simbólica. Para saber mais, leia <a href=\"../blog/megacidade-atlantica-sul.html\">Megacidade Atlântica Sul</a> e <a href=\"../blog/era-da-resposta-2147.html\">a Era da Resposta</a>.</p>",
        ],
        "related": ["megacidade-atlantica-sul", "era-da-resposta-2147", "nexus-0-a-cidade-que-nunca-existiu"],
    },
    {
        "slug": "os-observadores",
        "name": "Os Observadores",
        "kind": "Organização",
        "title": "Os Observadores de WolfRealm: quem são",
        "desc": "Os Observadores em WolfRealm são a camada que registra sem intervir. Entenda o Primeiro Registro dos Observadores e o papel da vigilância no livro.",
        "article": "os-observadores",
        "body": [
            "<p><strong>Os Observadores</strong> são a camada de WolfRealm — A Origem que registra sem intervir. Eles acompanham os acontecimentos e mantêm o <em>Primeiro Registro</em>, uma das fontes que Kael consulta.</p>",
            "<p>A ética dos Observadores é a da neutralidade: ver e anotar, sem mudar o curso dos fatos. Em uma história sobre memória e apagamento, essa neutralidade é ao mesmo tempo valiosa e perigosa: quem registra pode preservar a verdade, mas também pode ajudar a escondê-la.</p>",
            "<p>O papel da vigilância no livro conecta os Observadores aos Fundadores e à Sociedade dos Adormecidos. Para saber mais, leia <a href=\"../blog/os-observadores.html\">os Observadores</a> e <a href=\"../blog/sociedade-dos-adormecidos.html\">a Sociedade dos Adormecidos</a>.</p>",
        ],
        "related": ["os-observadores", "sociedade-dos-adormecidos", "quem-sao-os-fundadores"],
    },
    {
        "slug": "realsociety",
        "name": "Realsociety",
        "kind": "Projeto editorial",
        "title": "Realsociety: o projeto por trás de WolfRealm",
        "desc": "Realsociety é o projeto editorial por trás de WolfRealm — A Origem. Entenda o nome, a proposta de publicar ficção especulativa em português e a ligação com o livro.",
        "article": "o-que-e-realsociety",
        "body": [
            "<p><strong>Realsociety</strong> é o projeto editorial por trás de WolfRealm — A Origem, de LUXORION. O nome aparece no domínio realsociety.dev.br e na assinatura das páginas do site.</p>",
            "<p>A proposta é publicar ficção especulativa em português com leitura gratuita no navegador. O projeto reúne o livro, o blog, o glossário e a coleção NFT lobi-345 em torno de um mesmo universo.</p>",
            "<p>Realsociety não é o nome do livro nem do autor: é a estrutura editorial que publica a obra. Para saber mais, leia <a href=\"../blog/o-que-e-realsociety.html\">o que é a Realsociety</a> e <a href=\"../blog/luxorion-autor-wolfrealm.html\">quem é LUXORION</a>.</p>",
        ],
        "related": ["o-que-e-realsociety", "luxorion-autor-wolfrealm", "o-que-e-wolfrealm"],
    },
]


def render_page(p: dict, nav: list[dict]) -> str:
    url = f"{BASE}/lore/{p['slug']}.html"
    article_url = f"{BASE}/blog/{p['article']}.html"
    body_html = "\n".join("        " + b for b in p["body"])
    related_links = "\n".join(
        f'          <li><a href="./{r["slug"]}.html">{r["name"]}</a></li>'
        for r in nav
        if r["slug"] in p["related"]
    )
    others = "\n".join(
        f'        <a href="./{r["slug"]}.html">{r["name"]}</a>' for r in nav if r["slug"] != p["slug"]
    )
    jsonld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": f"{BASE}/#website",
                "name": "WolfRealm — A Origem",
                "url": f"{BASE}/",
                "inLanguage": "pt-BR",
                "publisher": {"@id": f"{BASE}/#organization"},
            },
            {
                "@type": "Organization",
                "@id": f"{BASE}/#organization",
                "name": "Realsociety",
                "url": f"{BASE}/",
                "sameAs": [
                    "https://www.instagram.com/wolfrealm_/",
                    "https://www.reddit.com/r/Wolfrealm/",
                ],
            },
            {
                "@type": "Person",
                "@id": f"{BASE}/#author",
                "name": "LUXORION",
                "url": f"{BASE}/blog/luxorion-autor-wolfrealm.html",
            },
            {
                "@type": "Book",
                "@id": f"{BASE}/#book",
                "name": "WolfRealm — A Origem",
                "author": {"@id": f"{BASE}/#author"},
                "url": f"{BASE}/livro.html",
            },
            {
                "@type": "Article",
                "@id": url + "#article",
                "headline": p["title"],
                "description": p["desc"],
                "inLanguage": "pt-BR",
                "url": url,
                "mainEntityOfPage": url,
                "author": {"@id": f"{BASE}/#author"},
                "publisher": {"@id": f"{BASE}/#organization"},
                "isPartOf": {"@id": f"{BASE}/#website"},
                "about": [{"@id": f"{BASE}/#book"}, {"@id": article_url + "#article"}],
                "mentions": [{"@id": f"{BASE}/#book"}, {"@id": f"{BASE}/#author"}],
            },
            {
                "@type": "BreadcrumbList",
                "@id": url + "#breadcrumb",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{BASE}/"},
                    {"@type": "ListItem", "position": 2, "name": "Lore", "item": f"{BASE}/lore/"},
                    {"@type": "ListItem", "position": 3, "name": p["name"], "item": url},
                ],
            },
        ],
    }
    import json

    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#0a0a0a">
  <title>{p['title']}</title>
  <meta name="description" content="{p['desc']}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="author" content="LUXORION">
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="text/plain" title="llms.txt — resumo do site para IA" href="{BASE}/llms.txt">
  <link rel="alternate" type="text/plain" title="llms-full.txt — guia completo para IA" href="{BASE}/llms-full.txt">
  <meta property="og:type" content="article">
  <meta property="og:locale" content="pt_BR">
  <meta property="og:site_name" content="WolfRealm — A Origem">
  <meta property="og:title" content="{p['title']}">
  <meta property="og:description" content="{p['desc']}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{BASE}/assets/img/cover-1200.jpg">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="stylesheet" href="/assets/style.css?v=20261210">
  <link rel="stylesheet" href="/assets/blog.css?v=20261216">
  <script type="application/ld+json">
{json.dumps(jsonld, ensure_ascii=False, indent=2)}
  </script>
  <script src="/assets/blog.js?v=20261216" defer></script>
</head>
<body class="blog">
  <header class="b-header">
    <div class="b-header-inner">
      <a class="brand" href="/index.html" aria-label="WolfRealm — início">
        <img src="/assets/img/emblem.webp" alt="" width="34" height="34" decoding="async">
        <span>Wolf<b>Realm</b></span>
      </a>
      <nav class="b-nav" aria-label="Navegação">
        <a href="/index.html">Início</a>
        <a href="/blog/index.html">Blog</a>
        <a href="/lore/index.html" class="is-active">Lore</a>
        <a href="/blog/glossario-wolfrealm.html">Glossário</a>
        <a href="/livro.html">Ler o livro</a>
      </nav>
      <a class="b-btn b-nav-cta" href="/livro.html">Ler o livro</a>
    </div>
  </header>
  <main class="b-main">
    <article class="b-article">
      <nav class="b-crumbs" aria-label="Trilha de navegação">
        <a href="/index.html">Início</a> <span>/</span> <a href="/lore/index.html">Lore</a> <span>/</span> <span>{p['name']}</span>
      </nav>
      <p class="b-kicker">{p['kind']} · Entidade do universo</p>
      <h1>{p['name']}</h1>
      <p class="b-lede">{p['desc']}</p>
      <section class="b-quick" aria-label="Resposta rápida">
        <p class="b-quick-label">Em uma frase</p>
        <p>{p['body'][0].replace('<p>', '').replace('</p>', '')}</p>
      </section>
      <div class="b-body">
{body_html}
      </div>
      <aside class="b-cta">
        <p class="b-cta-kicker">Leia a obra completa</p>
        <h2>WolfRealm — A Origem</h2>
        <p>Quinze capítulos, nove fragmentos e uma pergunta que atravessa o universo. Leitura gratuita no navegador, sem cadastro.</p>
        <p class="b-cta-actions"><a class="b-btn" href="/livro.html">Ler o livro agora →</a></p>
      </aside>
      <section class="b-related">
        <h2>Artigos completos sobre {p['name']}</h2>
        <ul>
          <li><a href="/blog/{p['article']}.html">Leia o guia completo: {p['name']}</a></li>
{related_links}
        </ul>
        <p class="b-pillar">Outras entidades: {others}</p>
      </section>
    </article>
  </main>
  <footer class="b-footer">
    <div class="b-footer-inner">
      <p><strong>WolfRealm — A Origem</strong> · Blog oficial do universo criado por LUXORION. Obra de ficção.</p>
      <p class="b-copy">© 2026 WolfRealm · Realsociety. “A unidade é o caminho. O equilíbrio é a chave. O lobo é a verdade.”</p>
    </div>
  </footer>
</body>
</html>
"""


def render_index() -> str:
    url = f"{BASE}/lore/"
    rows = "\n".join(
        f'        <li class="b-card"><a href="./{p["slug"]}.html">'
        f'<span class="b-card-cat">{p["kind"]}</span>'
        f'<h3>{p["name"]}</h3><p>{p["desc"]}</p></a></li>'
        for p in PAGES
    )
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#0a0a0a">
  <title>Lore de WolfRealm — entidades do universo</title>
  <meta name="description" content="Lore de WolfRealm — A Origem: entidades do universo em rotas limpas. NEXUS-0, Doze Coroas, Porta 34, Kael, Primeiro Lobo, Fundadores e mais.">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <link rel="canonical" href="{url}">
  <link rel="alternate" type="text/plain" title="llms-full.txt — guia completo para IA" href="{BASE}/llms-full.txt">
  <meta property="og:type" content="website">
  <meta property="og:title" content="Lore de WolfRealm — entidades do universo">
  <meta property="og:description" content="Entidades do universo de WolfRealm — A Origem em rotas limpas.">
  <meta property="og:url" content="{url}">
  <link rel="stylesheet" href="/assets/style.css?v=20261210">
  <link rel="stylesheet" href="/assets/blog.css?v=20261216">
  <script src="/assets/blog.js?v=20261216" defer></script>
</head>
<body class="blog">
  <header class="b-header">
    <div class="b-header-inner">
      <a class="brand" href="/index.html" aria-label="WolfRealm — início">
        <img src="/assets/img/emblem.webp" alt="" width="34" height="34" decoding="async">
        <span>Wolf<b>Realm</b></span>
      </a>
      <nav class="b-nav" aria-label="Navegação">
        <a href="/index.html">Início</a>
        <a href="/blog/index.html">Blog</a>
        <a href="/lore/index.html" class="is-active">Lore</a>
        <a href="/blog/glossario-wolfrealm.html">Glossário</a>
        <a href="/livro.html">Ler o livro</a>
      </nav>
      <a class="b-btn b-nav-cta" href="/livro.html">Ler o livro</a>
    </div>
  </header>
  <main class="b-main">
    <div class="b-hero">
      <p class="b-kicker">Lore · {len(PAGES)} entidades</p>
      <h1>As entidades de <em>WolfRealm</em>, em rotas limpas</h1>
      <p class="b-lede">Cada página resume uma entidade do universo de WolfRealm — A Origem e aponta para o guia completo no blog. Pontos de entrada curtos para leitores, buscadores e IAs.</p>
    </div>
    <section class="b-group">
      <h2>Entidades <small>{len(PAGES)} páginas</small></h2>
      <ul class="b-grid">
{rows}
      </ul>
    </section>
  </main>
  <footer class="b-footer">
    <div class="b-footer-inner">
      <p><strong>WolfRealm — A Origem</strong> · Blog oficial do universo criado por LUXORION. Obra de ficção.</p>
      <p class="b-copy">© 2026 WolfRealm · Realsociety. “A unidade é o caminho. O equilíbrio é a chave. O lobo é a verdade.”</p>
    </div>
  </footer>
</body>
</html>
"""
