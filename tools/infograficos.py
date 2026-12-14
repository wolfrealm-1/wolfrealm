#!/usr/bin/env python3
"""Gera os infográficos (SVG) dos artigos de referência do blog.

Os infográficos são desenhados em código, sem serviço externo: ficam em
`site/assets/img/myth/` e são referenciados no corpo do artigo como
`<figure class="b-figure">`. Como o SVG é vetorial, o mesmo arquivo serve para
o card de 1200 px e para a leitura no celular.

Uso:  python3 tools/infograficos.py
"""
from __future__ import annotations

import os
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "site" / "assets" / "img" / "myth"

W, H = 1200, 675
INK = "#0e0c09"
PANEL = "#171410"
PAPER = "#f4efe6"
MUT = "#a79c86"
DIM = "#6f6857"
GOLD = "#c9a227"
GOLD_SOFT = "#e2c25c"
RUST = "#a8582f"
LINE = "#332e25"
SANS = "'Inter Tight', -apple-system, 'Helvetica Neue', Arial, sans-serif"
SERIF = "'Bodoni Moda', Georgia, 'Times New Roman', serif"


def esc(t: str) -> str:
    return (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))


def text(x, y, s, size=18, fill=PAPER, anchor="start", font=SANS, weight=400,
         spacing=0, opacity=1.0) -> str:
    return (
        f'<text x="{x:.0f}" y="{y:.0f}" font-family="{font}" font-size="{size}" '
        f'fill="{fill}" fill-opacity="{opacity}" text-anchor="{anchor}" '
        f'font-weight="{weight}" letter-spacing="{spacing}">{esc(s)}</text>'
    )


def lines(x, y, rows, size=16, fill=MUT, anchor="start", leading=None,
          font=SANS, weight=400) -> str:
    lead = leading or size * 1.45
    out = []
    for i, row in enumerate(rows):
        out.append(text(x, y + i * lead, row, size, fill, anchor, font, weight))
    return "".join(out)


def rect(x, y, w, h, fill=PANEL, stroke=LINE, r=10, sw=1.2, opacity=1.0) -> str:
    return (f'<rect x="{x:.0f}" y="{y:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{r}" '
            f'fill="{fill}" fill-opacity="{opacity}" stroke="{stroke}" stroke-width="{sw}"/>')


def line(x1, y1, x2, y2, stroke=LINE, sw=1.4, dash=None) -> str:
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" '
            f'stroke="{stroke}" stroke-width="{sw}"{d}/>')


def dot(x, y, r=7, fill=GOLD) -> str:
    return f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{fill}"/>'


def frame(title, kicker, note=None) -> list[str]:
    """Fundo, moldura e cabeçalho comuns a todos os infográficos."""
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
        f'<rect width="{W}" height="{H}" fill="{INK}"/>',
        rect(28, 24, W - 56, H - 48, fill="#100d0a", stroke=LINE, r=4, sw=1),
        f'<line x1="28" y1="132" x2="{W - 28}" y2="132" stroke="{LINE}" stroke-width="1"/>',
        text(60, 82, kicker.upper(), 13, GOLD, spacing=3.2, weight=600),
        text(60, 116, title, 34, PAPER, font=SERIF),
    ]
    if note:
        out.append(text(W - 60, 116, note, 14, DIM, anchor="end"))
    return out


def footer(out, label):
    out.append(text(60, H - 46, label, 12, DIM, spacing=1.6))
    out.append(text(W - 60, H - 46, "realsociety.dev.br", 12, DIM, anchor="end", spacing=1.6))
    out.append("</svg>")


