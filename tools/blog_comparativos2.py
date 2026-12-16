#!/usr/bin/env python3
"""Segundo lote de artigos comparativos: cauda longa de lobos e criaturas."""
from __future__ import annotations

DATE = "2026-12-16"


def _body(sections):
    out = []
    for h2, blocks in sections:
        out.append(f"<h2>{h2}</h2>")
        for b in blocks:
            if isinstance(b, tuple) and b[0] == "table":
                rows = b[1]
                th = "".join(f"<th>{c}</th>" for c in rows[0])
                trs = "".join(
                    "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
                    for r in rows[1:]
                )
                out.append(
                    f'<div class="b-table-wrap"><table class="b-table"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'
                )
            else:
                out.append(f"<p>{b}</p>")
    return out


def _A(slug, title, seo_title, desc, keywords, quick, sections, faq, related):
    return {
        "slug": slug,
        "title": title,
        "seo_title": seo_title,
        "desc": desc,
        "category": "comparativos",
        "date": DATE,
        "keywords": keywords,
        "related": related,
        "quick_answer": {"q": quick[0], "a": quick[1]},
        "body": _body(sections),
        "faq": faq,
    }


ARTICLES = [
    _A(
        "lobisomem-ou-wendigo-quem-e-mais-forte",
        "Lobisomem ou wendigo: quem é mais forte?",
        "Lobisomem ou wendigo: quem é mais forte? Comparação completa",
        "Lobisomem ou wendigo: compare força, origem, fraquezas e regras do folclore europeu e da tradição algonquina. Entenda quem vence em cada critério.",
        ["lobisomem ou wendigo", "wendigo vs lobisomem", "quem e mais forte wendigo ou lobisomem", "wendigo folclore", "lobisomem folclore europeu"],
        ("Quem é mais forte: lobisomem ou wendigo?", "O wendigo costuma levar vantagem em tamanho, fome e terror psicológico: é uma criatura antropofágica ligada ao inverno e à possessão. O lobisomem vence em popularidade, em regras conhecidas e em vulnerabilidade clara (prata em muitas versões). Em um duelo de folclore, o wendigo é mais assustador; em um duelo de força bruta descrita, os dois são sobrenaturais e dependem da versão."),
        [
            ("Duas criaturas, duas tradições", [
                "O lobisomem vem do folclore europeu e latino-americano: um humano transformado em lobo ou híbrido, muitas vezes por maldição, mordida ou herança. O wendigo vem da tradição algonquina da América do Norte: uma criatura esquelética e gigantesca, associada ao inverno, à fome e ao canibalismo. Os dois compartilham o tema da transformação humana em predador, mas as regras são bem diferentes.",
                "O lobisomem é um corpo que muda de forma; o wendigo é uma pessoa que se transforma pela fome e pela possessão, tornando-se um espírito ou monstro que devora humanos. Em algumas versões, o wendigo é invisível ou quase; em outras, tem chifres, garras e tamanho descomunal.",
            ]),
            ("Força, fraqueza e critérios", [
                ("table", [
                    ("Critério", "Lobisomem", "Wendigo"),
                    ("Origem", "Europa e América Latina", "Povos algonquinos"), 
                    ("Tamanho", "Humano a lobo grande", "Gigante, até vários metros em algumas versões"),
                    ("Força", "Sobrenatural no folclore", "Sobrenatural, ligada à fome"),
                    ("Fraqueza", "Prata, rituais, lua cheia", "Fogo, rituais, resistência ao inverno"),
                    ("Controle", "Perde o controle na forma de lobo", "Corrompe-se pela fome e pelo inverno"),
                ]),
                "A tabela mostra que a comparação depende da versão escolhida. Em um conto de inverno, o wendigo é imbatível: ele é a fome que não acaba. Em um conto urbano, o lobisomem é mais próximo do leitor: ele tem família, culpa e um calendário de transformação.",
            ]),
            ("Veredito", [
                "Se o critério é terror e resistência ao frio, o wendigo vence. Se o critério é clareza de regras e apelo popular, o lobisomem vence. Em uma história de <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a>, o lobisomem é a figura que investiga; o wendigo seria o adversário que devora. Para continuar a pesquisa, veja <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">lobisomem ou lobo</a>.",
            ]),
        ],
        [
            ("O wendigo é o mesmo que lobisomem?", "Não. O wendigo pertence à tradição algonquina e está ligado ao inverno, à fome e ao canibalismo. O lobisomem vem do folclore europeu e latino-americano e está ligado à transformação em lobo."),
            ("Quem ganha entre wendigo e lobisomem?", "Depende do critério. O wendigo é maior e mais ligado ao terror psicológico; o lobisomem tem regras mais conhecidas e vulnerabilidade clara em muitas versões."),
            ("Existe lobisomem no folclore indígena?", "Existem criaturas transformadoras em várias tradições indígenas, mas o wendigo é uma delas com significado próprio. Não se deve tratá-lo como simples sinônimo de lobisomem."),
        ],
        ["lobisomem-ou-lobo-quem-e-mais-forte", "reino-dos-lobos", "lobisomem-ou-vampiro-quem-e-mais-forte"],
    ),
    _A(
        "lobisomem-ou-zumbi-quem-e-mais-forte",
        "Lobisomem ou zumbi: quem é mais forte?",
        "Lobisomem ou zumbi: quem é mais forte? Comparação completa",
        "Lobisomem ou zumbi: compare força, velocidade, inteligência e fraquezas entre a criatura do folclore europeu e o morto-vivo da ficção. Veja o veredito.",
        ["lobisomem ou zumbi", "zumbi vs lobisomem", "quem e mais forte zumbi ou lobisomem", "lobisomem vs morto vivo", "zumbi lento ou rapido"],
        ("Quem é mais forte: lobisomem ou zumbi?", "O lobisomem vence em força, velocidade e inteligência por ser um predador sobrenatural com consciência parcial. O zumbi vence em números: um único zumbi é fraco, mas uma horda é imbatível. Em combate individual, o lobisomem leva vantagem; em apocalipse, os zumbis vencem por quantidade."),
        [
            ("Predador contra horda", [
                "O lobisomem é uma criatura individual: forte, rápida, com faro e instinto de caça. O zumbi clássico é um corpo morto que se move devagar, sem medo e sem dor, guiado pela fome. Os dois são monstros de contágio, mas com lógicas opostas: o lobisomem esconde-se para não infectar quem ama; o zumbi não esconde nada e se multiplica.",
                "Na ficção moderna, o zumbi rápido muda o jogo: ele corrida, escala e não para. Ainda assim, costuma ser pouco inteligente. O lobisomem mantém estratégia, memória e, em muitas versões, a capacidade de voltar à forma humana.",
            ]),
            ("Comparação direta", [
                ("table", [
                    ("Critério", "Lobisomem", "Zumbi"),
                    ("Força individual", "Alta (sobrenatural)", "Baixa a média"),
                    ("Velocidade", "Alta", "Baixa (clássico) ou alta (moderno)"),
                    ("Inteligência", "Parcialmente humana", "Quase nula"),
                    ("Fraqueza", "Prata, rituais, lua", "Cabeça, fogo, destruição do cérebro"),
                    ("Vantagem", "Predador solitário", "Horda e contágio"),
                ]),
                "No um contra um, o lobisomem vence quase sempre. No muitos contra um, o resultado depende do número: dez zumbis lentos são fáceis; cem zumbis rápidos são uma maré. A pergunta real não é quem é mais forte, mas qual criatura o seu cenário aguenta.",
            ]),
            ("Veredito", [
                "Para um duelo de arena, escolha o lobisomem. Para um cenário de epidemia, escolha os zumbis. E se quiser um universo em que os dois existem, veja como <a href=\"./reino-dos-lobos.html\">WolfRealm — A Origem</a> trata o lobo como símbolo de memória, e não apenas de contágio.",
            ]),
        ],
        [
            ("Lobisomem ou zumbi: quem é mais rápido?", "O lobisomem, em quase todas as versões. O zumbi clássico é lento; o zumbi moderno pode correr, mas raramente supera um predador sobrenatural."),
            ("Zumbi pode infectar lobisomem?", "Depende das regras do mundo. Em geral, criaturas sobrenaturais são imunes a doenças comuns, mas um autor pode criar um contágio cruzado interessante."),
            ("Quem vence em um apocalipse?", "Os zumbis, pela quantidade. O lobisomem é um sobrevivente individual, não um exército."),
        ],
        ["lobisomem-ou-lobo-quem-e-mais-forte", "lobisomem-ou-vampiro-quem-e-mais-forte", "lobisomem-ou-wendigo-quem-e-mais-forte"],
    ),
    _A(
        "lobo-ou-coiote-qual-e-mais-forte",
        "Lobo ou coiote: qual é mais forte?",
        "Lobo ou coiote: qual é mais forte? Diferenças e comparação",
        "Lobo ou coiote: compare tamanho, força, velocidade, comportamento e alcance. Entenda por que o lobo vence em confronto direto e o coiote vence em adaptação.",
        ["lobo ou coiote", "coiote vs lobo", "qual e mais forte lobo ou coiote", "diferenca entre lobo e coiote", "coiote tamanho"],
        ("Qual é mais forte: lobo ou coiote?", "O lobo é mais forte em confronto direto: pesa de 30 a 70 kg contra 7 a 20 kg do coiote, tem mordida mais potente e caça em matilha. O coiote leva vantagem em adaptação: vive mais perto de cidades, come de tudo e se expandiu enquanto o lobo perdeu território."),
        [
            ("Tamanho e força", [
                "O lobo-cinzento é o maior canídeo selvagem: um adulto pesa entre 30 e 70 kg e tem corpo preparado para derrubar presas grandes. O coiote é bem menor, com 7 a 20 kg, e costuma caçar sozinho ou em pares, comendo roedores, aves, frutas e restos.",
                "Em um confronto direto, o lobo vence com facilidade. Na natureza, porém, lobos e coiotes raramente brigam: o coiote evita o território do lobo, e estudos mostram que a presença de lobos reduz a população de coiotes. O coiote compensa com inteligência e ousadia: aprende a atravessar estradas, abrir lixeiras e explorar ambientes humanos.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Coiote"),
                    ("Peso", "30 a 70 kg", "7 a 20 kg"),
                    ("Caça", "Em matilha, presas grandes", "Solitário ou em par, presas pequenas"),
                    ("Velocidade", "Cerca de 50 km/h", "Cerca de 60 km/h em disparos"),
                    ("Adaptação", "Precisa de área grande e presas", "Vive bem em áreas urbanas"),
                    ("Comportamento", "Territorial e social", "Oportunista e adaptable"),
                ]),
                "Em runtime, a tabela mostra o que todo documentário repete: o lobo é o especialista em força, o coiote é o especialista em sobrevivência. São estratégias diferentes, não rivais equivalentes.",
            ]),
            ("Veredito", [
                "Força bruta: lobo. Improviso e resistência em ambientes alterados: coiote. Se você quer o lobo como símbolo de matilha e lealdade, veja <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a> e o comparativo <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">lobisomem ou lobo</a>.",
            ]),
        ],
        [
            ("Coiote é maior que lobo?", "Não. O coiote pesa de 7 a 20 kg; o lobo-cinzento pesa de 30 a 70 kg."),
            ("Coiote ataca humanos?", "Ataques são raros. O coiote tende a evitar pessoas, mas a habituação por comida pode aumentar encontros."),
            ("Lobo e coiote cruzam?", "Sim. O cruzamento produz híbridos chamados coylobos, que já foram detectados em várias regiões."),
        ],
        ["lobisomem-ou-lobo-quem-e-mais-forte", "lobo-ou-husky-diferenca", "lobo-ou-raposa-qual-e-mais-forte"],
    ),
    _A(
        "lobo-ou-raposa-qual-e-mais-forte",
        "Lobo ou raposa: qual é mais forte?",
        "Lobo ou raposa: qual é mais forte? Diferenças e comparação",
        "Lobo ou raposa: compare tamanho, força, estratégia de caça e simbolismo. Veja por que o lobo vence em força e a raposa vence em astúcia.",
        ["lobo ou raposa", "raposa vs lobo", "qual e mais forte lobo ou raposa", "diferenca entre lobo e raposa", "raposa tamanho"],
        ("Qual é mais forte: lobo ou raposa?", "O lobo vence em força e tamanho: pesa de 30 a 70 kg contra 3 a 10 kg de uma raposa-vermelha. A raposa vence em astúcia e adaptação, sendo um dos mamíferos mais espalhados do planeta. Em confronto direto, lobo; em sobrevivência urbana, raposa."),
        [
            ("Força contra astúcia", [
                "A raposa é um canídeo pequeno, ágil e oportunista. Ela come insetos, frutas, pequenos mamíferos e restos, e aprende rápido a viver perto de pessoas. O lobo é um predador de topo que precisa de presas maiores e de território amplo. Em um encontro, o lobo é o predador e a raposa é a presa.",
                "O folclore reforça essa diferença: o lobo representa a força da matilha e o instinto; a raposa representa a malícia e a esperteza. Em fábulas e contos, a raposa quase nunca vence o lobo pela força, e sim pela lábia. Em um jogo ou história, essa dupla rende ótimos adversários complementares.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobo", "Raposa-vermelha"),
                    ("Peso", "30 a 70 kg", "3 a 10 kg"),
                    ("Caça", "Matilha, presas grandes", "Solitária, presas pequenas"),
                    ("Adaptação", "Precisa de área grande", "Vive em florestas, campos e cidades"),
                    ("Símbolo", "Força, lealdade, instinto", "Astúcia, malícia, esperteza"),
                ]),
                "A comparação vale também para o universo de <a href=\"./reino-dos-lobos.html\">WolfRealm — A Origem</a>, em que o lobo aparece como símbolo de investigação e memória: a raposa seria a personagem que engana, e o lobo, quem fareja a verdade.",
            ]),
            ("Veredito", [
                "Força: lobo. Esperteza: raposa. Para uma história de matilha, o lobo é o protagonista; para uma trama de disfarce, a raposa é a aliada perigosa. Veja também <a href=\"./lobo-ou-coiote-qual-e-mais-forte.html\">lobo ou coiote</a> e <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">lobisomem ou lobo</a>.",
            ]),
        ],
        [
            ("Raposa é da família do lobo?", "Sim. Os dois são canídeos, mas pertencem a gêneros diferentes: o lobo é Canis lupus; a raposa-vermelha é Vulpes vulpes."),
            ("Lobo come raposa?", "Pode atacar raposas em disputa por território ou comida, mas não é uma presa típica."),
            ("Quem é mais inteligente, lobo ou raposa?", "Não há uma medida única de inteligência animal. A raposa é mais adaptável a ambientes humanos; o lobo é mais especializado em caça social."),
        ],
        ["lobisomem-ou-lobo-quem-e-mais-forte", "lobo-ou-coiote-qual-e-mais-forte", "lobo-ou-husky-diferenca"],
    ),
    _A(
        "lobo-ou-husky-diferenca",
        "Lobo ou husky: qual a diferença?",
        "Lobo ou husky: diferenças, força e como identificar cada um",
        "Lobo ou husky: compare aparência, tamanho, comportamento, DNA e força. Entenda por que o husky é cão doméstico e o lobo é animal selvagem, e quem ganha em cada critério.",
        ["lobo ou husky", "husky ou lobo diferenca", "diferenca entre lobo e husky", "husky e lobo", "lobo siberiano husky"],
        ("Qual a diferença entre lobo e husky?", "O husky siberiano é um cão doméstico (Canis lupus familiaris), criado por humanos para puxar trenós; o lobo-cinzento (Canis lupus) é selvagem. O lobo costuma ser maior, mais magro, com orelhas menores e focinho mais longo; o husky tem olhos claros, máscara facial e comportamento de cão. Em força pura, o lobo adulto leva vantagem; em obediência, o husky vence."),
        [
            ("Parecidos, mas diferentes", [
                "Huskies e lobos compartilham o mesmo ancestral e podem se parecer à distância, principalmente os huskies de olhos claros e pelagem cinza. Mas há diferenças claras. O lobo tem orelhas comparativamente menores, focinho mais longo, patas maiores, cauda reta e olhos geralmente amarelados ou castanhos. O husky tem olhos azuis com frequência, máscara facial marcada e orelhas eretas e proporcionais.",
                "No comportamento, o husky é um cão criado para viver com pessoas: vocaliza muito (uiva e fala), é sociável, aprende comandos e depende do dono. O lobo é territorial, desconfiado e não foi selecionado para obedecer. Mesmo um lobo criado em cativeiro não se comporta como um husky.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Husky siberiano"),
                    ("Espécie", "Canis lupus (selvagem)", "Canis lupus familiaris (doméstico)"),
                    ("Peso", "30 a 70 kg", "16 a 27 kg"),
                    ("Comportamento", "Territorial, desconfiado", "Sociável, vocal, dependente"),
                    ("Criação", "Nunca domesticado", "Selecionado por humanos"),
                    ("Força e mordida", "Maiores", "Menores"),
                ]),
                "A tabela ajuda a responder às buscas mais comuns: “husky é lobo?” não, é cão; “lobo é maior que husky?” em geral, sim; “lobo e husky cruzam?” podem produzir híbridos, chamados wolfdogs.",
            ]),
            ("Cuidado e legislação", [
                "Híbridos de lobo com cão existem e são vendidos em alguns lugares como animais de estimação, mas exigem licenças e cuidados especiais em muitos países. Não são recomendados para famílias comuns: o instinto selvagem aparece cedo. Se você quer um cão parecido com lobo, existem raças domésticas selecionadas para isso, como o husky e o malamute.",
                "Para o leitor de <a href=\"./reino-dos-lobos.html\">WolfRealm — A Origem</a>, a diferença entre cão e lobo também é simbólica: o cão obedece; o lobo fareja o que falta. Veja também o comparativo <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">lobisomem ou lobo</a>.",
            ]),
        ],
        [
            ("Husky é lobo?", "Não. O husky é uma raça de cão doméstico, Canis lupus familiaris. O lobo é uma espécie selvagem, Canis lupus."),
            ("Quem é mais forte, lobo ou husky?", "O lobo adulto, por tamanho, mordida e massa muscular. O husky é mais forte em obediência e em trabalho com humanos."),
            ("Husky pode viver solto na natureza?", "Dificilmente. Ele depende de humanos e tem menos chances de sobreviver do que um lobo."),
        ],
        ["lobo-ou-coiote-qual-e-mais-forte", "lobisomem-ou-lobo-quem-e-mais-forte", "reino-dos-lobos"],
    ),
    _A(
        "lobo-ou-pitbull-quem-e-mais-forte",
        "Lobo ou pitbull: quem é mais forte?",
        "Lobo ou pitbull: quem é mais forte? Comparação honesta",
        "Lobo ou pitbull: compare peso, mordida, comportamento e história. Entenda por que a comparação é desigual e por que o lobo leva vantagem em quase todos os critérios.",
        ["lobo ou pitbull", "pitbull vs lobo", "quem e mais forte pitbull ou lobo", "lobo mais forte que pitbull", "pitbull mordida"],
        ("Quem é mais forte: lobo ou pitbull?", "O lobo-cinzento é mais forte na maioria dos critérios: pesa de 30 a 70 kg contra 20 a 30 kg de um pitbull típico, tem mordida mais potente e instinto de caçar presas grandes. O pitbull é um cão doméstico selecionado para força e resistência, mas não é um predador selvagem. Em um confronto real, o lobo leva vantagem clara."),
        [
            ("Uma comparação desigual", [
                "Comparar um lobo selvagem com um pitbull é comparar um predador de topo com um cão de trabalho. O lobo caça em matilha, precisa derrubar alces e bisões e tem anatomia adaptada para isso. O pitbull foi criado por humanos para tarefas específicas, como combate e força, mas continua sendo um cão doméstico.",
                "O pitbull tem vantagens: é resistente, muscular, persistente e acostumado a humanos. Em um ataque a pessoas, é um cão perigoso. Mas em um confronto direto com um lobo adulto, o tamanho, a mordida e o instinto de caça fazem diferença.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Pitbull"),
                    ("Peso", "30 a 70 kg", "20 a 30 kg"),
                    ("Origem", "Selvagem", "Cão doméstico"),
                    ("Mordida", "Muito potente, focinho longo", "Potente, mandíbula curta"),
                    ("Estratégia", "Matilha, presas grandes", "Cão de trabalho e guarda"),
                    ("Resistência", "Alta, adaptada à natureza", "Alta, criada por seleção"),
                ]),
                "A pergunta “lobo ou pitbull” aparece muito em buscas de curiosidade. A resposta honesta é: não é um duelo justo. O lobo é maior, mais selvagem e mais experiente em luta por sobrevivência.",
            ]),
            ("O que isso ensina", [
                "A comparação serve para entender a diferença entre força criada e força natural. O pitbull é forte porque foi selecionado por humanos; o lobo é forte porque a natureza o selecionou. Para uma história de ficção científica, essa distinção é útil: o cão domesticado obedece, o lobo não. Veja <a href=\"./lobo-ou-husky-diferenca.html\">lobo ou husky</a> e <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">lobisomem ou lobo</a>.",
            ]),
        ],
        [
            ("Pitbull ganha de lobo?", "Em confronto direto com um lobo adulto, é improvável. O lobo é maior, mais forte e mais selvagem."),
            ("Qual raça de cão é mais forte que um lobo?", "Nenhum cão doméstico tem a combinação de tamanho, mordida e instinto de um lobo adulto. Cães grandes como fila brasileiro e mastins podem ser mais pesados, mas são domésticos."),
            ("Lobo ataca cachorro?", "Pode atacar cães por território ou competição. A recomendação é não deixar cães soltos em áreas com lobos."),
        ],
        ["lobisomem-ou-lobo-quem-e-mais-forte", "lobo-ou-husky-diferenca", "lobo-ou-leao-quem-e-mais-forte"],
    ),
    _A(
        "lobisomem-ou-tigre-quem-e-mais-forte",
        "Lobisomem ou tigre: quem é mais forte?",
        "Lobisomem ou tigre: quem é mais forte? Comparação completa",
        "Lobisomem ou tigre: compare força do folclore com a força real do maior felino. Veja quem vence em força, velocidade, resistência e fraqueza.",
        ["lobisomem ou tigre", "tigre vs lobisomem", "quem e mais forte tigre ou lobisomem", "lobisomem vs tigre", "tigre força"],
        ("Quem é mais forte: lobisomem ou tigre?", "O tigre vence em força bruta real: pesa de 200 a 300 kg, tem mordida enorme e patas potentes. O lobisomem das lendas vence em resistência sobrenatural: é imune a armas comuns em muitas versões e só é ferido por prata ou rituais. Em um duelo de folclore contra natureza, o lobisomem tende a vencer; em um duelo físico sem poderes, o tigre vence."),
        [
            ("Força real contra força mítica", [
                "O tigre é o maior felino do mundo: um tigre-siberiano adulto pode pesar mais de 250 kg e derrubar presas do tamanho de um cervo. Ele é solitário, territorial e extremamente forte. O lobisomem, no folclore, é um humano transformado, com força sobre-humana, mas sem tamanho definido.",
                "A comparação depende das regras. Se o lobisomem é apenas um homem peludo, o tigre vence. Se o lobisomem é uma criatura sobrenatural imune a armas, o lobisomem vence. O autor precisa escolher em qual lado da balança a história vive.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobisomem (folclore)", "Tigre (real)"),
                    ("Peso", "Variável; humano a criatura grande", "150 a 300 kg"),
                    ("Força", "Sobrenatural", "Muito alta, real"),
                    ("Resistência", "Imune a armas comuns em muitas versões", "Carne e osso"),
                    ("Fraqueza", "Prata, rituais, lua", "Ferimentos, armas de fogo"),
                    ("Velocidade", "Alta", "Até 65 km/h em disparos"),
                ]),
                "Se o critério é “quem existe de verdade”, o tigre vence. Se o critério é “quem sobrevive em um conto popular”, o lobisomem vence. A tabela mostra por que a resposta popular varia tanto.",
            ]),
            ("Veredito", [
                "Para uma história realista, o tigre é o predador. Para uma história de fantasia ou ficção científica com licantropia, o lobisomem pode ser o adversário sobrenatural. Veja <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">lobisomem ou lobo</a> e <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a>.",
            ]),
        ],
        [
            ("Tigre ganha de lobisomem?", "Se o lobisomem seguir as regras do folclore, a prata e os rituais o tornam difícil de matar; o tigre vence em força física, mas não em resistência sobrenatural."),
            ("Lobisomem é mais forte que um tigre?", "Em algumas lendas, sim; em outras, o lobisomem é apenas um humano transformado. Tudo depende da versão."),
            ("Qual animal real é mais forte que um lobo?", "Vários: tigre, leão, urso, onça-pintada e hipopótamo, entre outros, dependendo do critério de força."),
        ],
        ["lobisomem-ou-lobo-quem-e-mais-forte", "lobo-ou-leao-quem-e-mais-forte", "lobisomem-ou-vampiro-quem-e-mais-forte"],
    ),
    _A(
        "lobo-da-tasmania-ou-lobo-diferenca",
        "Lobo-da-tasmânia ou lobo: qual a diferença?",
        "Lobo-da-tasmânia ou lobo: diferenças, extinção e comparação",
        "Lobo-da-tasmânia ou lobo: entenda por que o tilacino não era um lobo de verdade, compare tamanho, origem e história, e veja o que resta da espécie.",
        ["lobo da tasmania", "lobo da tasmania ou lobo", "tilacino", "lobo marsupial", "lobo da tasmania extinto"],
        ("O lobo-da-tasmânia era um lobo?", "Não. O lobo-da-tasmânia, ou tilacino, era um marsupial carnívoro da Austrália e da Tasmânia, extinto oficialmente desde 1936. Ele se parecia com um lobo por evolução convergente, mas era mais próximo dos cangurus e dos diabos-da-tasmânia do que dos lobos verdadeiros."),
        [
            ("Um lobo que não era lobo", [
                "O tilacino tinha orelhas arredondadas, listras nas costas, cauda rígida e uma boca que abria muito. Seu nome popular, “lobo-da-tasmânia”, vem da semelhança com o lobo, mas ele era um marsupial. A semelhança é um exemplo clássico de convergência evolutiva: dois animais de origens diferentes desenvolvem formas parecidas por ocupar nichos parecidos.",
                "Os primeiros colonizadores europeus o viram como ameaça aos rebanhos e pagaram recompensas por sua captura. A caça, a perda de habitat e doenças levaram a espécie à extinção. O último exemplar conhecido morreu em cativeiro na Tasmânia em 1936.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Lobo-da-tasmânia (tilacino)"),
                    ("Grupo", "Placental (Canidae)", "Marsupial (Thylacinidae)"),
                    ("Peso", "30 a 70 kg", "Cerca de 20 a 30 kg"),
                    ("Status", "Vivo", "Extinto desde 1936"),
                    ("Aparência", "Canídeo típico", "Semelhante a um cão com listras nas costas"),
                    ("Origem", "América do Norte e Eurásia", "Austrália e Tasmânia"),
                ]),
                "A tabela resume a confusão: o nome sugere parentesco, mas a biologia diz o contrário. O tilacino é um símbolo de extinção e de como a semelhança visual pode enganar.",
            ]),
            ("Por que isso importa", [
                "O caso do lobo-da-tasmânia é útil para conversas sobre desextinção e bioética. Projetos de genética tentam reconstruir o animal, mas trazer uma espécie de volta não é só questão de DNA: envolve habitat, comportamento e ética. Para o leitor de ficção científica, o tilacino é um exemplo real de animal que se parecia com um lobo e não era — uma lição sobre evolução e sobre o que perdemos.",
                "No universo de <a href=\"./reino-dos-lobos.html\">WolfRealm — A Origem</a>, o lobo é símbolo de memória e de rastro; o lobo-da-tasmânia lembra que o rastro também pode desaparecer. Veja também <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">lobisomem ou lobo</a>.",
            ]),
        ],
        [
            ("O lobo-da-tasmânia existe ainda?", "Oficialmente está extinto desde 1936, quando morreu o último exemplar em cativeiro. Há avistamentos não confirmados e esforços científicos de busca."),
            ("Lobo-da-tasmânia era parente do lobo?", "Não. Era um marsupial, mais próximo dos cangurus e dos diabos-da-tasmânia. A semelhança com lobos é resultado de convergência evolutiva."),
            ("Qual a diferença entre lobo-da-tasmânia e lobo-marsupial?", "São o mesmo animal: o tilacino é chamado de lobo-da-tasmânia ou lobo-marsupial."),
        ],
        ["lobisomem-ou-lobo-quem-e-mais-forte", "reino-dos-lobos", "lobo-ou-coiote-qual-e-mais-forte"],
    ),
    _A(
        "lobisomem-ou-cerbero-quem-e-mais-forte",
        "Lobisomem ou Cérbero: quem é mais forte?",
        "Lobisomem ou Cérbero: quem é mais forte? Mitologia contra folclore",
        "Lobisomem ou Cérbero: compare a criatura do folclore europeu com o cão de três cabeças da mitologia grega. Veja força, origem, fraqueza e veredito.",
        ["lobisomem ou cerbero", "cerbero vs lobisomem", "quem e mais forte cerbero ou lobisomem", "cerbero mitologia grega", "cao de tres cabecas"],
        ("Quem é mais forte: lobisomem ou Cérbero?", "Cérbero vence em força bruta e tamanho: é um cão monstruoso de três cabeças, guardião do mundo dos mortos na mitologia grega. O lobisomem vence em mobilidade e em regras conhecidas do folclore europeu. Em um duelo de mitos, Cérbero costuma ser mais poderoso; em um duelo de terror, o lobisomem é mais próximo e mais assustador."),
        [
            ("O guardião do submundo", [
                "Cérbero é o cão de três cabeças que guarda a entrada do Hades, o mundo dos mortos. Filho de Tifão e Equidna em algumas versões, ele impede que os mortos escapem e que os vivos entrem. É uma criatura de poder divino, não um humano transformado.",
                "O lobisomem é uma criatura do folclore europeu: um humano que se transforma em lobo. A força dele é sobrenatural em muitas versões, mas o Cérbero pertence a outra escala: é um monstro mitológico criado para uma função cósmica, e não um vizinho amaldiçoado.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobisomem", "Cérbero"),
                    ("Origem", "Folclore europeu", "Mitologia grega"),
                    ("Forma", "Humano que vira lobo", "Cão gigante de três cabeças"),
                    ("Força", "Sobrenatural variável", "Monstruosa, divina"),
                    ("Fraqueza", "Prata, rituais, lua", "Música, comida, Heracles"),
                    ("Função", "Predador e maldição", "Guardião do submundo"),
                ]),
                "A tabela mostra que a comparação é entre escalas diferentes. O lobisomem é um personagem trágico; Cérbero é uma engrenagem do cosmos.",
            ]),
            ("Veredito", [
                "Em força pura, Cérbero. Em proximidade e em terror cotidiano, o lobisomem. Se você gosta de mitologia comparada, veja também <a href=\"./fenrir-ou-lobisomem-quem-e-mais-forte.html\">Fenrir ou lobisomem</a> e o guia do <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a>.",
            ]),
        ],
        [
            ("Cérbero é um lobo?", "Não. Na tradição grega, é um cão de três cabeças, às vezes com cauda de serpente. Não é descrito como lobo."),
            ("Quem conseguiu derrotar Cérbero?", "Heracles, em seu décimo segundo trabalho, o levou à superfície. Orfeu o adormeceu com música."),
            ("Lobisomem ganha de Cérbero?", "Em um duelo de força bruta, Cérbero. Em um duelo de folclore e astúcia, tudo depende das regras escolhidas pelo autor."),
        ],
        ["fenrir-ou-lobisomem-quem-e-mais-forte", "lobisomem-ou-lobo-quem-e-mais-forte", "reino-dos-lobos"],
    ),
    _A(
        "lobo-ou-jaguar-quem-e-mais-forte",
        "Lobo ou onça-pintada (jaguar): quem é mais forte?",
        "Lobo ou onça-pintada: quem é mais forte? Comparação completa",
        "Lobo ou onça-pintada: compare força, mordida, ambiente e comportamento entre o canídeo e o maior felino das Américas. Veja quem vence em cada critério.",
        ["lobo ou onca pintada", "onca pintada vs lobo", "jaguar vs lobo", "qual e mais forte onca ou lobo", "onca pintada mordida"],
        ("Quem é mais forte: lobo ou onça-pintada?", "A onça-pintada vence em força individual: pesa de 60 a 120 kg, tem a mordida mais potente entre os grandes felinos e mata por perfuração do crânio. O lobo vence em trabalho em grupo e resistência em longas distâncias. Em confronto solitário, a onça-pintada leva vantagem."),
        [
            ("Força do felino contra a matilha do canídeo", [
                "A onça-pintada, também chamada jaguar, é o maior felino das Américas. Ela caça sozinha, nada bem, tem mandíbulas fortes o bastante para perfurar cascos e crânios, e vive em florestas e áreas úmidas. O lobo-cinzento é menor, mas caça em matilha e coordena ataques.",
                "Em um confronto direto entre um lobo e uma onça-pintada, a onça tem vantagem de massa e mordida. Em um confronto entre uma matilha e uma onça, o resultado já é diferente: vários lobos podem cercar e cansar o felino. A pergunta “quem é mais forte” depende de quantos lobos estão no jogo.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Onça-pintada"),
                    ("Peso", "30 a 70 kg", "60 a 120 kg"),
                    ("Mordida", "Potente", "Muito potente, a mais forte entre felinos"),
                    ("Caça", "Em matilha", "Solitária"),
                    ("Ambiente", "Florestas, tundras, campos", "Florestas tropicais e áreas úmidas"),
                    ("Resistência", "Alta em longas distâncias", "Alta em emboscadas"),
                ]),
                "No Brasil, a onça-pintada é símbolo nacional de fauna e de conservação. O lobo não é nativo do país, mas o lobo-guará, também chamado de lobo, é um canídeo sul-americano que não deve ser confundido com o lobo-cinzento.",
            ]),
            ("Veredito", [
                "Força individual: onça-pintada. Estratégia de grupo: lobo. Para conhecer o lobo-guará, veja <a href=\"./lobo-ou-lobo-guara-diferenca.html\">lobo ou lobo-guará</a>. Para o simbolismo do lobo em <a href=\"./reino-dos-lobos.html\">WolfRealm — A Origem</a>, o lobo é o rastreador; a onça seria a emboscada.",
            ]),
        ],
        [
            ("Onça-pintada é mais forte que leão?", "Em mordida, a onça-pintada é considerada mais forte. Em tamanho, o leão é maior."),
            ("Lobo e onça-pintada vivem juntos?", "Não na natureza. O lobo-cinzento vive na América do Norte e na Eurásia; a onça-pintada, nas Américas."),
            ("Quem ganha entre uma onça e uma matilha de lobos?", "Depende do número e do terreno. Vários lobos podem cansar a onça; uma onça adulta é um adversário muito perigoso."),
        ],
        ["lobo-ou-lobo-guara-diferenca", "lobo-ou-leao-quem-e-mais-forte", "lobisomem-ou-lobo-quem-e-mais-forte"],
    ),
    _A(
        "lobisomem-ou-skinwalker-diferenca",
        "Lobisomem ou skinwalker: qual a diferença?",
        "Lobisomem ou skinwalker: diferença entre as tradições",
        "Lobisomem ou skinwalker: entenda a diferença entre a criatura do folclore europeu e o transformador da tradição Navajo, com respeito às culturas indígenas.",
        ["lobisomem ou skinwalker", "skinwalker diferenca", "skinwalker o que e", "skinwalker navajo", "skinwalker lobisomem"],
        ("Qual a diferença entre lobisomem e skinwalker?", "O lobisomem é uma criatura do folclore europeu: um humano que se transforma em lobo, muitas vezes por maldição ou mordida. O skinwalker é uma figura da tradição Navajo, associada a práticas de feitiçaria e à transformação em animais. Não é a mesma coisa, e a tradição indígena pede respeito e cuidado."),
        [
            ("Tradições diferentes", [
                "O skinwalker aparece na cultura Navajo como uma pessoa que, por meio de práticas proibidas, se transforma ou veste a pele de um animal. Ele não é um lobisomem europeu, e tratá-lo como sinônimo é um erro comum. A tradição Navajo é viva, tem regras próprias e merece ser tratada com respeito.",
                "O lobisomem europeu tem outra história: nasceu na Grécia antiga com o mito de Licáon, passou pelos tribunais da Europa moderna e chegou ao cinema do século XX. As duas figuras compartilham o tema da transformação, mas as origens, os significados e as regras são distintos.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobisomem", "Skinwalker"),
                    ("Tradição", "Europeia e latino-americana", "Navajo"),
                    ("Transformação", "Em lobo ou híbrido", "Em vários animais, conforme a tradição"),
                    ("Origem", "Maldição, mordida, herança", "Práticas de feitiçaria"),
                    ("Uso", "Folclore, cinema, literatura", "Tradição indígena, com restrições culturais"),
                ]),
                "A tabela é um resumo; a diferença mais importante é cultural. Escrever sobre skinwalker exige pesquisa e respeito, e não apenas copiar o modelo do lobisomem.",
            ]),
            ("Como tratar o tema", [
                "Se a sua história usa skinwalker, pesquise a fonte, evite estereótipos e não trate a tradição como fantasia genérica. Para o lobisomem, a liberdade criativa é maior, porque o mito já foi reescrito milhares de vezes. Em <a href=\"./reino-dos-lobos.html\">WolfRealm — A Origem</a>, o lobo é símbolo de memória; veja também <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">lobisomem ou lobo</a>.",
            ]),
        ],
        [
            ("Skinwalker é lobisomem?", "Não. São figuras de tradições diferentes. O skinwalker pertence à cultura Navajo; o lobisomem, ao folclore europeu."),
            ("Skinwalker existe?", "É uma figura da tradição Navajo, tratada com respeito e não como atração de entretenimento. Não há comprovação científica de transformação."),
            ("Posso usar skinwalker em um livro?", "Pesquise e seja respeitoso. Evite usar a figura de forma superficial ou estereotipada."),
        ],
        ["lobisomem-ou-lobo-quem-e-mais-forte", "lobisomem-ou-wendigo-quem-e-mais-forte", "reino-dos-lobos"],
    ),
    _A(
        "lobo-ou-hiena-quem-e-mais-forte",
        "Lobo ou hiena: quem é mais forte?",
        "Lobo ou hiena: quem é mais forte? Comparação completa",
        "Lobo ou hiena: compare força, mordida, comportamento social e ambiente. Entenda quem vence em cada critério e por que a comparação é mais equilibrada do que parece.",
        ["lobo ou hiena", "hiena vs lobo", "quem e mais forte hiena ou lobo", "hiena pintada mordida", "lobo vs hiena"],
        ("Quem é mais forte: lobo ou hiena?", "A hiena-pintada tem mordida mais potente e peso parecido ou maior (45 a 80 kg contra 30 a 70 kg do lobo). O lobo tem mais resistência em longas distâncias e caça em matilha coordenada. Em confronto direto, a hiena costuma levar vantagem pela mordida; em estratégia de grupo e caça de longo alcance, o lobo compete."),
        [
            ("Dois predadores sociais", [
                "Lobo e hiena são predadores sociais, mas com estilos diferentes. O lobo caça em matilha coordenada, com perseguição de longa distância. A hiena-pintada também vive em grupos, mas é famosa pela mordida esmagadora e por disputar carcaças com leões. As duas espécies são resilientes, inteligentes e adaptadas a ambientes difíceis.",
                "Em um confronto direto, a hiena-pintada tende a vencer por mordida e massa. Mas o lobo raramente luta sozinho; em grupo, a coordenação muda o jogo. A comparação real depende do número de indivíduos e das condições.",
            ]),
            ("Tabela comparativa", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Hiena-pintada"),
                    ("Peso", "30 a 70 kg", "45 a 80 kg"),
                    ("Mordida", "Potente", "Muito potente, capaz de esmagar ossos"),
                    ("Caça", "Em matilha, longa perseguição", "Em grupo, também rouba carcaças"),
                    ("Velocidade", "Cerca de 50 km/h", "Cerca de 60 km/h"),
                    ("Ambiente", "Florestas e tundras", "Savanas africanas"),
                ]),
                "A tabela mostra equilíbrio: a hiena vence em mordida, o lobo em resistência e coordenação de caça. Não é uma disputa absurda como lobo contra tigre; é uma comparação entre dois predadores de porte semelhante.",
            ]),
            ("Veredito", [
                "Em duelo individual, hiena. Em trabalho em grupo, lobo. Para o leitor de <a href=\"./reino-dos-lobos.html\">WolfRealm — A Origem</a>, o lobo é símbolo de matilha e memória; a hiena seria o oponente que disputa a carcaça. Veja também <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">lobisomem ou lobo</a> e <a href=\"./lobo-ou-leao-quem-e-mais-forte.html\">lobo ou leão</a>.",
            ]),
        ],
        [
            ("Hiena é felino ou canídeo?", "Nenhum dos dois. As hienas pertencem à subordem Feliformia, mas em uma família própria, Hyaenidae."),
            ("Hiena mata leão?", "Hienas e leões competem por carcaças. Grupos de hienas podem atacar leões, mas leões adultos costumam dominar."),
            ("Lobo ou hiena: quem corre mais?", "A hiena-pintada chega a cerca de 60 km/h; o lobo, a cerca de 50 km/h. O lobo, porém, mantém o trote por longas distâncias."),
        ],
        ["lobisomem-ou-lobo-quem-e-mais-forte", "lobo-ou-leao-quem-e-mais-forte", "lobo-ou-coiote-qual-e-mais-forte"],
    ),
]
