#!/usr/bin/env python3
"""Skyscrapers de SEO (>= 9.000 palavras) e ajustes de CTR para o GSC.

Três guias longos, montados a partir de blocos de texto em tools/seo_*.txt:
- lobo-significado-etimologia-simbolismo
- licaao-apolo-liceu-zeus-liceu-mitologia-grega
- lobos-mitologia-nordica-gleipnir-garmr-managarmr

Também define CTR_FIXES, que melhora título e descrição de páginas que já
aparecem no Search Console (impressões sem cliques).
"""
from __future__ import annotations

from pathlib import Path

_HERE = Path(__file__).resolve().parent


def _load(prefix: str, parts: list[int]) -> list[str]:
    text = "\n\n".join(
        (_HERE / f"{prefix}_parte{i}.txt").read_text(encoding="utf-8")
        for i in parts
    )
    return [b.strip() for b in text.split("\n\n") if b.strip()]


LOBO_BODY = _load("seo_lobo", [1, 2, 3])
GREGA_BODY = _load("seo_grega", [1, 2, 3, 4])
NORDICA_BODY = _load("seo_nordica", [1, 2, 3, 4, 5])

ARTICLES = [
    {
        "slug": "lobo-significado-etimologia-simbolismo",
        "title": "Lobo: significado, etimologia e simbologia",
        "seo_title": "Lobo: significado, etimologia (lupus) e simbologia",
        "desc": "O que significa o lobo: lobo em latim (lupus), etimologia, lobo cinzento, animal de poder, deus lobo, xamanismo, mitos e sonhos. Guia completo e direto.",
        "category": "simbolos",
        "date": "2026-12-15",
        "keywords": [
            "lobo significado",
            "lobo em latim",
            "significado de lobo",
            "o que significa lobo",
            "lobo cinzento significado",
            "animal de poder lobo",
            "deus lobo",
            "lobo mitologia",
            "xamanismo lobo",
            "lupus etimologia",
            "lobo simbolismo",
            "lobo cinzento",
        ],
        "related": [
            "a-etimologia-de-lobo-e-lupus",
            "o-simbolo-do-lobo",
            "o-lobo-como-animal-de-poder",
        ],
        "body": LOBO_BODY,
        "faq": [
            ("O que significa o lobo?", "Depende do contexto: na natureza é um canídeo social; na mitologia pode ser protetor, predador, ancestral ou ameaça; em sonhos costuma representar instinto, força ou solidão. Não existe um significado único."),
            ("Como se diz lobo em latim?", "Lupus. O acusativo lupum deu o português lobo. A fêmea é lupa, e o adjetivo é lupinus (lupino)."),
            ("Por que o lobo simboliza a família?", "Porque vive em alcateia, que na verdade é uma família: um casal reprodutor, os filhotes e filhos de ninhadas anteriores. Caça em grupo e cuida dos filhotes."),
            ("O que significa ver um lobo cinzento?", "Pode representar força, liberdade, intuição ou solidão, conforme o contexto. Na natureza, o lobo-cinzento é a espécie Canis lupus."),
            ("Qual é a diferença entre lobo e lobisomem?", "O lobo é um animal real. O lobisomem é uma criatura do folclore: um ser humano que se transforma em lobo ou age como lobo."),
            ("Lobo é animal de poder?", "A expressão vem de tradições indígenas da América do Norte e da espiritualidade contemporânea. O lobo costuma ser associado a instinto, lealdade e comunicação."),
        ],
    },
    {
        "slug": "licaao-apolo-liceu-zeus-liceu-mitologia-grega",
        "title": "Licaão, Apolo Liceu e Zeus Liceu: o lobo na mitologia grega",
        "seo_title": "Licaão, Apolo Liceu e Zeus Liceu: o lobo na mitologia grega",
        "desc": "Guia completo do lobo na Grécia antiga: Licaão de Arcádia, o monte Licaion, o ritual de Zeus Liceu, Apolo Liceu (Lykeios), Linceu, Roma, Lupercália e licantropia.",
        "category": "mitologia",
        "date": "2026-12-15",
        "keywords": [
            "licaão",
            "licaao",
            "licaon",
            "licaão mitologia grega",
            "licaão de arcádia",
            "licaonte",
            "apolo liceu",
            "apolo lício",
            "apolo lykeios",
            "lykeios significado",
            "zeus liceu",
            "monte licaion",
            "linceu mitologia grega",
            "licantropia",
            "lobo mitologia grega",
            "lupanário",
        ],
        "related": [
            "licaao-de-arcadia-a-origem-grega-do-lobisomem",
            "apolo-liceu-o-deus-que-tambem-era-chamado-de-lobo",
            "zeus-liceu-o-deus-do-monte-onde-o-lobo-era-sagrado",
        ],
        "body": GREGA_BODY,
        "faq": [
            ("Quem foi Licaão?", "Rei da Arcádia que serviu carne humana a Zeus e foi transformado em lobo. As versões variam: Pausânias fala de um sacrifício de criança, Ovídio fala de um banquete para testar o deus."),
            ("O que era o ritual de Zeus Liceu?", "Um sacrifício no monte Licaion, na Arcádia, ligado ao consumo de carne humana. Segundo Pausânias, quem provava a carne virava lobo por nove anos se se abstivesse de carne humana."),
            ("Apolo Liceu é o mesmo que Apolo Lício?", "As duas formas traduzem epítetos parecidos: Lykeios (Liceu) e Lycius (Lício). Podem indicar relação com o lobo, com a luz ou com o lugar. O santuário ateniense de Apolo Lykeios deu nome ao Liceu de Aristóteles."),
            ("Linceu é um lobo?", "Não. Linceu é um herói grego de nome parecido, ligado ao lince e à visão aguda: o argonauta irmão de Idas e o marido de Hipermnestra."),
            ("O que é licantropia?", "Do grego lykos (lobo) + anthropos (homem): transformação de humano em lobo. Na medicina, designa um delírio raro em que a pessoa acredita se transformar em lobo."),
            ("Onde ficava o monte Licaion?", "Na Arcádia, no Peloponeso, perto de Megalópolis. O santuário de Zeus Liceu ficava no cume, com um grande altar de cinzas."),
        ],
    },
    {
        "slug": "lobos-mitologia-nordica-gleipnir-garmr-managarmr",
        "title": "Lobos da mitologia nórdica: Gleipnir, Garmr, Managarmr e Hati",
        "seo_title": "Lobos da mitologia nórdica: Gleipnir, Garmr, Managarmr",
        "desc": "Gleipnir explicação e significado, Fenrir, Garmr, Managarmr, Hati e Sköll, Geri e Freki, Ragnarök e os lobos da mitologia nórdica em um guia completo com fontes.",
        "category": "mitologia",
        "date": "2026-12-15",
        "keywords": [
            "gleipnir",
            "gleipnir explicação",
            "gleipnir significado",
            "garmr",
            "garmr mitologia",
            "managarmr",
            "managarmr mitologia",
            "magnarok",
            "hati",
            "skoll",
            "fenrir",
            "lobos mitologia nordica",
            "lobo mitologia",
            "ragnarok",
            "geri e freki",
            "lobo cinzento lenda",
        ],
        "related": [
            "fenrir-o-lobo-que-quebra-correntes",
            "gleipnir-a-corrente-feita-de-coisas-que-nao-existem",
            "garmr-o-cao-lobo-que-guarda-o-reino-de-hel",
        ],
        "body": NORDICA_BODY,
        "faq": [
            ("O que é Gleipnir?", "É a corrente mágica que prende Fenrir. Os anões a fizeram com seis coisas que não existem: som do passo do gato, barba de mulher, raízes de montanha, nervos de urso, sopro de peixe e saliva de pássaro."),
            ("Como Gleipnir prendeu Fenrir?", "Os deuses desafiaram Fenrir a testar a fita. O lobo só aceitou se Týr pusesse a mão em sua boca. Quando viu que estava preso, mordeu e cortou a mão do deus."),
            ("Quem é Garmr?", "É o cão-lobo que guarda a caverna Gnipahellir, no caminho para o reino de Hel. Seu uivo anuncia o Ragnarök."),
            ("Quem é Managarmr?", "É o cão da lua, filho de Fenrir. No Ragnarök devora a lua, e o céu fica vermelho de sangue."),
            ("Hati e Sköll são filhos de Fenrir?", "Segundo Snorri, sim: Sköll persegue o sol e Hati persegue a lua. No Grímnismál, Hati é filho de Hróðvitnir e persegue a lua."),
            ("O que significa magnarok?", "É uma grafia popular confundida com Ragnarök, o fim do mundo nórdico. Não é um termo antigo padronizado."),
        ],
    },
]