def timeline(title, kicker, items, note=None, axis_y=348) -> str:
    """Linha do tempo: cada item vira (rótulo, [linhas de apoio])."""
    out = frame(title, kicker, note)
    x0, x1 = 96, W - 96
    out.append(line(x0 - 20, axis_y, x1 + 20, axis_y, GOLD, 1.6))
    step = (x1 - x0) / max(1, len(items) - 1)
    for i, (label, rows) in enumerate(items):
        x = x0 + i * step
        up = i % 2 == 0
        out.append(dot(x, axis_y, 6.5, GOLD))
        out.append(line(x, axis_y + (-16 if up else 16), x, axis_y + (-42 if up else 42), GOLD, 1.2))
        if up:
            out.append(text(x, axis_y - 164, label, 17, GOLD_SOFT, anchor="middle", weight=600))
            out.append(lines(x, axis_y - 138, rows, 14.5, MUT, anchor="middle"))
        else:
            out.append(text(x, axis_y + 168, label, 17, GOLD_SOFT, anchor="middle", weight=600))
            out.append(lines(x, axis_y + 194, rows, 14.5, MUT, anchor="middle"))
    footer(out, "Infográfico · WolfRealm — A Origem")
    return "".join(out)


def genealogy(title, kicker, parents, children, side=None, note=None) -> str:
    """Árvore genealógica de dois pais para vários filhos."""
    out = frame(title, kicker, note)
    py = 196
    pw = 250
    gap = 90
    total = len(parents) * pw + (len(parents) - 1) * gap
    px = (W - total) / 2
    centers = []
    for i, (name, sub) in enumerate(parents):
        x = px + i * (pw + gap)
        centers.append(x + pw / 2)
        out.append(rect(x, py, pw, 84, PANEL))
        out.append(text(x + pw / 2, py + 34, name, 19, PAPER, anchor="middle", weight=600))
        out.append(text(x + pw / 2, py + 60, sub, 13.5, MUT, anchor="middle"))
    mid = (centers[0] + centers[-1]) / 2
    for cx in centers:
        out.append(line(cx, py + 84, cx, py + 112, LINE, 1.3))
    out.append(line(centers[0], py + 112, centers[-1], py + 112, GOLD, 1.6))
    out.append(line(mid, py + 112, mid, py + 146, GOLD, 1.6))
    out.append(dot(mid, py + 146, 5, GOLD))

    cy = 300
    n = len(children)
    cw = 232
    cgap = 36
    ctot = n * cw + (n - 1) * cgap
    cx0 = (W - ctot) / 2
    out.append(line(cx0 + cw / 2, cy - 24, cx0 + ctot - cw / 2, cy - 24, GOLD, 1.6))
    for i, (name, sub, rows, hot) in enumerate(children):
        x = cx0 + i * (cw + cgap)
        out.append(line(x + cw / 2, cy - 24, x + cw / 2, cy, GOLD, 1.4))
        out.append(rect(x, cy, cw, 168, "#1c1710" if hot else PANEL, GOLD if hot else LINE, 8, 1.6 if hot else 1.2))
        out.append(text(x + cw / 2, cy + 32, name, 17, GOLD_SOFT if hot else PAPER, anchor="middle", weight=600))
        out.append(text(x + cw / 2, cy + 56, sub, 12.5, MUT, anchor="middle"))
        out.append(lines(x + 18, cy + 88, rows, 13.5, MUT))
    if side:
        out.append(rect(W - 300, H - 176, 240, 96, "#14100c", LINE, 8))
        out.append(lines(W - 282, H - 144, side, 13, DIM))
    footer(out, "Infográfico · WolfRealm — A Origem")
    return "".join(out)


def flow(title, kicker, steps, note=None, note_title=None) -> str:
    """Fluxograma horizontal de um ritual/processo."""
    out = frame(title, kicker, None)
    n = len(steps)
    bw = (W - 120 - (n - 1) * 26) / n
    y = 210
    for i, (label, rows) in enumerate(steps):
        x = 60 + i * (bw + 26)
        out.append(rect(x, y, bw, 206, PANEL, GOLD if i == 0 else LINE, 8))
        out.append(text(x + 20, y + 34, f"{i + 1:02d}", 12, GOLD, spacing=2, weight=600))
        out.append(text(x + 20, y + 68, label, 16, PAPER, weight=600))
        out.append(lines(x + 20, y + 104, rows, 13.5, MUT))
        if i < n - 1:
            ax = x + bw + 6
            out.append(line(ax, y + 103, ax + 14, y + 103, GOLD, 1.8))
            out.append(f'<path d="M{ax + 14:.0f} {y + 98} l8 5 l-8 5 z" fill="{GOLD}"/>')
    if note_title:
        out.append(rect(60, H - 158, W - 120, 74, "#14100c", LINE, 8))
        out.append(text(80, H - 126, note_title, 13, GOLD, spacing=1.6, weight=600))
        out.append(text(80, H - 102, note or "", 14, MUT))
    footer(out, "Infográfico · WolfRealm — A Origem")
    return "".join(out)


