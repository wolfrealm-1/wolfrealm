#!/usr/bin/env python3
"""Skyscraper: Lobisomem na ficção científica (>= 9.000 palavras)."""
from __future__ import annotations

from pathlib import Path

_HERE = Path(__file__).resolve().parent
_PARTS = [f"lobifc_parte{i}.txt" for i in range(1, 7)]
_TEXT = "\n\n".join((_HERE / name).read_text(encoding="utf-8") for name in _PARTS)
BODY = [block.strip() for block in _TEXT.split("\n\n") if block.strip()]

ARTICLES = [
    {
        "slug": "lobisomem-na-ficcao-cientifica",
        "title": "Lobisomem na ficção científica: origem, ciência, obras e regras",
        "seo_title": "Lobisomem na ficção científica: guia completo, obras e regras",
        "desc": "Guia completo do lobisomem na ficção científica: origem do mito, licantropia como doença e genética, CRISPR, obras do cinema, literatura, animes e games, regras de mundo e a proposta de WolfRealm.",
        "category": "fc",
        "date": "2026-12-16",
        "keywords": [
            "lobisomem na ficcao cientifica",
            "lobisomem ficcao cientifica",
            "licantropia ficcao cientifica",
            "lobisomem cientifico",
            "lobisomem genetica",
            "lobisomem virus",
            "lobisomem criacao de mundo",
            "lobisomem em obras de ficcao",
            "melhores lobisomens da ficcao",
            "lobisomem livros",
            "lobisomem filmes",
            "lobisomem animes",
            "lobisomem jogos",
            "lobisomem rpg",
            "lobisomem wolfrealm",
            "reino dos lobos ficcao cientifica",
            "lobisomem ou vampiro ficcao",
            "lobisomem e o lobo real",
            "como escrever lobisomem",
            "ficcao cientifica com lobos",
        ],
        "related": [
            "reino-dos-lobos",
            "lobisomem-ou-lobo-quem-e-mais-forte",
            "lobisomem-ou-vampiro-quem-e-mais-forte",
            "o-que-e-wolfrealm",
        ],
        "quick_answer": {
            "q": "O que é o lobisomem na ficção científica?",
            "a": "O lobisomem na ficção científica é a versão do mito explicada por causas naturais ou tecnológicas: infecção, herança genética, edição de DNA, radiação ou inteligência artificial. Em vez da maldição e da lua cheia como magia, o gênero procura mecanismos, custos e consequências. O resultado são histórias sobre identidade, contágio, estigma e memória, com obras que vão de O Lobisomem de Paris a Lobisomem: O Apocalipse e WolfRealm — A Origem.",
        },
        "body": BODY,
        "faq": [
            (
                "O lobisomem é ficção científica ou fantasia?",
                "Depende da explicação. Se a transformação tem causa natural, biológica ou tecnológica, é ficção científica. Se depende de maldição, magia ou intervenção divina, é fantasia. Muitas obras misturam os dois gêneros.",
            ),
            (
                "Qual é o primeiro lobisomem da ficção científica?",
                "Não há um único marco. O Lobisomem de Paris (1933), de Guy Endore, é apontado como o primeiro grande romance do gênero, e o cinema dos anos 1930 e 1940 consolidou a imagem popular. A ficção científica de pulp já usava a licantropia como metáfora médica na mesma época.",
            ),
            (
                "Lobisomem pode ser explicado pela ciência?",
                "A transformação física completa não existe na ciência. Existem fenômenos que inspiram o mito, como a raiva, a licantropia clínica (um delírio), a epigenética e a edição genética. A ficção científica usa esses elementos para dar verossimilhança à história.",
            ),
            (
                "Quais são os melhores livros, filmes e jogos de lobisomem?",
                "Entre os livros, O Lobisomem de Paris e séries de fantasia urbana como Mercy Thompson. No cinema, O Homem Lobo (1941), Um Lobisomem Americano em Londres (1981) e Underworld. Nos jogos e RPGs, Lobisomem: O Apocalipse, The Witcher 3 e Skyrim.",
            ),
            (
                "Como criar um lobisomem para uma história de ficção científica?",
                "Defina origem, gatilho, forma, consciência, custo e reação da sociedade. Escolha uma via principal de contágio ou herança, um gatilho coerente, uma forma predominante e um custo real. Mantenha essas regras consistentes do começo ao fim.",
            ),
            (
                "Qual a relação do lobisomem com WolfRealm — A Origem?",
                "Em WolfRealm, o Reino dos Lobos não é um lugar nem uma maldição: é a faculdade de perceber o que foi apagado. O lobo aparece como símbolo de memória, arquivo e investigação, uma abordagem que mistura ficção científica, fantasia e mistério.",
            ),
        ],
    }
]
