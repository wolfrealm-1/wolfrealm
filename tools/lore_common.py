#!/usr/bin/env python3
"""Motor dos artigos de lore (mitologia, lendas, símbolos e ficção científica).

Cada verbete dos módulos lore_*.py traz título, contexto histórico, descrição,
palavras-chave, quatro fatos e um fecho analítico. Este módulo transforma esses
dados em artigos completos, com variantes de redação escolhidas de forma
determinística pelo slug — o mesmo verbete gera sempre o mesmo texto.
"""
from __future__ import annotations

import hashlib
import re
import unicodedata
from datetime import date, timedelta
from pathlib import Path

MYTH = Path(__file__).resolve().parent.parent / "site" / "assets" / "img" / "myth"

HUBS = {
    "mitologia": ("mitologia-lobos", "Mitologia dos Lobos",
                  "Dossiê de mitologia: lobos nos panteões nórdico, grego, romano, eslavo, turco, japonês, chinês e ameríndio."),
    "lendas": ("lendas-de-lobos", "Lendas & Folclore",
               "Dossiê de lendas: lobisomens, bestas históricas, lobos de santos, crianças-lobo e histórias pouco conhecidas."),
    "simbolos": ("simbolos-de-lobos", "Símbolos & Misticismo",
                 "Dossiê de símbolos: alquimia, heráldica, sonhos, totens, constelações e o lobo na linguagem."),
    "fc": ("ficcao-cientifica-lobos", "Ficção Científica",
           "Dossiê de ficção científica: lobos clonados, consciência artificial, matilhas como rede e o bestiário de 2147."),
    "comparativos": ("comparativos-de-lobos", "Comparativos",
                     "Comparações diretas entre lobos, lobisomens, feras e mitos: quem é mais forte, qual a diferença e o que cada tradição diz."),
    "termos": ("termos-de-lobos", "Termos & Palavras",
               "Dicionário de termos isolados e expressões de cauda longa sobre lobos, lobisomens, licantropia e mitologia."),
    "perguntas": ("perguntas-de-lobos", "Perguntas & Respostas",
                  "Respostas para as buscas em forma de pergunta sobre lobos, lobisomens, licantropia, folclore e WolfRealm."),
}

PILLARS = {
    "mitologia": "o-simbolo-do-lobo",
    "lendas": "livro-de-fantasia-com-lobos",
    "simbolos": "o-primeiro-lobo",
    "fc": "ficcao-especulativa-inteligencia-artificial-consciencia",
}

IMAGES = {
    "mitologia": ["mitologia-nordica", "mitologia-grega", "mitologia-celta"],
    "lendas": ["lenda-iberica", "lenda-floresta", "lenda-xama"],
    "simbolos": ["simbolo-alquimia", "simbolo-heraldica", "simbolo-lua"],
    "fc": ["fc-cyber", "fc-cosmico", "fc-lab"],
}

IMAGE_ALT = {
    "mitologia-nordica": "Lobo estilizado diante de runas nórdicas e aurora boreal",
    "mitologia-grega": "Loba de bronze em estilo clássico grego sob luz de templo",
    "mitologia-celta": "Lobo em meio a entrelaçados celtas na névoa",
    "lenda-iberica": "Lobo ibérico ao luar em paisagem de serra",
    "lenda-floresta": "Vulto de lobo entre árvores de floresta escura",
    "lenda-xama": "Lobo totêmico diante de tambor xamânico e fogueira",
    "simbolo-alquimia": "Lobo e leão em gravura alquímica sobre pergaminho",
    "simbolo-heraldica": "Lobo rampante em brasão heráldico dourado",
    "simbolo-lua": "Lobo uivando para a lua em céu místico",
    "fc-cyber": "Lobo holográfico neon em cidade futurista",
    "fc-cosmico": "Lobo de silhueta estelar em nebulosa profunda",
    "fc-lab": "Lobo em cápsula de laboratório futurista com luz fria",
}

# Datas dos dossiês: os mais recentes primeiro, como uma expansão recente do blog.
_IMG_DATE = {
    "mitologia": date(2026, 12, 6),
    "lendas": date(2026, 10, 7),
    "simbolos": date(2026, 8, 8),
    "fc": date(2026, 6, 9),
}