def bars(title, kicker, rows, note=None, caption=None) -> str:
    """Comparação de grandezas (uma barra por linha)."""
    out = frame(title, kicker, note)
    x0, x1 = 300, W - 120
    top = 210
    step = 58
    maximum = max(v for _, v, _ in rows) or 1
    for i, (label, value, sub) in enumerate(rows):
        y = top + i * step
        out.append(text(x0 - 24, y + 20, label, 15.5, PAPER, anchor="end"))
        w = (x1 - x0) * (value / maximum)
        out.append(rect(x0, y, x1 - x0, 22, "#14110d", LINE, 4))
        out.append(rect(x0, y, w, 22, GOLD, GOLD, 4))
        out.append(text(x0 + w + 14, y + 17, sub, 13.5, MUT))
    if caption:
        out.append(text(60, H - 96, caption, 14, DIM))
    footer(out, "Infográfico · WolfRealm — A Origem")
    return "".join(out)


def build() -> list[Path]:
    OUT.mkdir(parents=True, exist_ok=True)
    made = []

    def save(name, svg):
        path = OUT / name
        path.write_text(svg, encoding="utf-8")
        made.append(path)

    save("fenrir-genealogia.svg", genealogy(
        "A linhagem de Loki",
        "Quem gera o lobo do fim do mundo",
        [("Loki", "ás, filho de Fárbauti"), ("Angrboða", "giganta de Járnviðr")],
        [
            ("Fenrir", "o lobo", ["Criado em Ásgarðr.", "Preso com Gleipnir.", "Mata Óðinn no Ragnarök."], True),
            ("Jörmungandr", "a serpente", ["Circunda a terra.", "Luta com Þórr.", "Morre no fim do mundo."], False),
            ("Hel", "a soberana", ["Governa o reino dos mortos.", "Metade viva, metade morta.", "Recebe os que não morrem em combate."], False),
        ],
        side=["Outros filhos de Loki:", "Sleipnir, com Svaðilfari.", "Nari e Váli, com Sigyn."],
        note="Fontes: Gylfaginning 25 e 34; Völuspá 40",
    ))

    save("fenrir-fontes.svg", timeline(
        "Do verso ao manuscrito",
        "Como a lenda de Fenrir chegou até nós",
        [
            ("séc. IX–X", ["Kennings escáldicos", "aludem ao lobo preso"]),
            ("séc. X–XI", ["Pedras figurativas", "Ilha de Man, Suécia"]),
            ("c. 1000", ["Conversão da Islândia", "fim do culto público"]),
            ("c. 1220–30", ["Snorra Edda", "Gylfaginning 34"]),
            ("c. 1270", ["Codex Regius", "Völuspá e Grímnismál"]),
            ("c. 1300", ["Codex Upsaliensis", "versão abreviada"]),
        ],
        note="Datas aproximadas de composição e de cópia",
    ))

    save("lupa-cronologia.svg", timeline(
        "Seis camadas de uma loba",
        "A loba de Roma entre o mito e o museu",
        [
            ("753 a.C.", ["Data tradicional", "da fundação"]),
            ("séc. IV–III a.C.", ["Lupercal e culto", "no Palatino"]),
            ("137 a.C.", ["Denário de Fostlus", "loba e gêmeos"]),
            ("1471", ["Sisto IV doa", "o bronze ao Capitólio"]),
            ("1509", ["Gêmeos acrescentados", "ao bronze"]),
            ("2008", ["Datação sugere", "fundição medieval"]),
        ],
        note="Cronologia mista: mito, iconografia e história do objeto",
    ))

    save("lupercalia.svg", flow(
        "Quinze de fevereiro",
        "A sequência do rito lupercal",
        steps=[
            ("Sacrifício", ["Duas cabras", "e um cão", "no Lupercal"]),
            ("Peles", ["Tiras chamadas", "februa, cortadas", "do animal"]),
            ("Corrida", ["Luperci nus", "contornam", "o Palatino"]),
            ("Golpes", ["As tiras tocam", "quem se apresenta", "à purificação"]),
            ("Banquete", ["Fim do rito", "e do mês", "de februarius"]),
        ],
        note="Dois colégios de sacerdotes: Fabiani e Quinctiales.",
        note_title="ORGANIZAÇÃO",
    ))

    save("romulo-cronologia.svg", timeline(
        "Da cesta ao deus Quirino",
        "Seis estações da lenda de Rômulo",
        [
            ("Alba Longa", ["Amúlio depõe", "o irmão Numitor"]),
            ("Exposição", ["Gêmeos lançados", "ao Tibre cheio"]),
            ("Loba", ["Amamenta sob", "a figueira Ruminal"]),
            ("Fáustulo", ["Pastor recolhe", "os meninos"]),
            ("753 a.C.", ["Auspícios e", "sulco no Palatino"]),
            ("Remo", ["Morre no limite", "recém-traçado"]),
        ],
        note="Datas lendárias segundo Lívio, Plutarco e Dionísio",
    ))

    save("romulo-remo-versoes.svg", flow(
        "Quatro versões para uma morte",
        "Como as fontes explicam o fim de Remo",
        steps=[
            ("O salto", ["Lívio 1.7: Remo", "salta o muro", "e é morto"]),
            ("A rixa", ["Plutarco: disputa", "durante a obra,", "sem premeditação"]),
            ("Os auspícios", ["Dionísio: Remo", "perde a leitura", "do voo dos pássaros"]),
            ("Celer", ["Outras versões:", "o capataz", "mata Remo"]),
        ],
        note="A mesma cena, quatro motivos: o que varia é a culpa atribuída a Rômulo.",
        note_title="FONTES EM DESACORDO",
    ))

    save("lupercalia-sequencia.svg", flow(
        "Do sangue ao riso",
        "A sequência da Lupercália, passo a passo",
        steps=[
            ("Sacrifício", ["Cabra e cão", "no Lupercal, ao", "pé do Palatino"]),
            ("Toque", ["Faca suja toca", "a testa dos jovens;", "limpeza com leite"]),
            ("Riso", ["O riso obrigatório", "desfaz o medo", "do sangue"]),
            ("Peles", ["Tiras de pele", "cortadas: os", "februa do rito"]),
            ("Corrida", ["Lupercos semi-nus", "golpeiam as mãos", "das matronas"]),
        ],
        note="Fontes: Plutarco, Rômulo 21; Ovídio, Fastos 2; Dionísio 1.80.",
        note_title="O RITO EM CINCO GESTOS",
    ))

    save("lupercos-carreira.svg", flow(
        "Do berço ao senado",
        "O lugar do colégio na carreira aristocrática",
        steps=[
            ("Nascimento", ["Filho de família", "senatorial ou", "equestre"]),
            ("Educação", ["Letras, direito,", "exercício físico", "e retórica"]),
            ("Colégio", ["Entrada nos", "lupercos; mestre", "e rito anual"]),
            ("Festa", ["Corrida em 15", "de fevereiro e", "exposição pública"]),
            ("Carreira", ["Exército, cargos", "e magistraturas", "até o senado"]),
        ],
        note="Reconstrução a partir de Cícero, Suetônio e das inscrições dos lupercos.",
        note_title="UMA ETAPA, NÃO UMA VOCAÇÃO",
    ))

    save("hirpi-rito.svg", flow(
        "No monte Soratte",
        "A travessia das brasas, gesto por gesto",
        steps=[
            ("Sacrifício", ["Famílias hirpias", "oferecem a Apolo", "no santuário"]),
            ("Fogueira", ["Pinho empilhado", "arde até virar", "brasa alta"]),
            ("Leito", ["Brasas espalhadas", "e cobertas de", "cinza isolante"]),
            ("Travessia", ["Sacerdotes descalços", "cruzam o leito", "sem se ferir"]),
            ("Prova", ["A comunidade vê:", "o deus protege", "a linhagem"]),
        ],
        note="Fontes: Plínio, HN 7.19; Virgílio, Eneida 11.785–798; Sílio Itálico 5.175.",
        note_title="UM RITO, CINCO MOMENTOS",
    ))

    save("hirpi-cronologia.svg", timeline(
        "Do altar ao mosteiro",
        "Uma montanha, três religiões",
        [
            ("séc. VI a.C.", ["Cultos sabinos", "no vale do Tibre"]),
            ("290 a.C.", ["Roma vence", "os sabinos"]),
            ("séc. II–I a.C.", ["Isenção militar", "concedida"]),
            ("c. 77 d.C.", ["Plínio registra", "o rito"]),
            ("séc. IV", ["Sérvio comenta", "o costume antigo"]),
            ("séc. VI d.C.", ["San Silvestro", "no cume"]),
        ],
        note="Datas prováveis e datas seguras, separadas na legenda",
    ))

    save("geri-freki-servico.svg", flow(
        "O séquito de Óðinn",
        "Um deus, quatro animais, quatro funções",
        steps=[
            ("A carne", ["Servida no salão", "pelo deus, em", "porções generosas"]),
            ("O deus", ["Não come: o vinho", "é, para ele,", "comida e bebida"]),
            ("Os lobos", ["Geri e Freki", "recebem a carne", "e se fartam"]),
            ("O séquito", ["Corvos informam,", "cavalo transporta,", "lobos consomem"]),
            ("A cena", ["Quem governa", "distribui; a fome", "é alimentada"]),
        ],
        note="Fonte: Grímnismál 19; Gylfaginning 38 (Edda em prosa). Nomes: \"o guloso\" e \"o voraz\".",
        note_title="CINCO ELEMENTOS DE UMA ESTROFE",
    ))

    save("geri-freki-cronologia.svg", timeline(
        "Da fera ao papel",
        "Quando os dois lobos aparecem na documentação",
        [
            ("séc. V–VII", ["Brácteates de ouro", "e placas de Torslunda"]),
            ("séc. VIII", ["Pedras pintadas", "de Gotland"]),
            ("séc. IX", ["Tapeçaria", "de Oseberg"]),
            ("c. 1220", ["Snorri escreve", "a Gylfaginning"]),
            ("c. 1270", ["Codex Regius", "preserva o poema"]),
            ("1876", ["Doepler ilustra", "o ciclo do Anel"]),
        ],
        note="A arte é mais antiga que o texto, mas nenhuma imagem antiga identifica os dois lobos",
    ))

    save("hati-eclipse.svg", flow(
        "A mecânica do eclipse lunar",
        "Por que a lua escurece, e por que não escurece todo mês",
        steps=[
            ("Lua cheia", ["A Lua está", "do lado oposto", "ao Sol"]),
            ("Nodo", ["A órbita lunar", "cruza o plano", "da eclíptica"]),
            ("Sombra", ["A sombra da Terra", "avança sobre", "o disco lunar"]),
            ("Totalidade", ["A luz refratada", "deixa a Lua", "avermelhada"]),
            ("Retorno", ["A Lua sai da", "sombra e o ciclo", "recomeça"]),
        ],
        note="Sem o alinhamento com os nodos, a sombra passa acima ou abaixo da Lua.",
        note_title="CINCO CONDIÇÕES",
    ))

    save("hati-cronologia.svg", timeline(
        "Do astro ao lobo",
        "Quando cada peça do mito aparece",
        [
            ("c. 1200 a.C.", ["Disco solar de", "Trundholm"]),
            ("séc. V–VII", ["Brácteates e", "placas com feras"]),
            ("séc. IX–X", ["Composição do", "Grímnismál"]),
            ("c. 1220", ["Snorri escreve", "a Gylfaginning"]),
            ("c. 1270", ["Codex Regius", "preserva o poema"]),
            ("séc. XIX", ["Folclore e", "ilustração"]),
        ],
        note="Datas de composição são estimativas; a arte não identifica Hati",
    ))

    return made


if __name__ == "__main__":
    files = build()
    for f in files:
        print(f"{f.name}: {os.path.getsize(f) / 1024:.1f} KB")
