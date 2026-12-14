#!/usr/bin/env python3
"""Skyscraper: rituais para virar lobisomem.

O corpo do artigo é longo (mais de 25 mil palavras) e fica dividido em partes
de texto em `tools/rituais_parteN.txt`, uma por seção. Este módulo monta a
lista de blocos HTML que o build_blog consome.
"""
from __future__ import annotations

from pathlib import Path

_HERE = Path(__file__).resolve().parent
# Ordem editorial: história (1–8), análise (10 e 10b), fecho e aparato (9).
_PARTS = [f"rituais_parte{i}.txt" for i in range(1, 9)] + [
    "rituais_parte10.txt",
    "rituais_parte10b.txt",
    "rituais_parte9.txt",
]
_TEXT = "\n\n".join((_HERE / name).read_text(encoding="utf-8") for name in _PARTS)
BODY = [block.strip() for block in _TEXT.split("\n\n") if block.strip()]

ARTICLES = [
    {
        "slug": "rituais-para-virar-lobisomem",
        "title": "Rituais para virar lobisomem: o guia completo",
        "seo_title": "Rituais para virar lobisomem: como a transformação era feita",
        "desc": "O guia mais completo em português sobre os rituais de licantropia: o cinto, a pele, o unguento, a água da pegada, a encruzilhada, o sétimo filho e o pacto, com fontes, passo a passo, símbolos e imagens.",
        "category": "lendas",
        "date": "2026-12-14",
        "keywords": [
            "rituais para virar lobisomem",
            "como virar lobisomem",
            "ritual lobisomem",
            "licantropia",
            "lobisomem",
            "cinto de lobo",
            "pele de lobo",
            "unguento de bruxa",
            "sétimo filho",
            "thiess o velho",
            "peter stumpp",
            "símbolos do lobisomem",
        ],
        "related": [
            "o-caso-thiess-o-lobisomem-que-dizia-ser-um-cao-de-deus",
            "sigmund-e-sinfjotli-as-peles-de-lobo-que-nao-saiam",
            "o-setimo-filho-a-lenda-do-lobisomem-no-brasil",
            "agua-corrente-por-que-o-lobisomem-nao-atravessa-o-rio",
            "o-nome-cristao-e-os-tres-golpes-o-ritual-de-desencantamento",
        ],
        "image": "myth/rituais-para-virar-lobisomem",
        "image_alt": "Ilustração de um ritual noturno de transformação, com lobo, círculo de sal, cinto de couro e luas",
        "body": BODY,
        "faq": [
            [
                "Existe um ritual real para virar lobisomem?",
                "Existem rituais documentados em fontes históricas, mas nenhum deles produz uma transformação física. O que as fontes registram são práticas religiosas, confissões obtidas em processos judiciais e crenças populares: vestir uma pele, apertar um cinto, beber uma poção, rolar em uma encruzilhada, jejuar, entrar em transe. A crença era real para quem a vivia; a metamorfose do corpo não acontece.",
            ],
            [
                "Qual é o ritual mais antigo que se conhece?",
                "O caso do monte Licaion, na Arcádia, descrito por Pausânias no século II d.C. e mencionado por Platão no século IV a.C. Segundo a tradição, quem provava a carne humana misturada às dos animais sacrificados a Zeus Liceu se transformava em lobo por nove anos. A arqueologia encontrou ali um grande altar de cinzas, mas não achou ossos humanos.",
            ],
            [
                "Como funcionava o cinto de lobo?",
                "O cinto é o objeto mais citado nos processos alemães. Peter Stumpp, executado em 1589, disse que recebeu do diabo um cinto que o transformava em lobo quando o vestia; ao tirá-lo, voltava a ser homem. Na <em>Saga dos Volsungos</em>, a transformação vem de uma pele que adere ao corpo e não sai até o décimo dia. O objeto é a chave: com ele, lobo; sem ele, homem.",
            ],
            [
                "O que era o unguento das bruxas?",
                "Era uma pomada de gordura animal com plantas alucinógenas, como beladona, meimendro, estramônio e mandrágora. Aplicada na pele, produzia delírio, taquicardia e sensação de voo. A pessoa acreditava voar ao sabbath ou se transformar. As plantas são muito tóxicas e podem matar: a receita é um documento histórico, não uma instrução.",
            ],
            [
                "Quem era Thiess, o Velho?",
                "Um camponês de Kaltenbrunn, na Livônia, julgado em 1691–1692 aos oitenta anos. Ele confessou ser um lobisomem, mas um lobo de Deus: três vezes por ano, vestindo uma pele, descia ao inferno com outros lobos para lutar contra as bruxas e recuperar o grão roubado. Foi condenado por superstição, levou vinte chibatadas e foi expulso da região.",
            ],
            [
                "Por que o sétimo filho vira lobisomem?",
                "É a versão ibérica e latino-americana da crença. O sétimo filho homem, ou o sétimo filho de sete filhos, nasce marcado pelo número: é o excedente da série, o que não caberia na herança familiar. O batismo, com um padrinho especial, é o principal remédio. Na Argentina, uma lei de 1974 fez do presidente o padrinho de todos os sétimos filhos homens.",
            ],
            [
                "Como se curava um lobisomem?",
                "Os ritos de cura variam, mas seguem a mesma estrutura: reconhecer, ferir, nomear, rezar, purificar e reintegrar. O método mais comum é ferir o lobo com uma faca ou um pau, para que o sangue apareça e a ferida se revele no corpo humano. Depois, o curador chama o lobisomem pelo nome de batismo e faz uma bênção com sal e água.",
            ],
            [
                "A lua cheia e a bala de prata são tradição antiga?",
                "Em grande parte, não. A lua cheia obrigatória, a bala de prata e a transmissão por mordida foram popularizadas pela literatura e pelo cinema dos séculos XIX e XX, sobretudo pelo filme <em>O Lobisomem</em>, de 1941. Nas fontes antigas, as datas são variadas (Santa Lúcia, Pentecostes, São João) e as armas incluem ferro, fogo, água e estaca.",
            ],
            [
                "Os símbolos do artigo são autênticos?",
                "As pranchas são reconstruções gráficas feitas para o site, baseadas em símbolos descritos nas fontes: pegada, pele, cinto, dente, lua, água, pentagrama, estrela de sete pontas, olho, roda, gancho de lobo e nome. Não existe um símbolo universal do lobisomem. Cada símbolo pertence a uma tradição diferente e foi reunido aqui com essa ressalva.",
            ],
            [
                "É perigoso tentar esses rituais?",
                "Sim. Vários procedimentos usam plantas venenosas, ferimentos, privação de sono e exposição ao frio. Há risco de envenenamento, infecção, crises psiquiátricas e morte. Além disso, algumas práticas são crime, como profanar cemitérios ou usar partes de animais protegidos. O artigo é histórico: leia, estude, mas não tente reproduzir.",
            ],
        ],
    }
]