INTRO_1 = {
    "mitologia": [
        "Há dois jeitos de se aproximar de {t2}. O primeiro é tratá-lo como peça de museu, curiosidade de um panteão que ninguém mais cultua. O segundo — o que este texto adota — é lê-lo como a resposta que uma cultura deu a uma pergunta prática: como conviver com aquilo que não se deixa domesticar. O material de base vem de {ctx}.",
        "{t2} costuma ser resumido em uma frase de almanaque. A frase não é falsa, mas perde o essencial: a história só funciona dentro de {ctx}, onde o lobo não é vilão de desenho animado, e sim vizinho, concorrente, às vezes antepassado.",
        "Em {ctx}, o lobo nunca foi apenas um animal. Ele organiza fronteiras: entre a aldeia e a mata, entre o vivo e o morto, entre o que se pode nomear e o que é melhor evitar. {t2} é uma das portas de entrada para esse mapa.",
    ],
    "lendas": [
        "Toda lenda de lobo nasce de um encontro real que ninguém conseguiu explicar direito. {t2} é um desses casos: o que sobrou em {ctx} é metade testemunho, metade aviso, e a parte mais interessante é justamente a costura entre as duas coisas.",
        "Lendas não são mentiras antigas; são documentos de medo. {t2} mostra o que uma comunidade de {ctx} temia, o que ela considerava imperdoável e o que ela precisava acreditar para dormir.",
        "{t2} aparece em {ctx} em versões que não combinam entre si — e é aí que a história fica boa. Cada variante acrescenta um detalhe que a anterior não tinha, como se a lenda se corrigisse de geração em geração.",
    ],
    "simbolos": [
        "Um símbolo não significa uma coisa só; ele acumula camadas até virar uma palavra curta que carrega séculos. {t2} é um desses casos: o que hoje parece imagem decorativa começou como um problema técnico ou teológico em {ctx}.",
        "Quando o lobo vira símbolo, ele deixa de ser bicho e passa a ser argumento. {t2} mostra como isso aconteceu em {ctx} — e por que a imagem sobreviveu tanto tempo depois que a crença original deixou de fazer sentido.",
        "{t2} é daqueles símbolos que mudam de dono. Surgido em {ctx}, ele foi reinterpretado por religiosos, heraldistas, alquimistas e publicitários, e cada grupo acrescentou um andar ao edifício.",
    ],
    "fc": [
        "Ficção científica não inventa o futuro: ela testa hipóteses usando o presente como cobaia. {t2} é um desses testes, e o lobo entra nele porque é o animal que a espécie humana nunca conseguiu esquecer.",
        "Há uma pergunta por trás de {t2} que a ficção científica persegue desde os anos 1950: o que sobra de nós quando a técnica resolve tudo? O lobo, nesse cenário, funciona como contraprova.",
        "{t2} parte de uma premissa simples e desconfortável: qualquer tecnologia que imite a vida vai esbarrar no lobo. Não no animal em si, mas no que ele representa — faro, matilha, território, memória.",
    ],
}

INTRO_2 = {
    "mitologia": [
        "Abaixo, o que os textos preservaram, o que ficou de fora e por que a figura continua sendo reescrita por cada geração que a encontra.",
        "O que segue separa três coisas que costumam vir misturadas: o que está nas fontes, o que é interpretação posterior e o que é invenção moderna com verniz de antiguidade.",
        "Vale ler com um aviso: mitologia não é um sistema fechado. As versões convivem, se contradizem e às vezes foram escritas por inimigos do culto que descrevem.",
    ],
    "lendas": [
        "O relato abaixo segue a versão mais difundida, com as variantes que mudam o sentido da história.",
        "Reconstruir uma lenda é como restaurar um vitral quebrado: cada pedaço está no lugar errado. O que segue é a montagem mais consistente entre as fontes disponíveis.",
        "Nenhuma dessas histórias foi registrada por quem a viveu. Quem escreveu tinha interesse em provar alguma coisa — e saber disso muda a leitura.",
    ],
    "simbolos": [
        "O que segue desmonta o símbolo em três camadas: a origem material, a leitura religiosa e o uso contemporâneo.",
        "Abaixo, a trajetória do símbolo e a razão de ele ainda funcionar em logotipos, tatuagens e capas de livro.",
        "Vale separar o símbolo da moda que o cerca: o desenho é antigo, a explicação que circula hoje quase sempre é recente.",
    ],
    "fc": [
        "O que segue olha para a ideia, para os livros e filmes que já a exploraram e para o ponto em que a especulação encontra a biologia real.",
        "Abaixo, a premissa, as consequências narrativas e o que essa hipótese diz sobre o nosso próprio presente.",
        "O texto assume a regra do gênero: nenhuma extrapolação vale se não puder ser contada como consequência de uma escolha humana.",
    ],
}

