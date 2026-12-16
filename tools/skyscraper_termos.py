#!/usr/bin/env python3
"""Skyscrapers de termos isolados: lobisomem e licantropia (>= 9.000 palavras)."""
from __future__ import annotations

from pathlib import Path

_HERE = Path(__file__).resolve().parent


def _load(prefix: str, parts: list[int]) -> list[str]:
    text = "\n\n".join(
        (_HERE / f"{prefix}_parte{i}.txt").read_text(encoding="utf-8")
        for i in parts
    )
    return [b.strip() for b in text.split("\n\n") if b.strip()]


LOBISOMEM_BODY = _load("lobisomem", [1, 2, 3, 4])
LICANTROPIA_BODY = _load("licantropia", [1, 2, 4, 5, 3])

ARTICLES = [
    {
        "slug": "lobisomem",
        "title": "Lobisomem: origem, história, folclore e significado",
        "seo_title": "Lobisomem: origem, história, folclore e significado",
        "desc": "Lobisomem: o que é, origem na Grécia e em Roma, processos judiciais, folclore do Brasil e de Portugal, tradições eslavas e nórdicas, lua cheia, bala de prata, psiquiatria, cinema e significado.",
        "category": "lendas",
        "date": "2026-12-16",
        "keywords": [
            "lobisomem",
            "lobisomem origem",
            "lobisomem história",
            "lobisomem folclore",
            "lobisomem significado",
            "lobisomem lua cheia",
            "lobisomem bala de prata",
            "lobisomem no brasil",
            "lobisomem em portugal",
            "licantropia",
            "sétimo filho",
        ],
        "related": [
            "licantropia",
            "rituais-para-virar-lobisomem",
            "lobisomem-na-ficcao-cientifica",
        ],
        "quick_answer": {
            "q": "O que é lobisomem?",
            "a": "Lobisomem é a criatura do folclore que representa um ser humano que assume a forma ou o comportamento de um lobo. A crença aparece na Grécia e em Roma antigas, nos processos judiciais da Europa moderna e no folclore do Brasil e de Portugal. A lua cheia obrigatória e a bala de prata são invenções modernas, popularizadas pelo cinema.",
        },
        "body": LOBISOMEM_BODY,
        "faq": [
            ["Lobisomem existe?", "Como criatura que se transforma fisicamente em lobo, não há evidência científica. Como crença cultural, sim: está documentado em fontes históricas, folclore e processos judiciais."],
            ["Qual é a origem da palavra lobisomem?", "Vem de lobo + homem, com um i de ligação. O galego diz lobishome, o francês loup-garou e o inglês werewolf, todos com a ideia de homem-lobo."],
            ["Lobisomem vira lobo na lua cheia?", "A lua cheia obrigatória é uma invenção moderna, popularizada pelo filme O Lobisomem, de 1941. O folclore antigo associava a transformação a datas variadas."],
            ["Qual é a diferença entre lobisomem e licantropia?", "Licantropia é o termo erudito para a crença ou para o delírio de se transformar em lobo. Lobisomem é a criatura do folclore. A medicina usa licantropia para descrever um sintoma psiquiátrico raro."],
            ["Como se mata um lobisomem?", "Nas tradições, com prata, ferro, fogo ou ferindo-o para que a ferida apareça no corpo humano. A bala de prata é a versão mais famosa, popularizada pelo cinema."],
            ["O lobisomem é o mesmo que vampiro?", "Não, mas em várias tradições os dois se confundem. Ambos são criaturas noturnas ligadas à morte mal resolvida; o vampiro se alimenta de sangue, o lobisomem de carne ou de medo."],
            ["Onde está o lobo em WolfRealm?", "O lobo é o símbolo central de WolfRealm — A Origem. O livro usa a imagem do lobo para falar de memória, instinto e perguntas apagadas. A leitura é gratuita no navegador."],
            ["Quem é o lobisomem mais famoso da história?", "Peter Stumpp, executado em 1589 na Alemanha, é um dos casos mais documentados. Thiess, o Velho, julgado em 1691–1692 na Livônia, é o mais estranho, porque dizia ser um lobo de Deus."],
        ],
    },
    {
        "slug": "licantropia",
        "title": "Licantropia: o que é, origem, história e significado",
        "seo_title": "Licantropia: o que é, origem, história e significado",
        "desc": "Licantropia: o que é, etimologia, origem na Grécia e em Roma, processos da Europa moderna, folclore, licantropia clínica na psiquiatria, relação com a raiva, literatura, cinema, ficção científica e direito.",
        "category": "lendas",
        "date": "2026-12-16",
        "keywords": [
            "licantropia",
            "licantropia significado",
            "licantropia clínica",
            "licantropia psiquiatria",
            "licantropia origem",
            "licantropia grega",
            "licantropia e lobisomem",
            "licantropia real",
            "lycanthropy",
        ],
        "related": [
            "lobisomem",
            "a-licantropia-na-psiquiatria",
            "licaao-de-arcadia-a-origem-grega-do-lobisomem",
        ],
        "quick_answer": {
            "q": "O que é licantropia?",
            "a": "Licantropia é a crença de que um ser humano pode se transformar em lobo. A palavra vem do grego lykos (lobo) e anthropos (homem). A medicina também usa o termo para um delírio raro em que o paciente acredita ser ou estar se transformando em lobo.",
        },
        "body": LICANTROPIA_BODY,
        "faq": [
            ["O que é licantropia?", "É a crença de que um ser humano pode se transformar em lobo. A medicina também usa o termo para um delírio raro em que o paciente acredita ser ou estar se transformando em lobo."],
            ["Licantropia é real?", "Como crença cultural, sim: está documentada em fontes históricas, folclore e processos judiciais. Como transformação física do corpo, não há evidência científica."],
            ["Qual é a origem da palavra licantropia?", "Vem do grego lykos, lobo, e anthropos, homem. A palavra grega lykanthropia já designava a crença e o comportamento animal."],
            ["Qual é a diferença entre licantropia e lobisomem?", "Licantropia é o termo erudito para a crença ou para o delírio; lobisomem é a criatura do folclore. A medicina usa licantropia para descrever um sintoma psiquiátrico raro."],
            ["Licantropia clínica é uma doença?", "Não é um diagnóstico formal no DSM-5. É um sintoma que pode surgir em esquizofrenia, transtorno delirante, transtorno bipolar, intoxicação por substâncias e lesões cerebrais."],
            ["Licantropia tem relação com a raiva?", "A raiva pode explicar alguns casos individuais de comportamento agressivo e alucinações, mas não explica a crença como um todo. A raiva não causa transformação física em lobo."],
            ["Quantas palavras tem o guia de licantropia?", "O artigo completo tem mais de 9.000 palavras, com seções sobre história, folclore, psiquiatria, literatura, cinema, ficção científica e direito."],
        ],
    },
]