# Ajustes de título/descrição para páginas com impressões no Search Console.
# Chaves = slug; valores = campos que substituem os do artigo.
CTR_FIXES = {
    "a-etimologia-de-lobo-e-lupus": {
        "seo_title": "Lobo em latim: etimologia de lobo e lupus (lupus, lupa, lupino)",
        "desc": "Lobo em latim é lupus. Veja a origem da palavra, a raiz indo-europeia, o que significa lupa, lupino, lupanar e lúpus, e como lupus virou lobo em português.",
    },
    "apolo-liceu-o-deus-que-tambem-era-chamado-de-lobo": {
        "seo_title": "Apolo Liceu (Lykeios): o deus grego chamado de lobo",
        "desc": "Apolo Liceu era o epíteto de Apolo ligado ao lobo e ao Liceu de Atenas. Entenda o que significa Lykeios, por que Apolo era chamado de lobo e qual a relação com Zeus Liceu.",
    },
    "licaao-de-arcadia-a-origem-grega-do-lobisomem": {
        "seo_title": "Licaão de Arcádia: a origem grega do lobisomem",
        "desc": "Licaão (Licaon) era o rei da Arcádia que serviu carne humana a Zeus e foi transformado em lobo. Conheça o mito, as fontes e a origem da licantropia.",
    },
    "zeus-liceu-o-deus-do-monte-onde-o-lobo-era-sagrado": {
        "seo_title": "Zeus Liceu: o deus do monte Licaion e o ritual do lobo",
        "desc": "Zeus Liceu era adorado no monte Licaion, na Arcádia, com um ritual que envolvia carne humana e a transformação em lobo. Entenda o mito, o culto e as fontes.",
    },
    "gleipnir-a-corrente-feita-de-coisas-que-nao-existem": {
        "seo_title": "Gleipnir: a corrente de Fenrir feita de coisas que não existem",
        "desc": "Gleipnir é a corrente mágica que prende Fenrir na mitologia nórdica. Veja os seis ingredientes, como Týr perdeu a mão e o que a fita simboliza.",
    },
    "garmr-o-cao-lobo-que-guarda-o-reino-de-hel": {
        "seo_title": "Garmr: o cão-lobo que guarda o reino de Hel (mitologia nórdica)",
        "desc": "Garmr é o cão-lobo que uiva em Gnipahellir antes do Ragnarök. Conheça as fontes, a diferença em relação a Fenrir e a comparação com Cérbero.",
    },
    "managarmr-e-o-ragnarok-os-lobos-do-fim-do-mundo": {
        "seo_title": "Mánagarmr: o lobo que devora a lua no Ragnarök",
        "desc": "Mánagarmr é o cão da lua, filho de Fenrir, que a devora no fim do mundo. Entenda a relação com Hati, Sköll e o Ragnarök nas fontes nórdicas.",
    },
    "bozkurt-o-lobo-cinzento-do-mundo-turco": {
        "seo_title": "Bozkurt: o Lobo Cinzento e a origem mítica dos turcos",
        "desc": "Bozkurt significa lobo cinzento e é o ancestral mítico dos povos turcos. Conheça as lendas de Asena e Ergenekon, o simbolismo e o uso político do mito.",
    },
    "o-simbolo-do-lobo": {
        "seo_title": "Símbolo do lobo: significado em mitos, sonhos e culturas",
        "desc": "O que o lobo simboliza: força, lealdade, liberdade, perigo e instinto. Veja os significados em mitos, sonhos, heráldica, tarô e no universo de WolfRealm.",
    },
    "o-lobo-como-animal-de-poder": {
        "seo_title": "Lobo como animal de poder: significado e simbolismo",
        "desc": "Lobo como animal de poder representa instinto, lealdade, família e comunicação. Entenda a origem da expressão, o que é histórico e o que é leitura moderna.",
    },
    "o-lobo-nos-proverbios-e-expressoes-brasileiros": {
        "seo_title": "Lobo nos provérbios e expressões brasileiros: significados",
        "desc": "Expressões com lobo no português do Brasil: lobo em pele de cordeiro, lobo solitário, lobo do mar e mais. Veja origem e significado de cada uma.",
    },
    "livros-para-quem-gosta-de-matrix": {
        "seo_title": "Livros para quem gosta de Matrix: ficção científica e filosofia",
        "desc": "Gostou de Matrix? Veja livros de ficção científica e filosofia sobre realidade simulada, consciência e liberdade, incluindo WolfRealm — A Origem, leitura grátis.",
    },
    "o-que-e-wolfrealm": {
        "seo_title": "O que é WolfRealm: guia completo do universo e do livro",
        "desc": "WolfRealm — A Origem é um romance de ficção científica e fantasia criado por LUXORION. Entenda o universo, as Doze Coroas, os personagens e onde ler grátis.",
    },
    "romulo-e-remo-os-gemeos-criados-pela-loba": {
        "seo_title": "Rômulo e Remo: o mito da loba e a fundação de Roma",
        "desc": "Rômulo e Remo foram amamentados pela loba capitolina e fundaram Roma. Conheça as fontes da lenda, a loba, o fratricídio e o que é histórico.",
    },
}


def apply_ctr_fixes(articles: list[dict]) -> list[dict]:
    """Aplica CTR_FIXES aos artigos existentes, sem tocar no corpo."""
    for a in articles:
        fix = CTR_FIXES.get(a["slug"])
        if fix:
            a.update(fix)
    return articles