SEC1 = {
    "mitologia": ["O que os textos preservaram", "As fontes, lidas de perto", "O núcleo da tradição"],
    "lendas": ["Como a história é contada", "O relato e suas variantes", "O que a lenda descreve"],
    "simbolos": ["De onde o símbolo vem", "A origem material do símbolo", "Camadas de origem"],
    "fc": ["A premissa em jogo", "Como a ficção usa isso", "A hipótese, montada"],
}

SEC2 = {
    "mitologia": ["O que ficou fora das fontes", "Interpretação e desvio", "A leitura por trás do mito"],
    "lendas": ["O que a lenda revela", "Medo, moral e memória", "Por que a história sobreviveu"],
    "simbolos": ["O que o símbolo carrega hoje", "Leitura contemporânea", "Como o símbolo circula"],
    "fc": ["Consequências e limites", "Onde a especulação encosta no real", "O que a hipótese cobra"],
}

CONNECT = {
    "mitologia": [
        "A tradição é mais estranha do que a versão resumida que circula em listas de curiosidades.",
        "Há um detalhe em cada versão que só aparece quando se compara mais de uma fonte.",
        "O que segue vem das fontes primárias, com o cuidado de não transformar lacuna em certeza.",
    ],
    "lendas": [
        "A lenda é contada de forma direta, mas o contexto em que ela nasceu não era nada simples.",
        "Note como o relato mistura precisão burocrática e absoluta falta de prova.",
        "O que impressiona não é o monstro: é a naturalidade com que a comunidade aceitou a explicação.",
    ],
    "simbolos": [
        "O símbolo tem uma história material antes de ter uma história espiritual.",
        "A primeira camada é sempre a mais concreta — e a mais esquecida.",
        "Quem olha o desenho sem conhecer a origem perde justamente o ponto mais interessante.",
    ],
    "fc": [
        "A premissa é simples; o problema é que ela não tem solução limpa.",
        "Toda boa extrapolação começa numa tecnologia plausível e termina numa pergunta moral.",
        "O gênero já testou essa ideia de vários ângulos, e nenhum deles é confortável.",
    ],
}

WOLF = [
    "<h2>O que isso tem a ver com WolfRealm</h2><p>Em <em>WolfRealm — A Origem</em>, o lobo não é ornamento de capa: é o método do protagonista. Kael, arquivista na Megacidade Atlântica Sul de 2147, trabalha comparando versões de registro — exatamente o que se faz ao estudar {t2}. A diferença é que, no romance, a lacuna no arquivo é a pista. <a href=\"./o-simbolo-do-lobo.html\">O simbolismo do lobo</a> na obra nasce dessa operação: farejar o que foi apagado antes de saber o que era.</p>",
    "<h2>Do mito antigo ao arquivo de 2147</h2><p>WolfRealm trata a mitologia como documento, não como decoração. Os Doze Reinos, o primeiro lobo e a Grande Separação funcionam na trama do mesmo jeito que {t2} funciona aqui: como vestígio de uma disputa antiga sobre quem tem direito de contar a história. Se quiser ver essa ponte construída por dentro, comece por <a href=\"./o-primeiro-lobo.html\">o primeiro lobo</a>.</p>",
    "<h2>A ponte com o universo do livro</h2><p>A pergunta que este verbete levanta — o que o lobo guarda que a cultura oficial preferia esquecer — é a mesma que move <em>WolfRealm — A Origem</em>. No romance, o lobo aparece três vezes com sentidos diferentes: animal, símbolo e memória. <a href=\"./o-simbolo-do-lobo.html\">Este artigo</a> explica por que a obra se recusa a escolher uma leitura só.</p>",
    "<h2>Por que o lobo, e não outro animal</h2><p>{t2} reforça um padrão que atravessa culturas: o lobo é o animal que carrega informação entre mundos. Em <em>WolfRealm — A Origem</em> essa função vira estrutura narrativa, e a <a href=\"./o-primeiro-lobo.html\">figura do primeiro lobo</a> é o elo entre a lenda antiga e o arquivo de 2147.</p>",
]

