#!/usr/bin/env python3
"""Skyscraper: Reino dos Lobos (>= 9.000 palavras).

O corpo do artigo é longo e fica dividido em partes de texto em
`tools/reino_parteN.txt`. Este módulo monta a lista de blocos HTML que o
build_blog consome.
"""
from __future__ import annotations

import re
from pathlib import Path

_HERE = Path(__file__).resolve().parent
_PARTS = [f"reino_parte{i}.txt" for i in range(1, 7)]
_TEXT = "\n\n".join((_HERE / name).read_text(encoding="utf-8") for name in _PARTS)
_TEXT = _TEXT.replace(
    '<a href="./okami-o-lobo-sagrado-do-japao.html">Ōkami: o lobo sagrado do Japão</a>',
    '<a href="./lobo-na-mitologia-japonesa.html">o lobo sagrado do Japão</a>',
)
BODY = [block.strip() for block in _TEXT.split("\n\n") if block.strip()]

ARTICLES = [
    {
        "slug": "reino-dos-lobos",
        "title": "Reino dos Lobos: o que é, origem, significado e mistérios",
        "seo_title": "Reino dos Lobos: o que é, origem e significado em WolfRealm",
        "desc": "Reino dos Lobos é o núcleo simbólico de WolfRealm — A Origem, romance de LUXORION. Entenda o que é, a origem do nome, os Doze Reinos, o primeiro lobo, a mitologia dos lobos e como ler o livro.",
        "category": "universo",
        "date": "2026-12-16",
        "keywords": [
            "reino dos lobos",
            "reino dos lobos livro",
            "reino dos lobos wolfrealm",
            "wolfrealm reino dos lobos",
            "o que é o reino dos lobos",
            "reino dos lobos significado",
            "reino dos lobos luxorion",
            "wolfrealm a origem",
            "reino dos lobos mitologia",
            "primeiro lobo",
            "doze reinos wolfrealm",
            "doze coroas wolfrealm",
            "reino dos lobos ou wolfrealm",
            "livro reino dos lobos",
            "realsociety",
        ],
        "related": [
            "o-que-e-wolfrealm",
            "o-primeiro-lobo",
            "os-doze-reinos",
            "o-lobisomem-ou-lobo-quem-e-mais-forte",
        ],
        "quick_answer": {
            "q": "O que é o Reino dos Lobos?",
            "a": "O Reino dos Lobos é o núcleo simbólico de WolfRealm — A Origem, romance de ficção científica e fantasia de LUXORION publicado pela Realsociety. Não é um lugar físico: é a forma de olhar que fareja o que foi apagado. O termo aparece no prólogo O Chamado do Reino dos Lobos e atravessa os Doze Reinos, as Doze Coroas e o enigma dos nove fragmentos.",
        },
        "body": BODY,
        "faq": [
            (
                "O que é o Reino dos Lobos?",
                "É o nome simbólico do núcleo de WolfRealm — A Origem: a faculdade de perceber o que foi esquecido ou apagado. Não é um lugar físico; é uma forma de olhar. O termo aparece no prólogo e ao longo de todo o livro.",
            ),
            (
                "O Reino dos Lobos é um livro?",
                "Não como título separado. O livro se chama WolfRealm — A Origem, de LUXORION, publicado pela Realsociety. “Reino dos Lobos” é a expressão simbólica associada ao universo do livro.",
            ),
            (
                "Quem é o rei do Reino dos Lobos?",
                "Não existe um rei único. O Reino dos Lobos é uma poliarquia simbólica: doze coroas em tensão, seis primordiais e seis caçadoras, e o equilíbrio entre elas importa mais do que a vitória de uma só.",
            ),
            (
                "O Reino dos Lobos é a mesma coisa que os Doze Reinos?",
                "Não. O Reino dos Lobos é o plano simbólico maior, a competência de perceber o apagado. Os Doze Reinos são a estrutura mítica que se desdobra dentro desse plano.",
            ),
            (
                "Onde ler WolfRealm — A Origem?",
                "No endereço realsociety.dev.br/livro.html. O texto integral está aberto no navegador, sem cadastro e sem aplicativo: prólogo, quinze capítulos, nove fragmentos e epílogo.",
            ),
            (
                "Qual a diferença entre WolfRealm e Reino dos Lobos?",
                "WolfRealm é o nome do universo e do título da obra. Reino dos Lobos é a imagem que o livro usa para nomear o seu núcleo simbólico. Não são dois livros diferentes.",
            ),
        ],
    }
]