QUOTE = {
    "mitologia": [
        "As fontes não perguntam se o lobo é bom ou mau. Perguntam quem tem fome e quem tem medo.",
        "Onde há lobo no mito, há fronteira. Onde há fronteira, há alguém pagando por ela.",
        "Todo panteão que cria um lobo cria também a pergunta de quem o alimenta.",
    ],
    "lendas": [
        "A lenda nunca diz o que o monstro pensava — só o que a aldeia temia.",
        "Toda história de lobo que ataca criança é também uma história sobre descuido adulto.",
        "O povo que conta a lenda já sabe o final. Conta mesmo assim, para ensinar o começo.",
    ],
    "simbolos": [
        "O símbolo sobrevive porque pode ser lido por quem não acredita nele.",
        "Nenhum símbolo é antigo por inteiro: ele é feito de camadas que não param de crescer.",
        "O lobo no brasão não é ameaça. É aviso: aqui existe alguém que sabe esperar.",
    ],
    "fc": [
        "Toda tecnologia que promete resolver a memória acaba criando um novo tipo de esquecimento.",
        "O futuro do lobo na ficção não depende do animal: depende do que ainda vamos chamar de humano.",
        "Se a máquina responde tudo, a pergunta volta a ser o único trabalho que sobra.",
    ],
}


def slugify(title: str) -> str:
    s = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-zA-Z0-9]+", "-", s).lower().strip("-")
    s = re.sub(r"-{2,}", "-", s)
    if len(s) > 70:
        s = s[:70].rsplit("-", 1)[0]
    return s


def _pick(options, slug: str, salt: str = "") -> str:
    h = hashlib.sha1((slug + salt).encode()).hexdigest()
    return options[int(h[:8], 16) % len(options)]


def T(cat, title, ctx, desc, kws, f1, f2, f3, f4, angle, alt=None):
    """Monta um verbete.

    Quando `alt` é informado, o artigo recebe uma arte própria, guardada em
    assets/img/myth/<slug>-1200.webp, e usa a descrição dada como texto
    alternativo. Sem `alt`, o verbete continua usando as doze artes temáticas.
    """
    return {
        "cat": cat,
        "title": title,
        "ctx": ctx,
        "desc": desc,
        "kws": [k.strip() for k in kws.split(",") if k.strip()],
        "facts": [f1, f2, f3, f4],
        "angle": angle,
        "alt": alt,
    }


def build(entries):
    """Transforma verbetes em artigos completos do formato usado pelo build_blog."""
    out = []
    by_cat = {}
    for e in entries:
        by_cat.setdefault(e["cat"], []).append(slugify(e["title"]))
    pos = {c: {s: i for i, s in enumerate(v)} for c, v in by_cat.items()}

    for idx, e in enumerate(entries):
        cat = e["cat"]
        slug = slugify(e["title"])
        i = pos[cat][slug]
        siblings = by_cat[cat]
        n = len(siblings)
        related = [siblings[(i + 1) % n], siblings[(i + 2) % n], PILLARS[cat]]
        # remove duplicatas preservando a ordem
        seen, rel = set(), []
        for s in related:
            if s != slug and s not in seen:
                seen.add(s)
                rel.append(s)

        own = MYTH / f"{slug}-1200.webp"
        if own.exists():
            img = slug
            alt = e.get("alt") or f"Ilustração do artigo {e['title']}"
        else:
            img = IMAGES[cat][i % len(IMAGES[cat])]
            alt = IMAGE_ALT[img]
        t2 = e["title"].split(":")[0].strip()
        words = len(e["title"].split())
        seo = e["title"] if words <= 9 else " ".join(e["title"].split()[:9])

        body = [
            "<p>" + _pick(INTRO_1[cat], slug, "a").format(t2=t2, ctx=e["ctx"]) + "</p>",
            "<p>" + _pick(INTRO_2[cat], slug, "b") + "</p>",
            f"<h2>{_pick(SEC1[cat], slug, 'c')}</h2>",
            "<p>" + _pick(CONNECT[cat], slug, "d") + "</p>",
            f"<p>{e['facts'][0]}</p>",
            f"<p>{e['facts'][1]}</p>",
            f"<h2>{_pick(SEC2[cat], slug, 'e')}</h2>",
            f"<p>{e['facts'][2]}</p>",
            f"<p>{e['facts'][3]}</p>",
            f"<p><strong>Em resumo:</strong> {e['angle']}</p>",
            f"<blockquote>“{_pick(QUOTE[cat], slug, 'f')}”</blockquote>",
            _pick(WOLF, slug, "g").format(t2=t2),
            f"<p><strong>Onde aparece:</strong> {e['ctx']}.</p>",
        ]

        out.append({
            "slug": slug,
            "title": e["title"],
            "seo_title": seo,
            "desc": e["desc"],
            "category": cat,
            "date": (_IMG_DATE[cat] - timedelta(days=i)).isoformat(),
            "keywords": e["kws"],
            "body": body,
            "related": rel,
            "image": f"myth/{img}",
            "image_alt": alt,
        })
    return out
