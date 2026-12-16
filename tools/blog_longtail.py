#!/usr/bin/env python3
"""SEO longtail: artigos de pergunta + hub de perguntas frequentes.

Cada artigo responde a uma busca de cauda longa em forma de pergunta
("lobisomem no brasil", "uivo do lobo", "livros de lobisomem") com resposta
curta no topo, seções, FAQ e links internos. O hub FAQ_HUB reúne dezenas de
perguntas curtas com link para o artigo que aprofunda cada uma.
"""
from __future__ import annotations

DATE = "2026-12-16"


def _A(slug, title, seo_title, desc, keywords, quick, sections, faq, related):
    body = []
    for h2, blocks in sections:
        body.append(f"<h2>{h2}</h2>")
        body.extend(blocks)
    return {
        "slug": slug,
        "title": title,
        "seo_title": seo_title,
        "desc": desc,
        "category": "perguntas",
        "date": DATE,
        "keywords": keywords,
        "related": related,
        "quick_answer": {"q": quick[0], "a": quick[1]},
        "body": body,
        "faq": faq,
    }


ARTICLES = [
    _A(
        "lobisomem-no-brasil",
        "Lobisomem no Brasil: origem da lenda e variações por região",
        "Lobisomem no Brasil: origem, regiões e a lenda do sétimo filho",
        "Lobisomem no Brasil: como a lenda chegou com os portugueses, o papel do sétimo filho homem, as variações por região e o que diz o folclore brasileiro.",
        ["lobisomem no brasil", "lobisomem brasil", "lenda do lobisomem no brasil", "lobisomem interior", "sétimo filho lobisomem", "lobisomem folclore brasileiro"],
        (
            "Qual é a lenda do lobisomem no Brasil?",
            "No Brasil, o lobisomem é o sétimo filho homem (ou o sétimo filho de sete filhos homens). Na noite de quinta para sexta-feira, ele sai de casa e corre pelas encruzilhadas até ser ferido ou batizado. A crença chegou com os portugueses e se misturou a elementos indígenas e africanos.",
        ),
        [
            ("Como a lenda chegou ao Brasil", [
                "<p>O <a href='./lobisomem.html'>lobisomem</a> chegou ao Brasil com a colonização portuguesa. Em Portugal, a crença já circulava em contos populares e em inquéritos sobre o sétimo filho. Ao atravessar o Atlântico, a lenda encontrou um país onde o lobo europeu não existe — e, mesmo assim, pegou.</p>",
                "<p>O folclorista Câmara Cascudo registrou o verbete no <em>Dicionário do Folclore Brasileiro</em> (1954). Para ele, a ausência do animal não impediu a lenda de se fixar: o que viaja não é o bicho, é o medo do filho que sai à noite e volta diferente. A figura sobreviveu em cidades pequenas, engenhos e vilas do interior.</p>",
            ]),
            ("O sétimo filho homem", [
                "<p>A regra mais comum no Brasil é a do <strong>sétimo filho homem</strong>. Depois de sete meninos, o caçula nasce marcado: vira lobisomem na noite de quinta para sexta-feira, ou nas noites em que completa idade nova. A transformação costuma acontecer longe dos olhos da família, em encruzilhadas, estradas vazias e beira de rio.</p>",
                "<p>O remédio citado em quase todo o país é o <strong>batismo</strong>, de preferência com um padrinho escolhido para ser o padrinho do sétimo. Outra solução é ferir o lobisomem para que o ferimento apareça no corpo humano: aí a comunidade descobre quem era e o encanto se quebra. O tema aparece em <a href='./o-setimo-filho-a-lenda-do-lobisomem-no-brasil.html'>o sétimo filho: a lenda do lobisomem no Brasil</a>.</p>",
            ]),
            ("Variações regionais", [
                "<p>O <a href='./o-lobisomem-no-interior-do-brasil-variacoes-regionais.html'>lobisomem do interior</a> muda de sotaque de estado para estado. No Nordeste, a crença aparece em histórias de feira, de estrada e de luz de lampião. No Sudeste, mistura-se às narrativas de fazenda e ao medo da cidade grande. No Sul, convive com a tradição gaúcha e com as histórias de fronteira.</p>",
                "<p>Em algumas versões, o lobisomem é peludo, tem orelhas grandes, focinho comprido e corre em quatro patas. Em outras, é um homem que caminha, mas tem corpo de lobo. No Norte e no Nordeste, a lenda se cruzou com figuras como a <em>iara</em> e o <em>guirapé</em>; em todo o país, o <a href='./o-lobisomem-na-tradicao-portuguesa.html'>lobisomem da tradição portuguesa</a> ficou como raiz comum.</p>",
            ]),
            ("O que a ciência e o folclore dizem", [
                "<p>Não existe transformação física de uma pessoa em lobo. O que existe é a crença, documentada em todo o país, e o trabalho dos folcloristas que a recolheram. A lenda é real como fato de cultura: explica o medo do escuro, a culpa por um filho que sai à noite e a vontade de controlar o comportamento dos jovens.</p>",
                "<p>No universo de <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, o lobo é símbolo de memória e de pergunta. Para comparar as versões, leia <a href='./lobisomem-e-real.html'>lobisomem é real?</a> e <a href='./lobisomem-origem.html'>origem do lobisomem</a>.</p>",
            ]),
        ],
        [
            ("Quem vira lobisomem no Brasil?", "O sétimo filho homem, ou o sétimo filho de sete filhos homens, segundo a versão mais comum."),
            ("Como quebrar o encanto?", "Batizando a criança com um padrinho especial, chamando o lobisomem pelo nome de batismo ou ferindo-o para que a ferida apareça no corpo humano."),
            ("Existe lobo no Brasil?", "Existe o lobo-guará, mas ele não é o lobo europeu da lenda. A crença do lobisomem chegou com os portugueses."),
            ("Em que noite o lobisomem aparece?", "Na tradição brasileira, a noite mais citada é a de quinta para sexta-feira."),
        ],
        ["lobisomem", "o-setimo-filho-a-lenda-do-lobisomem-no-brasil", "o-lobisomem-no-interior-do-brasil-variacoes-regionais"],
    ),
    _A(
        "lobisomem-em-portugal",
        "Lobisomem em Portugal: a lenda, o folclore e as regiões",
        "Lobisomem em Portugal: lenda, folclore e regiões",
        "Lobisomem em Portugal: o que diz a tradição portuguesa, o sétimo filho, o lobishome, as formas de cura e a relação com o lobo-ibérico.",
        ["lobisomem em portugal", "lobisomem portugal lenda", "folclore português lobisomem", "lobisomem português", "lobishome portugal"],
        (
            "Qual é a lenda do lobisomem em Portugal?",
            "Em Portugal, o lobisomem é ligado ao sétimo filho homem e às encruzilhadas. A transformação acontece à noite, e a cura vem do nome de batismo, do sal, da água benta ou de ferir o lobo. A crença chegou ao Brasil com a colonização.",
        ),
        [
            ("A lenda portuguesa", [
                "<p>Em Portugal, o <a href='./lobisomem.html'>lobisomem</a> é parte de um folclore muito antigo, registrado em contos, cancioneiros e recolhas do início do século XX. A versão mais difundida diz que o <strong>sétimo filho homem</strong> vira lobisomem nas noites de quinta para sexta-feira, ou quando completa idade nova. Ele sai de casa, corre pelas encruzilhadas e ataca animais e pessoas.</p>",
                "<p>Em algumas região do norte e do centro, a transformação vem de um castigo divino ou de um pacto. Em outras, a pessoa nasce com o destino marcado pelo número sete. A lenda convive com o medo real do lobo-ibérico, que habitou as serras portuguesas até o século XX.</p>",
            ]),
            ("O lobishome da Galiza", [
                "<p>Na Galiza, vizinha de Portugal, a forma da palavra é <a href='./lobishome-o-lobisomem-da-galiza.html'>lobishome</a>. A lenda galega e a portuguesa compartilham quase todos os elementos: a transformação noturna, a ferida espelhada, o nome de batismo, a água corrente e o sal.</p>",
                "<p>Folcloristas como Vicente Risco registraram histórias de lobishomes em aldeias galegas. A tradição oral era transmitida em casa, em romarias e em conversas de vizinhança, e a palavra virou parte do patrimônio cultural da região. Para comparar, leia <a href='./o-lobisomem-na-tradicao-portuguesa.html'>o lobisomem na tradição portuguesa</a>.</p>",
            ]),
            ("Formas de cura e prevenção", [
                "<p>Os remédios citados em Portugal são os mesmos da Península Ibérica. O mais conhecido é o <strong>batismo</strong>: quem batiza o sétimo filho com um padrinho escolhido quebra a maldição. Outra solução é chamar o lobisomem pelo nome de batismo durante o ataque — ele se acalma e volta ao normal.</p>",
                "<p>Há também quem use <strong>sal</strong>, <strong>água benta</strong> e <strong>água corrente</strong>. Diz a tradição que o lobisomem não atravessa um rio, porque a água corrente leva o encanto. Para saber mais, leia <a href='./agua-corrente-por-que-o-lobisomem-nao-atravessa-o-rio.html'>água corrente e o lobisomem</a> e <a href='./o-nome-cristao-e-os-tres-golpes-o-ritual-de-desencantamento.html'>o nome cristão e os três golpes</a>.</p>",
            ]),
            ("Lobisomem e lobo-ibérico", [
                "<p>Portugal é um dos poucos países onde a lenda do lobisomem conviveu com um lobo de verdade. O <a href='./lobo-iberico.html'>lobo-ibérico</a> viveu em quase todo o território até ser reduzido pela caça e pela perda de habitat. A presença real do animal ajudou a manter viva a imagem do lobo como ameaça.</p>",
                "<p>Hoje o lobo-ibérico é protegido por lei. A lenda ficou no folclore e nos livros, e o Brasil herdou a tradição pela colonização. Para o panorama completo, veja <a href='./lobisomem-no-brasil.html'>lobisomem no Brasil</a> e <a href='./lobo-iberico.html'>lobo-ibérico</a>.</p>",
            ]),
        ],
        [
            ("Como surgiu o lobisomem em Portugal?", "A crença vem de tradições ibéricas antigas, com raízes no sétimo filho, em castigos divinos e no medo do lobo-ibérico; foi registrada por folcloristas no início do século XX."),
            ("O lobisomem português é o mesmo do Brasil?", "São variações da mesma tradição. A versão brasileira acrescentou elementos indígenas e africanos e mudou detalhes de região para região."),
            ("O que é lobishome?", "É a forma galega de lobisomem, usada na Galiza, em Portugal e na Espanha."),
            ("Qual a cura do lobisomem em Portugal?", "Batismo, nome de batismo, sal, água benta e água corrente."),
        ],
        ["o-lobisomem-na-tradicao-portuguesa", "lobishome-o-lobisomem-da-galiza", "lobo-iberico"],
    ),
    _A(
        "lobisomem-mulher",
        "Lobisomem mulher: a loba-mulher no folclore e na ficção",
        "Lobisomem mulher: a loba-mulher no folclore e na ficção",
        "Existe lobisomem mulher? Veja a loba-mulher no folclore europeu e brasileiro, a inspiração em figuras como a lobishome, o papel da literatura e as personagens femininas na ficção.",
        ["lobisomem mulher", "loba-mulher", "mulher lobisomem", "feminino de lobisomem", "lobisomem feminino"],
        (
            "Existe lobisomem mulher?",
            "Sim. No folclore, a mulher-lobo aparece em várias tradições, às vezes como feiticeira que veste uma pele de lobo, às vezes como mãe que se transforma para proteger ou punir. A palavra mais comum no Brasil é lobisomem, usada tanto para homens quanto para mulheres.",
        ),
        [
            ("O feminino de lobisomem", [
                "<p>Em português, <strong>lobisomem</strong> é uma palavra masculina, mas designa a criatura em geral. Quando se quer destacar o gênero, aparecem formas como <em>loba-mulher</em>, <em>mulher-lobo</em> ou o feminino improvisado <em>lobisomem</em> com artigos femininos. No folclore, a figura existe desde sempre, mesmo que os recolhimentos deem mais espaço ao sétimo filho homem.</p>",
                "<p>A raiz da palavra é <a href='./loba.html'>loba</a>, o feminino de lobo. Em várias tradições, a <a href='./loba.html'>loba-mãe</a> amamenta heróis e protege a matilha, o que dá à figura feminina um simbolismo muito mais de proteção e astúcia do que de monstro.</p>",
            ]),
            ("A loba-mulher no folclore europeu", [
                "<p>Na Europa, a mulher que se transforma em loba aparece em histórias de feiticeiras e de mulheres acusadas de pacto. Na França, registros de licantropia incluem acusações a mulheres, embora a maioria dos julgamentos tenha atingido homens. Na Alemanha e na Itália, contos falam de mulheres que vestem uma pele de lobo para correr à noite.</p>",
                "<p>Na tradição ibérica, a mulher-lobo costuma ser ligada à fertilidade, à lua e às encruzilhadas. Em <a href='./lobisomem-origem.html'>origem do lobisomem</a>, a raiz grega e romana já traz figuras femininas: a lupa de Roma e as sacerdotisas dos rituais de Fauno.</p>",
            ]),
            ("No Brasil e na América Latina", [
                "<p>No Brasil, a lenda do <a href='./lobisomem.html'>lobisomem</a> se fixou no sétimo filho homem. A mulher aparece em versões menos frequentes: às vezes é a mãe que amaldiçoa a filha, às vezes a moça que quebra uma promessa e passa a vagar à noite. Em algumas variantes do interior, a <em>lobisomem</em> é descrita como uma mulher de cabelos longos e pés de lobo.</p>",
                "<p>Na Argentina e no Uruguai, o <a href='./lobizon.html'>lobizón</a> também é majoritariamente masculino, mas os contos guardam personagens femininas. O que muda, no fim, é o foco do medo: a mulher-lobo costuma representar a mulher que sai do controle da casa.</p>",
            ]),
            ("Na literatura, no cinema e nos jogos", [
                "<p>A ficção moderna criou muitas mulheres-lobo. O cinema de terror trouxe heroínas e vilãs licantrópicas, e séries e jogos exploram a transformação como metáfora de autonomia do corpo feminino. Em quadrinhos e livros de fantasia, a loba é símbolo de força, de instinto e de lealdade à matilha.</p>",
                "<p>Em <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, o lobo é o símbolo central do universo e dialoga com essa tradição: o primeiro lobo e as Doze Coroas incluem figuras femininas como a <em>Forest Queen</em> e <em>Celestial Howler</em>. Veja também <a href='./o-lobo-como-simbolo-de-lealdade-e-de-matilha.html'>o lobo como símbolo de lealdade e de matilha</a>.</p>",
            ]),
        ],
        [
            ("Qual é o feminino de lobisomem?", "Na falta de forma consagrada, usa-se loba-mulher ou mulher-lobo. Em português, lobisomem serve para ambos os gêneros."),
            ("Existe lobisomem mulher na lenda?", "Sim. Na Europa, a mulher-lobo aparece em contos de feiticeiras e de peles vestidas. No Brasil, é menos frequente que o sétimo filho homem."),
            ("O que a loba simboliza?", "Maternidade protetora, força feminina, astúcia e origem de linhagens."),
            ("Qual a diferença entre lobisomem e loba-mulher?", "São a mesma criatura em variações de gênero e de tradição; o simbolismo e o foco do medo é que mudam."),
        ],
        ["loba", "lobisomem-mordida", "lobisomem"],
    ),
    _A(
        "como-virar-lobisomem",
        "Como virar lobisomem? Rituais, lendas e explicações da ficção",
        "Como virar lobisomem: rituais e lendas que explicam a transformação",
        "Como virar lobisomem segundo o folclore e a ficção: sétimo filho, pele de lobo, água de encruzilhada, unguento, mordida e batismo. Veja o que é lenda e o que é invenção moderna.",
        ["como virar lobisomem", "como se tornar lobisomem", "ritual para virar lobisomem", "virar lobisomem lenda", "transformação em lobisomem"],
        (
            "Como uma pessoa vira lobisomem, segundo a tradição?",
            "No folclore, as causas mais comuns são ser o sétimo filho homem, vestir uma pele de lobo, ser amaldiçoado, quebrar um tabu ou ser mordido por outro lobisomem (versão moderna). Na ficção, a mordida é a regra mais comum.",
        ),
        [
            ("As formas de transformação no folclore", [
                "<p>A pergunta “como virar lobisomem” tem muitas respostas, e quase todas vêm do folclore ou do cinema. No mundo real, nenhuma delas funciona: não existe transformação física de um ser humano em lobo. Mas a tradição é rica em explicações, e cada uma diz algo sobre o medo da época.</p>",
                "<p>As causas mais citadas no folclore europeu e brasileiro são o <strong>sétimo filho homem</strong>, o <strong>castigo divino</strong> por um pecado não confessado, a <strong>quebra de um tabu</strong> (como não batizar a criança), o <strong>pacto com o diabo</strong> e o contato com uma <strong>pele ou cinto de lobo</strong>. Quem veste a pele vira animal; quem a tira volta a ser gente.</p>",
            ]),
            ("Os “rituais” que aparecem na tradição", [
                "<p>Os relatos de rituais são menos espetaculares do que se imagina. Aparecem: <strong>urinar em círculo ao redor das roupas</strong> e despir-se antes da transformação (registrado por Petrônio, no <em>Satyricon</em>); <strong>rolar na terra de uma encruzilhada</strong>; <strong>beber água de pegada de lobo</strong>; <strong>passar por baixo de uma mesa</strong>; e <strong>usar um cinto feito de pele de lobo</strong>.</p>",
                "<p>Esses gestos são chamados de rituais por leitores modernos, mas nos relatos antigos funcionam como sinais de um destino, não como receita. Para a lista completa, leia <a href='./rituais-para-virar-lobisomem.html'>rituais para virar lobisomem</a> e <a href='./o-nome-cristao-e-os-tres-golpes-o-ritual-de-desencantamento.html'>o nome cristão e os três golpes</a>.</p>",
            ]),
            ("O que a ficção acrescentou", [
                "<p>O cinema e a literatura modernos criaram as regras mais famosas: a <strong>mordida de lobisomem</strong> que transmite a maldição, a <strong>lua cheia</strong> obrigatória e a <strong>bala de prata</strong>. As três são invenções recentes, popularizadas por filmes do século XX.</p>",
                "<p>A mordida é uma regra de contágio, parecida com a do vampiro; a lua cheia virou relógio narrativo; a prata é a arma que mata a criatura. Para entender cada uma, leia <a href='./lobisomem-mordida.html'>mordida de lobisomem</a>, <a href='./lobisomem-lua-cheia.html'>lobisomem e lua cheia</a> e <a href='./a-prata-e-a-bala-de-prata-de-onde-vem-a-arma-dos-lobisomens.html'>a bala de prata</a>.</p>",
            ]),
            ("Brinquedo, RPG e escrita", [
                "<p>Se a pergunta vem de um jogo de RPG, de um livro ou de uma fantasia, a resposta é diferente: o “ritual” é aquilo que o sistema ou a história define. Em RPG de mesa, a transformação costuma ser uma maldição com regra própria, e o jogador decide o custo. Veja <a href='./lobisomem-rpg.html'>lobisomem em RPG de mesa</a>.</p>",
                "<p>Para escrever ficção, o caminho é escolher uma regra, cumpri-la até o fim e mostrar a consequência. Em <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, o lobo é símbolo de memória, não de maldição: a obra usa a imagem sem transformar pessoas em lobos. Leia também <a href='./licantropia.html'>licantropia</a> e <a href='./lobisomem-origem.html'>origem do lobisomem</a>.</p>",
            ]),
        ],
        [
            ("Como virar lobisomem na vida real?", "Não existe transformação física de pessoa em lobo. A crença é cultural e histórica, não biológica."),
            ("Quem vira lobisomem?", "No folclore, o sétimo filho homem, quem é amaldiçoado, quem quebra um tabu ou veste uma pele de lobo. Na ficção moderna, quem é mordido."),
            ("Precisa de lua cheia?", "Não no folclore antigo. A lua cheia obrigatória foi popularizada pelo filme O Lobisomem, de 1941."),
            ("Como desfazer a transformação?", "Batismo, nome de batismo, ferir a criatura, sal e água corrente são as formas mais citadas."),
        ],
        ["rituais-para-virar-lobisomem", "lobisomem-mordida", "lobisomem-lua-cheia"],
    ),
    _A(
        "filhote-de-lobo",
        "Filhote de lobo: como é, quanto pesa e como vive",
        "Filhote de lobo: características, peso, alimentação e cuidados",
        "Filhote de lobo: características, quanto pesa ao nascer, desenvolvimento, alimentação, o papel da matilha e a diferença para filhote de cão.",
        ["filhote de lobo", "filhote de lobo características", "filhote de lobo peso", "lobo filhote", "filhote de lobo e cachorro diferença"],
        (
            "Como é um filhote de lobo?",
            "O filhote de lobo nasce cego, surdo e com cerca de 300 a 500 gramas. Fica na toca nas primeiras semanas, mama por dois a três meses e começa a comer carne regurgitada pela mãe e pelos adultos da matilha.",
        ),
        [
            ("Nascimento e primeiras semanas", [
                "<p>Os filhotes de lobo nascem na primavera, em tocas ou covas cavadas pela mãe. Em geral são de <strong>quatro a seis filhotes</strong> por ninhada. Eles nascem cegos, surdos e quase sem pelagem, com cerca de 300 a 500 gramas, e dependem completamente da mãe.</p>",
                "<p>Nas duas primeiras semanas, ficam amontoados para manter o calor. A mãe raramente sai da toca, e o pai e os outros adultos da matilha levam comida. Os olhos abrem por volta da segunda semana; a audição começa a funcionar em seguida.</p>",
            ]),
            ("Desenvolvimento do filhote", [
                "<p>Aos três ou quatro meses, os filhotes saem da toca e passam a acompanhar a matilha. Começam a comer carne e a brincar de caçar: perseguir um ao outro, morder gravetos e disputar restos de presa. O peso aumenta rápido: um filhote pode chegar a 15 ou 20 kg perto dos seis meses.</p>",
                "<p>Aos seis a oito meses, já caçam com os adultos. A maturidade sexual chega aos dois anos, e o tamanho adulto fica entre 30 e 55 kg para o lobo-cinzento. O filhote que sobrevive aprende o lugar dele na <a href='./o-lobo-como-simbolo-de-lealdade-e-de-matilha.html'>matilha</a>.</p>",
            ]),
            ("Filhote de lobo e filhote de cachorro", [
                "<p>Os dois são parecidos e fáceis de confundir. O filhote de lobo tem focinho mais largo, patas maiores, orelhas mais curtas e arredondadas e olhos amarelados. O cão doméstico tem focinho mais fino e comportamento muito mais dependente de pessoas.</p>",
                "<p>A diferença principal não é visual, é de desenvolvimento: o cão mantém por toda a vida traços juvenis que o lobo perde. Filhotes de lobo criados por humanos ficam desconfiados e difíceis de socializar depois dos primeiros meses. Para a comparação completa, leia <a href='./lobo-ou-cachorro-qual-e-mais-forte.html'>lobo ou cachorro: qual é mais forte?</a></p>",
            ]),
            ("Filhote de lobo na lenda e na ficção", [
                "<p>Na mitologia, o filhote aparece em histórias de origem: <a href='./romulo-e-remo-os-gemeos-criados-pela-loba.html'>Rômulo e Remo</a> mamam na loba; <a href='./asena-e-o-menino-criado-pela-loba.html'>Asena</a> nutre o ancestral turco. Na fantasia, filhotes de lobo gigante são criados por personagens e crescem como guardiões.</p>",
                "<p>Em <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, o lobo é o símbolo do universo e <a href='./o-primeiro-lobo.html'>o primeiro lobo</a> é a figura central do Reino dos Lobos. Veja também <a href='./lobo-cinzento.html'>lobo-cinzento</a> e <a href='./lobo-guara.html'>lobo-guará</a>.</p>",
            ]),
        ],
        [
            ("Quantos filhotes o lobo tem por ninhada?", "Em geral de quatro a seis filhotes, uma vez por ano, na primavera."),
            ("Quanto pesa um filhote de lobo ao nascer?", "Cerca de 300 a 500 gramas."),
            ("Filhote de lobo pode ser criado em casa?", "Não é recomendado e é controlado por lei em muitos países. O filhote mantém instintos selvagens e sofre em ambiente doméstico."),
            ("Qual a diferença entre filhote de lobo e de cachorro?", "Focinho, patas e orelhas maiores, olhos amarelados e desenvolvimento mais precoce; o lobo também é muito mais desconfiado."),
        ],
        ["lobo-cinzento", "lobo-ou-cachorro-qual-e-mais-forte", "o-primeiro-lobo"],
    ),
    _A(
        "uivo-do-lobo",
        "Uivo do lobo: por que o lobo uiva e o que o uivo significa",
        "Uivo do lobo: por que o lobo uiva e o que significa",
        "Por que o lobo uiva? Veja como funciona o uivo, quando ele acontece, como a matilha se comunica, mitos sobre o uivo para a lua e o que a ciência já descobriu.",
        ["uivo do lobo", "por que o lobo uiva", "lobo uiva para a lua", "uivo lobo significado", "comunicação dos lobos"],
        (
            "Por que o lobo uiva?",
            "O lobo uiva para se comunicar com a matilha a distância: reunir o grupo, marcar território e avisar sobre perigo. O uivo viaja vários quilômetros e não tem relação com a lua — o lobo uiva de dia e de noite.",
        ),
        [
            ("Como funciona o uivo", [
                "<p>O <strong>uivo</strong> é uma vocalização longa, aguda e sustentada que pode ser ouvida a quilômetros de distância. O lobo produz o som com a boca aberta, o pescoço esticado e o controle do ar na garganta. Cada indivíduo tem uma voz reconhecível pela matilha.</p>",
                "<p>O uivo não é um grito de ataque. Ele serve para <strong>reunir o grupo</strong> antes da caçada, avisar onde estão os membros da matilha e marcar território diante de outros lobos. Um uivo isolado costuma ser respondido por outro, num “coro” que ajuda a localizar o bando.</p>",
            ]),
            ("O lobo uiva para a lua?", [
                "<p>A imagem do lobo uivando para a lua é bonita e antiga, mas não tem base científica. O lobo uiva em qualquer hora e em qualquer fase da lua. A lua é só o fundo do céu noturno — não existe relação entre a fase da lua e a frequência do uivo.</p>",
                "<p>A confusão nasce da coincidência: o lobo é mais ativo à noite e à alvorada, e a lua cheia ilumina o cenário. A crença de que a lua provoca transformações é ainda mais recente e veio do cinema. Para entender essa parte, leia <a href='./o-lobo-e-a-lua-por-que-a-associacao-existe.html'>o lobo e a lua</a> e <a href='./lobisomem-lua-cheia.html'>lobisomem e lua cheia</a>.</p>",
            ]),
            ("Outros sons da matilha", [
                "<p>Além do uivo, o lobo usa um repertório rico: o <strong>ro snardo</strong> (um grunhido grave de aviso), o <strong>ganido</strong> (chamado dos filhotes), o <strong>latido curto</strong> (alerta), e o <strong>uivo coletivo</strong>, quando a matilha canta junta para marcar presença.</p>",
                "<p>Combinado com a linguagem corporal e o cheiro, esse repertório sustenta a vida social da matilha. Em <a href='./a-matilha-como-rede-descentralizada.html'>a matilha como rede descentralizada</a> você vê como a comunicação distribui as decisões do grupo — e por que o mito do lobo alfa está ultrapassado.</p>",
            ]),
            ("O uivo na cultura", [
                "<p>Na mitologia e no folclore, o uivo é sinal de presságio, de chamado e de luto. Os povos indígenas das Américas associam o lobo à família e ao cuidado; na tradição nórdica, os lobos que perseguem o sol e a lua uivam no horizonte. No cinema, o uivo virou a marca sonora do lobisomem.</p>",
                "<p>Em <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, o lobo é o símbolo da pergunta que a humanidade esqueceu. O uivo, aqui, funciona como imagem de chamado e de memória. Veja também <a href='./lobos-e-a-linguagem-das-maquinas.html'>lobos e a linguagem das máquinas</a> e <a href='./lobo-cinzento.html'>lobo-cinzento</a>.</p>",
            ]),
        ],
        [
            ("Por que o lobo uiva à noite?", "O lobo é mais ativo à noite e à alvorada, e o uivo se propaga melhor no ar frio. Ele também uiva de dia."),
            ("O lobo uiva para a lua?", "Não. O uivo não tem relação com a lua; a imagem é folclórica e estética."),
            ("O que o uivo significa?", "Reunir a matilha, marcar território e avisar sobre perigo. Pode ser ouvido a quilômetros."),
            ("Qual a diferença entre uivo e latido?", "O uivo é longo e serve para comunicação a distância; o latido é curto e funciona como alerta."),
        ],
        ["o-lobo-e-a-lua-por-que-a-associacao-existe", "a-matilha-como-rede-descentralizada", "lobo-cinzento"],
    ),
    _A(
        "lobo-cinzento-em-extincao",
        "Lobo-cinzento em extinção? População, ameaças e conservação",
        "Lobo-cinzento em extinção? População, ameaças e conservação",
        "O lobo-cinzento está em extinção? Veja o estado de conservação, população estimada, ameaças, reintroduções em parques e o que o lobo voltar às terras significa.",
        ["lobo-cinzento em extinção", "lobo cinzento população", "lobo em extinção", "lobo cinzento ameaças", "conservação do lobo"],
        (
            "O lobo-cinzento está em extinção?",
            "O lobo-cinzento não está extinto: a espécie é classificada como pouco preocupante (LC) pela IUCN. Mas várias subespécies e populações locais estão em risco, como o lobo-vermelho e o lobo-mexicano. As ameaças são caça, perda de habitat e conflito com pecuaristas.",
        ),
        [
            ("O estado de conservação", [
                "<p>O <a href='./lobo-cinzento.html'>lobo-cinzento</a> (<em>Canis lupus</em>) é o maior cão selvagem do mundo e tem distribuição ampla no Hemisfério Norte. A União Internacional para a Conservação da Natureza (IUCN) avalia a espécie como <strong>pouco preocupante</strong>, porque a população global é grande e está presente em muitos países.</p>",
                "<p>Esse quadro geral esconde problemas locais sérios. Algumas subespécies, como o <a href='./o-lobo-vermelho-e-o-sudeste-dos-estados-unidos.html'>lobo-vermelho</a> e o <a href='./o-lobo-mexicano-e-o-fim-do-lobo-selvagem-no-mexico.html'>lobo-mexicano</a>, estão em perigo crítico. O <a href='./lobo-iberico.html'>lobo-ibérico</a> é protegido, mas pequeno e ameaçado. O <a href='./o-ultimo-lobo-da-inglaterra.html'>último lobo da Inglaterra</a> foi morto no século XVI.</p>",
            ]),
            ("As principais ameaças", [
                "<p>As ameaças ao lobo são antigas e conhecidas. A <strong>caça</strong> e a perseguição por causa do gado mataram milhares de animais ao longo dos séculos. A <strong>perda de habitat</strong> fragmentou populações. Os <strong>atropelamentos</strong> e as doenças transmitidas por cães domésticos também pesam.</p>",
                "<p>Há ainda o conflito com pecuaristas: o lobo ataca ovelhas e bezerros, e a resposta é muitas vezes a morte do animal. Programas de compensação, cercas elétricas, cães de guarda e o pagamento por prejuízo têm reduzido o conflito em vários países.</p>",
            ]),
            ("Reintrodução e retorno", [
                "<p>O caso mais famoso é Yellowstone, nos Estados Unidos: os lobos foram reintroduzidos em 1995 e mudaram o comportamento de cervos e alces, ajudando a recuperar vegetação ribeirinha. Na Europa, o lobo voltou naturalmente à Alemanha, à França e à Itália, e hoje vive perto de cidades.</p>",
                "<p>A volta do lobo divide opiniões. Para ambientalistas, é sinal de ecossistema saudável; para criadores, é prejuízo. O debate aparece em <a href='./de-extincao-e-o-lobo-que-voltaria.html'>de extinção e o lobo que voltaria</a> e em <a href='./lobos-clonados-ficcao-e-realidade.html'>lobos clonados: ficção e realidade</a>.</p>",
            ]),
            ("O lobo no Brasil e o lobo-guará", [
                "<p>O Brasil não tem lobo-cinzento selvagem. O que existe aqui é o <a href='./lobo-guara.html'>lobo-guará</a>, uma espécie diferente, com pernas longas e juba dourada, ameaçada pela agropecuária e por atropelamentos. Ele também é chamado de lobo-de-crínio e é o maior canídeo da América do Sul.</p>",
                "<p>Em <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, o lobo é símbolo de memória e de pergunta. Para entender o animal real, veja <a href='./lobo-cinzento.html'>lobo-cinzento</a> e <a href='./lobo-cinzento-em-extincao.html'>lobo-cinzento em extinção</a>.</p>",
            ]),
        ],
        [
            ("O lobo-cinzento está em extinção?", "A espécie é classificada como pouco preocupante pela IUCN, mas várias subespécies e populações locais estão em risco."),
            ("Quantos lobos existem no mundo?", "A população global é estimada em algumas centenas de milhares de indivíduos, com grandes variações por região."),
            ("Existe lobo no Brasil?", "Não existe lobo-cinzento selvagem no Brasil. O maior canídeo da América do Sul é o lobo-guará."),
            ("Por que o lobo foi extinto em vários países?", "Pela caça, pela perseguição ligada ao gado e pela perda de habitat."),
        ],
        ["lobo-cinzento", "lobo-guara", "de-extincao-e-o-lobo-que-voltaria"],
    ),
    _A(
        "livros-de-lobisomem",
        "Livros de lobisomem: os melhores romances, contos e fantasia",
        "Livros de lobisomem: melhores romances, contos e fantasia",
        "Livros de lobisomem: do folclore aos romances modernos, passando por clássicos do terror, fantasia urbana e ficção científica. Veja o que ler e onde encontrar.",
        ["livros de lobisomem", "melhores livros de lobisomem", "romance de lobisomem", "lobisomem na literatura", "conto de lobisomem"],
        (
            "Quais são os melhores livros de lobisomem?",
            "Entre os mais lembrados estão O Lobisomem de Paris, de Guy Endore; The Wolf's Hour, de Robert McCammon; os contos de Angela Carter; e a série Crônicas dos Lobos, de Anne Rice. No Brasil, o folclore do lobisomem aparece em contos e em estudos de Câmara Cascudo.",
        ),
        [
            ("Clássicos e precursores", [
                "<p>A literatura de lobisomem começa antes do romance moderno. O mito de <a href='./licaao-de-arcadia-a-origem-grega-do-lobisomem.html'>Licaão</a>, em Ovídio, é a origem grega. Na Idade Média, relatos de julgamentos e crônicas alimentaram o imaginário, e o <em>Satyricon</em>, de Petrônio, guarda um dos relatos mais antigos de transformação.</p>",
                "<p>No século XIX, o conto gótico deu forma à criatura: <em>O Lobisomem</em> de George W. M. Reynolds, <em>Hugues, o Lobisomem</em> de Sutherland Menzies e o poema <em>Bisclavret</em>, de Marie de France, são referências. No Brasil, o lobisomem aparece no regionalismo e nas recolhas de folclore.</p>",
            ]),
            ("Terror e fantasia moderna", [
                "<p>O século XX transformou o lobisomem em personagem de terror e fantasia. <em>O Lobisomem de Paris</em> (1933), de Guy Endore, é um marco. <em>The Wolf's Hour</em> (1988), de Robert McCammon, mistura lobisomem e espionagem na Segunda Guerra. <em>Mongrels</em>, de Stephen Graham Jones, traz uma família de lobisomens na estrada.</p>",
                "<p>Na fantasia urbana, a figura ganhou séries populares, com matilhas, alfas e política entre clãs. A obra de Anne Rice e a de Patricia Briggs são exemplos. O tema dialoga com <a href='./lobisomem-na-ficcao-cientifica.html'>lobisomem na ficção científica</a> e com <a href='./lobisomem-ou-vampiro-quem-e-mais-forte.html'>lobisomem ou vampiro</a>.</p>",
            ]),
            ("Contos e poesia", [
                "<p>Os contos de fadas são o território mais antigo do lobo na literatura. <em>Chapeuzinho Vermelho</em>, <em>Os Três Porquinhos</em> e as fábulas de Esopo usam o lobo como aviso e como espelho do medo. Angela Carter, em <em>A Câmara Sangrenta</em>, reescreveu esses contos com uma loba que não é só vítima.</p>",
                "<p>No Brasil, o lobo aparece em contos populares recolhidos por Câmara Cascudo e em autores regionais. Para o leitor que quer o panorama do símbolo, veja <a href='./o-lobo-nos-contos-de-fadas-o-que-o-simbolo-ensina.html'>o lobo nos contos de fadas</a>.</p>",
            ]),
            ("Onde encontrar e o que ler no Brasil", [
                "<p>Muitos títulos de domínio público estão disponíveis em bibliotecas digitais. Para quem lê em português, há também a produção nacional: <a href='./livro-de-fantasia-com-lobos.html'>livro de fantasia com lobos</a> e <a href='./livro-de-ficcao-cientifica-brasileiro-2026.html'>ficção científica brasileira de 2026</a> são bons pontos de partida.</p>",
                "<p><a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, de LUXORION, é um romance de ficção científica e fantasia em que o lobo é o símbolo central. A leitura é gratuita no navegador, em <a href='../livro.html'>livro.html</a>. Veja também <a href='./livros-parecidos-com-wolfrealm.html'>livros parecidos com WolfRealm</a>.</p>",
            ]),
        ],
        [
            ("Qual o melhor livro de lobisomem para começar?", "O Lobisomem de Paris, de Guy Endore, é um clássico acessível. Para terror contemporâneo, Mongrels, de Stephen Graham Jones."),
            ("Existe livro de lobisomem no Brasil?", "Sim, em contos regionais, em recolhas de folclore e em romances de fantasia e ficção científica."),
            ("Lobisomem aparece em contos de fadas?", "Sim. Chapeuzinho Vermelho e Os Três Porquinhos usam o lobo como ameaça e como aviso."),
            ("Onde ler WolfRealm — A Origem?", "Grátis no navegador, em realsociety.dev.br/livro.html."),
        ],
        ["livro-de-fantasia-com-lobos", "livros-parecidos-com-wolfrealm", "o-lobo-nos-contos-de-fadas-o-que-o-simbolo-ensina"],
    ),
    _A(
        "filmes-de-lobisomem",
        "Filmes de lobisomem: os melhores e onde assistir",
        "Filmes de lobisomem: os melhores, clássicos e modernos",
        "Filmes de lobisomem: os clássicos do terror, os anos 1980, o cinema moderno e séries. Veja os títulos mais importantes e por que cada um importa.",
        ["filmes de lobisomem", "melhores filmes de lobisomem", "filme lobisomem clássico", "lobisomem cinema", "filme de lobisomem terror"],
        (
            "Quais são os melhores filmes de lobisomem?",
            "Os mais lembrados são O Lobisomem (1941), O Grito de Horror (1981), Um Lobisomem Americano em Londres (1981), A Hora do Lobisomem (1985), Dog Soldiers (2002) e Lobisomem (2010).",
        ),
        [
            ("O clássico que criou as regras", [
                "<p><em>O Lobisomem</em> (<em>The Wolf Man</em>, 1941), dirigido por George Waggner e estrelado por Lon Chaney Jr., é o filme que fixou a lua cheia como gatilho e a prata como arma. O roteiro de Curt Siodmak inventou o poema “Even a man who is pure in heart...” e criou a imagem que o cinema repete até hoje.</p>",
                "<p>Antes dele, o cinema mudo já tinha lobisomens, e <em>Werewolf of London</em> (1935) foi o primeiro longa sonoro do tema. Mas foi o filme de 1941 que virou referência. Para a origem da crença, veja <a href='./lobisomem-lua-cheia.html'>lobisomem e lua cheia</a>.</p>",
            ]),
            ("Os anos 1980", [
                "<p>Os anos 1980 reinventaram o gênero com efeitos especiais. <em>O Grito de Horror</em> (<em>The Howling</em>, 1981), de Joe Dante, trouxe a transformação longa e a criatura híbrida. <em>Um Lobisomem Americano em Londres</em> (1981), de John Landis, virou cult com a cena de transformação mais famosa do cinema e um humor negro afiado.</p>",
                "<p><em>A Hora do Lobisomem</em> (<em>Silver Bullet</em>, 1985), baseado em Stephen King, mistura terror e amizade. <em>Teen Wolf</em> (1985) levou o lobisomem para a comédia adolescente e abriu caminho para séries e desenhos.</p>",
            ]),
            ("O cinema moderno e as séries", [
                "<p><em>Dog Soldiers</em> (2002), de Neil Marshall, coloca soldados contra lobisomens em uma casa isolada. <em>Lobisomem</em> (<em>The Wolfman</em>, 2010), de Joe Johnston, trouxe visual gótico. Em <em>O Homem Lobo</em> (2018), de Leigh Whannell, o lobisomem vira metáfora de abuso e perda.</p>",
                "<p>Na televisão, o tema aparece em séries de fantasia urbana e em animações. <em>O Lobisomem</em> e as criaturas de lobo também povoam jogos e quadrinhos. Para comparar, leia <a href='./wolfrealm-filme-ou-serie.html'>WolfRealm: filme ou série?</a> e <a href='./lobisomem-ou-vampiro-quem-e-mais-forte.html'>lobisomem ou vampiro</a>.</p>",
            ]),
            ("Por que o lobisomem funciona no cinema", [
                "<p>O lobisomem é o monstro do corpo: a transformação mostra a luta entre o que somos e o que tememos ser. O cinema usa isso para falar de puberdade, raiva, doença e perda de controle. A lua cheia e a prata dão ao público um relógio e uma regra — e toda boa história de terror precisa de uma regra.</p>",
                "<p>Em <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, o lobo é símbolo de memória e de pergunta, e o universo pode render tanto filme quanto série. Veja <a href='./wolfrealm-filme-ou-serie.html'>WolfRealm: filme ou série?</a> e <a href='./lobisomem-origem.html'>origem do lobisomem</a>.</p>",
            ]),
        ],
        [
            ("Qual foi o primeiro filme de lobisomem?", "Werewolf of London (1935) foi o primeiro longa sonoro do tema; o clássico que criou as regras é O Lobisomem (1941)."),
            ("Qual o melhor filme de lobisomem dos anos 1980?", "Um Lobisomem Americano em Londres (1981) e O Grito de Horror (1981) são os mais citados."),
            ("Onde assistir filmes de lobisomem?", "Em plataformas de streaming e em canais de TV por assinatura, conforme a disponibilidade regional."),
            ("Existe filme de lobisomem brasileiro?", "O tema aparece em produções independentes e em curtas, além de documentários sobre folclore."),
        ],
        ["lobisomem-lua-cheia", "lobisomem-origem", "wolfrealm-filme-ou-serie"],
    ),
    _A(
        "lobisomem-em-harry-potter",
        "Lobisomem em Harry Potter: quem é Fenrir Greyback e Remus Lupin",
        "Lobisomem em Harry Potter: Fenrir Greyback e Remus Lupin",
        "Lobisomem em Harry Potter: quem é Fenrir Greyback, quem é Remus Lupin, a diferença entre lobisomem e homem-lobo e o que a obra diz sobre preconceito.",
        ["lobisomem harry potter", "fenrir greyback", "remus lupin lobisomem", "lobisomem em harry potter", "homem-lobo harry potter"],
        (
            "Quem é o lobisomem em Harry Potter?",
            "Os dois personagens principais são Remus Lupin, professor de Defesa Contra as Artes das Trevas e lobisomem que lida com a condição, e Fenrir Greyback, lobisomem que ataca crianças e serve a Voldemort. Lupin é tratado com humanidade; Greyback é o retrato do preconceito.",
        ),
        [
            ("Remus Lupin: o lobisomem professor", [
                "<p><strong>Remus Lupin</strong> aparece em <em>O Prisioneiro de Azkaban</em> (1999) como professor de Defesa Contra as Artes das Trevas. Ele foi mordido na infância pelo lobisomem Fenrir Greyback, em represália ao pai, e vive a licantropia como uma condição que esconde da maioria.</p>",
                "<p>Lupin é um dos personagens mais queridos da série: paciente, justo e consciente do próprio perigo. Ele bebe a Poção do Lobisomem para controlar a transformação e, graças aos amigos, aprende a viver em forma de lobo sem atacar pessoas. A história dele mostra a licantropia como metáfora de estigma e de doença crônica.</p>",
            ]),
            ("Fenrir Greyback: o lobo do mal", [
                "<p><strong>Fenrir Greyback</strong> é o lobisomem que ataca por prazer e serve a Voldemort. Ele morde crianças de propósito para criar mais lobisomens e usa a condição como arma. Na Batalha de Hogwarts, é um dos personagens mais brutais da série.</p>",
                "<p>O nome não é acaso: <em>Fenrir</em> é o <a href='./fenrir.html'>lobo gigante da mitologia nórdica</a>. Greyback representa o lado do medo e do preconceito — a ideia de que o lobisomem é sempre um monstro. A série usa os dois personagens para dizer o contrário: a criatura é o que a sociedade faz dela.</p>",
            ]),
            ("A regra da transformação na obra", [
                "<p>Em Harry Potter, a licantropia é transmitida pela mordida de um lobisomem em forma de lobo. A transformação acontece na lua cheia, e a pessoa perde a consciência humana durante o processo. A Poção do Lobisomem, criada por Damocles Belby, permite que o paciente mantenha a mente humana transformado.</p>",
                "<p>O preconceito contra lobisomens é parte do mundo bruxo: eles enfrentam dificuldade para conseguir emprego e são tratados como cidadãos de segunda classe. A série usa isso para falar de discriminação, um debate que aparece em <a href='./licantropia.html'>licantropia</a> e em <a href='./a-licantropia-na-psiquiatria.html'>a licantropia na psiquiatria</a>.</p>",
            ]),
            ("Lobisomem e WolfRealm", [
                "<p>Em <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, o lobo não é maldição nem doença: é símbolo de memória, de pergunta e de resistência. A obra de LUXORION dialoga com a mesma pergunta que Harry Potter levanta — o que uma sociedade faz com quem é diferente.</p>",
                "<p>Para comparar, leia <a href='./o-lobo-nos-videogames-e-na-cultura-pop.html'>lobo na cultura pop</a> e <a href='./livros-de-lobisomem.html'>livros de lobisomem</a>. Se você gosta de fantasia com lobos, veja <a href='./livro-de-fantasia-com-lobos.html'>livro de fantasia com lobos</a>.</p>",
            ]),
        ],
        [
            ("Quem é o lobisomem em Harry Potter?", "Remus Lupin é o lobisomem professor; Fenrir Greyback é o lobisomem que serve a Voldemort."),
            ("Quem mordeu Lupin?", "Fenrir Greyback, quando Lupin era criança, em represália ao pai dele."),
            ("O que é a Poção do Lobisomem?", "Uma poção que permite ao lobisomem manter a mente humana durante a transformação na lua cheia."),
            ("Lobisomem em Harry Potter vira na lua cheia?", "Sim. A transformação é obrigatória na lua cheia e transmitida por mordida."),
        ],
        ["licantropia", "fenrir", "o-lobo-nos-videogames-e-na-cultura-pop"],
    ),
    _A(
        "lobo-solitario",
        "Lobo solitário: o que é, por que existe e o mito do alfa",
        "Lobo solitário: o que é, por que existe e o mito do alfa",
        "Lobo solitário existe? Veja por que um lobo vive sozinho, como ele sobrevive, o que a ciência diz sobre o mito do alfa e o simbolismo do lobo solitário.",
        ["lobo solitário", "lobo sozinho", "lobo solitário existe", "lobo alfa mito", "lobo solitário significado"],
        (
            "Existe lobo solitário?",
            "Sim. Um lobo solitário é geralmente um indivíduo que deixou a matilha, muitas vezes um jovem em dispersão ou um animal idoso. Ele sobrevive caçando presas menores ou restos e pode formar uma nova matilha se encontrar um par.",
        ),
        [
            ("O que é um lobo solitário", [
                "<p>O <strong>lobo solitário</strong> é um lobo que vive fora da matilha por um período. A matilha é a unidade básica da vida do lobo — um grupo familiar de pais e filhotes —, mas nem todo animal passa a vida nela. Jovens deixam o grupo ao chegar à idade adulta para procurar território e par.</p>",
                "<p>Na dispersão, o lobo pode andar centenas de quilômetros. Nessa fase, ele vive sozinho, evita áreas ocupadas por outras matilhas e sobrevive com presas menores, carniça e restos. Se encontra outro lobo solitário do sexo oposto, pode formar um novo casal e uma nova matilha.</p>",
            ]),
            ("O que come um lobo solitário", [
                "<p>Sem a força do grupo, o lobo solitário não derruba um alce. Ele caça lebres, roedores, aves, cervos jovens e animais feridos, além de comer carniça. Por isso tende a se aproximar de áreas de criação de gado — e é aí que nasce o conflito com pecuaristas.</p>",
                "<p>O lobo solitário é mais vulnerável a atropelamentos, doenças e ataques de outras matilhas. A vida solitária é, em geral, uma fase de transição, não um estilo de vida permanente. Veja como o grupo funciona em <a href='./a-matilha-como-rede-descentralizada.html'>a matilha como rede descentralizada</a>.</p>",
            ]),
            ("O mito do lobo alfa", [
                "<p>A imagem do <strong>lobo alfa</strong> que domina a matilha pela força não corresponde à biologia atual. O conceito nasceu do estudo de lobos em cativeiro, nos anos 1940, e foi corrigido pelo próprio pesquisador que o popularizou, L. David Mech. Na natureza, a matilha é uma <strong>família</strong>: os pais cuidam dos filhotes, e a liderança é mais cooperativa do que hierárquica.</p>",
                "<p>O mito do alfa virou metáfora de liderança e de masculinidade em livros e cursos, mas é uma distorção. Para o debate completo, leia <a href='./o-mito-do-lobo-alfa-e-a-matilha-como-metafora-social.html'>o mito do lobo alfa</a>.</p>",
            ]),
            ("O lobo solitário como símbolo", [
                "<p>Na cultura, o lobo solitário representa independência, exílio e resistência. Aparece em filmes, em músicas e em tatuagens, sempre como a figura que não se encaixa no grupo. Na ficção científica, ele é o forasteiro que traz uma verdade incômoda para a comunidade.</p>",
                "<p>Em <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a>, Kael é um arquivista que trabalha sozinho nas camadas esquecidas da Rede Global — o que faz dele, em parte, um lobo solitário em busca de uma matilha. Veja <a href='./quem-e-kael.html'>quem é Kael</a> e <a href='./o-lobo-como-simbolo-de-exilio-e-de-fronteira.html'>o lobo como símbolo de exílio</a>.</p>",
            ]),
        ],
        [
            ("Existe lobo solitário?", "Sim. Costuma ser um jovem em dispersão ou um lobo idoso que deixou a matilha."),
            ("Qual a diferença entre lobo solitário e alfa?", "O solitário vive fora do grupo; o alfa é um conceito antigo e criticado, baseado em estudos de cativeiro."),
            ("Como o lobo solitário sobrevive?", "Caçando presas menores, comendo carniça e evitando territórios de outras matilhas."),
            ("O lobo solitário pode formar matilha?", "Sim, se encontrar um par e estabelecer território."),
        ],
        ["a-matilha-como-rede-descentralizada", "o-mito-do-lobo-alfa-e-a-matilha-como-metafora-social", "quem-e-kael"],
    ),
    _A(
        "lobisomem-rpg",
        "Lobisomem em RPG de mesa: como jogar, criar e narrar",
        "Lobisomem em RPG de mesa: como jogar, criar e narrar",
        "Lobisomem em RPG de mesa: regras clássicas, como criar um personagem lobisomem, ideias de história, maldição com custo e dicas para narrar terror com lobos.",
        ["lobisomem rpg", "lobisomem rpg de mesa", "personagem lobisomem rpg", "como jogar de lobisomem rpg", "lobisomem tormenta rpg"],
        (
            "Como jogar de lobisomem em RPG de mesa?",
            "Escolha um sistema (de fantasia, terror ou investigação), combine com o mestre a origem da transformação e o gatilho, e transforme a maldição em custo: fome, perda de controle ou segredo. A regra de ouro é que a transformação crie problemas, não só bônus de força.",
        ),
        [
            ("Sistemas e regras clássicas", [
                "<p>O lobisomem aparece em quase todo RPG de horror e fantasia. Em sistemas genéricos, ele costuma ser uma <strong>maldição</strong> ou um <strong>traço de personagem</strong>: ganha força, garras e sentidos aguçados, e paga com perda de controle na lua cheia, fome ou incapacidade de falar. Em jogos de investigação, como chamados de terror, a licantropia é um segredo que ameaça a sanidade e a relação com o grupo.</p>",
                "<p>Há também jogos dedicados ao tema, em que a mesa é sobre a matilha, o território e a caça. Independentemente do sistema, funcionam melhor as regras em três camadas: <strong>gatilho</strong> (o que provoca a transformação), <strong>benefício</strong> (o que o lobo ganha) e <strong>custo</strong> (o que a humanidade perde).</p>",
            ]),
            ("Como criar um personagem lobisomem", [
                "<p>Antes da ficha, responda três perguntas. <strong>Como a maldição chegou?</strong> Mordida, sétimo filho, pacto, experimento. <strong>O que provoca a transformação?</strong> Lua cheia, raiva, ferimento, noite, um nome. <strong>O que o personagem quer?</strong> Cura, controle, vingança ou aceitação.</p>",
                "<p>O segredo é dar um conflito que não se resolve só com dados. Um lobisomem que odeia a caça vira um problema de mesa; um que adora a caça e finge odiar vira drama. Anote o gatilho e o custo na ficha e cobre do mestre que os use em cena.</p>",
            ]),
            ("Ideias de história para a mesa", [
                "<p><strong>1. O sétimo filho:</strong> o grupo é contratado para padrinho de uma criança do interior, mas a família tem outro plano.</p>",
                "<p><strong>2. A matilha como pária:</strong> na cidade, lobos e humanos vivem em trégua frágil; um assassinato ameaça a paz.</p>",
                "<p><strong>3. O arquivo:</strong> um arquivista descobre registros de sumiços com a mesma marca de mordida — e o grupo precisa decidir o que fazer com a verdade.</p>",
                "<p><strong>4. A noite do experimento:</strong> um laboratório testa uma cura, e os efeitos colaterais aparecem na lua cheia.</p>",
                "<p>Essas sementes combinam com <a href='./o-que-e-wolfrealm.html'>WolfRealm — A Origem</a> e com <a href='./lobisomem-na-ficcao-cientifica.html'>lobisomem na ficção científica</a>.</p>",
            ]),
            ("Dicas para narrar terror com lobos", [
                "<p>Mostre o rastro antes do corpo: pegadas, pelo, uivo longe, animal morto sem explicação. Esconda a transformação até o momento em que ela custa algo. Use a lua cheia como prazo, não como cenário. E dê ao jogador a chance de escolher entre a fera e a pessoa — o medo maior, no RPG, é a escolha.</p>",
                "<p>Para a mesa de fantasia, use a mitologia real: <a href='./fenrir.html'>Fenrir</a>, <a href='./licaao-de-arcadia-a-origem-grega-do-lobisomem.html'>Licaão</a>, a <a href='./lupercalia-a-festa-romana-em-que-o-lobo-era-celebrado.html'>Lupercália</a> e os <a href='./rituais-para-virar-lobisomem.html'>rituais</a> do folclore. O que é real nas fontes é mais estranho do que a regra inventada.</p>",
            ]),
        ],
        [
            ("Qual o melhor sistema para jogar de lobisomem?", "Depende do tom: sistemas de horror e investigação tratam a maldição como segredo e custo; jogos de fantasia e de matilha focam território e caça."),
            ("Como criar um personagem lobisomem?", "Defina origem da maldição, gatilho, benefício, custo e objetivo. O conflito entre fera e pessoa é o que sustenta a mesa."),
            ("Lobisomem em RPG é muito forte?", "Só se o mestre der só bônus. O equilíbrio vem do custo: perder controle, expor o segredo, ferir aliados."),
            ("Ideia de campanha com lobisomem?", "O sétimo filho, a matilha pária na cidade, o arquivo de sumiços e o experimento de cura são boas sementes."),
        ],
        ["lobisomem-na-ficcao-cientifica", "ritis", "o-primeiro-lobo"],
    ),
]

# Corrige o link acidental do último artigo (mantém dados limpos).
for _a in ARTICLES:
    if _a["slug"] == "lobisomem-rpg":
        _a["related"] = ["lobisomem-na-ficcao-cientifica", "licaao-de-arcadia-a-origem-grega-do-lobisomem", "o-primeiro-lobo"]


# ======================================================================
# HUB DE PERGUNTAS FREQUENTES (FAQ longo com links internos)
# ======================================================================
FAQ_HUB = {
    "slug": "perguntas-frequentes-lobos",
    "title": "Perguntas sobre lobos, lobisomens e licantropia",
    "seo_title": "Perguntas sobre lobos e lobisomens: respostas curtas e diretas",
    "desc": "Respostas curtas para as perguntas mais comuns sobre lobos, lobisomens, licantropia, folclore e WolfRealm — cada resposta liga ao artigo completo.",
    "sections": [
        {
            "id": "lobisomem",
            "title": "Lobisomem e folclore",
            "intro": "As dúvidas mais buscadas sobre a criatura, com resposta direta e link para o artigo completo.",
            "items": [
                ("O que é um lobisomem?", "É, no folclore, uma pessoa que se transforma em lobo. A crença vem da Europa e chegou ao Brasil com os portugueses.", "lobisomem"),
                ("Lobisomem é real?", "Não há evidência científica de transformação física. A crença é real como fenômeno cultural e histórico.", "lobisomem-e-real"),
                ("Qual é a origem do lobisomem?", "O mito de Licaão na Grécia, a Lupercália em Roma e o folclore europeu são as raízes mais citadas.", "lobisomem-origem"),
                ("Lobisomem vira na lua cheia?", "A lua cheia obrigatória é invenção do cinema, popularizada pelo filme O Lobisomem, de 1941.", "lobisomem-lua-cheia"),
                ("Mordida de lobisomem transmite?", "Na ficção moderna, sim. No folclore antigo, a maldição era hereditária ou por castigo, não por mordida.", "lobisomem-mordida"),
                ("Como virar lobisomem?", "No folclore: sétimo filho, castigo, pele de lobo ou quebra de tabu. Na ficção: mordida. Na vida real, não existe.", "como-virar-lobisomem"),
                ("Quem vira lobisomem no Brasil?", "O sétimo filho homem, ou o sétimo filho de sete filhos homens, segundo a versão mais comum.", "lobisomem-no-brasil"),
                ("Como quebrar a maldição?", "Batismo, nome de batismo, ferir a criatura, sal, água benta e água corrente.", "rituais-para-virar-lobisomem"),
                ("Lobisomem pode ser mulher?", "Sim. A loba-mulher aparece no folclore europeu e em versões regionais; o simbolismo é de força e proteção.", "lobisomem-mulher"),
                ("Qual a diferença entre lobisomem e lobo?", "O lobo é o animal; o lobisomem é o humano que se transforma em lobo.", "lobisomem-ou-lobo-quem-e-mais-forte"),
                ("Lobisomem ou vampiro: quem é mais forte?", "Depende da tradição. O lobisomem tem força física e resistência; o vampiro tem velocidade, imortalidade e fraquezas específicas.", "lobisomem-ou-vampiro-quem-e-mais-forte"),
                ("Licantropia é real?", "Como sintoma psiquiátrico raro, o delírio de ser lobo é documentado; como transformação física, não.", "licantropia"),
            ],
        },
        {
            "id": "tipos",
            "title": "Tipos e nomes pelo mundo",
            "intro": "Como a mesma criatura recebe nomes diferentes conforme a região.",
            "items": [
                ("O que é lobizón?", "É o lobisomem da Argentina, do Uruguai e do Paraguai; a lenda é ligada ao sétimo filho homem.", "lobizon"),
                ("O que é lobishome?", "É o lobisomem da Galiza, com o mesmo sétimo filho e as mesmas formas de cura.", "lobishome"),
                ("O que é werewolf?", "É a palavra inglesa para lobisomem, de wer (homem) + wolf (lobo).", "werewolf"),
                ("O que é warg?", "É um lobo gigante da fantasia, do nórdico vargr; ficou famoso em Tolkien.", "warg"),
                ("O que é Lobizón na tradição portuguesa?", "A tradição portuguesa usa lobisomem e lobishome; o lobizón é a forma latino-americana.", "o-lobisomem-na-tradicao-portuguesa"),
                ("O que é o lobo-guará?", "É o maior canídeo da América do Sul. Não é lobo europeu, mas um parente de pernas longas e juba dourada.", "lobo-guara"),
                ("Qual a diferença entre lobo e cão-lobo?", "O cão-lobo é o híbrido entre cão doméstico e lobo; o lobo é selvagem.", "cao-lobo"),
            ],
        },
        {
            "id": "lobo",
            "title": "Lobo: biologia e comportamento",
            "intro": "Perguntas sobre o animal real — espécie, matilha, uivo e conservação.",
            "items": [
                ("Qual a diferença entre lobo e cachorro?", "O cão foi selecionado para viver com humanos; o lobo mantém instintos de caça, território e desconfiança.", "lobo-ou-cachorro-qual-e-mais-forte"),
                ("Lobo uiva para a lua?", "Não. O uivo é comunicação a distância e acontece em qualquer hora e fase da lua.", "uivo-do-lobo"),
                ("O lobo-cinzento está em extinção?", "A espécie é pouco preocupante, mas várias subespécies e populações locais estão em risco.", "lobo-cinzento-em-extincao"),
                ("Existe lobo solitário?", "Sim. Costuma ser um jovem em dispersão ou um animal idoso que deixou a matilha.", "lobo-solitario"),
                ("O que é o lobo alfa?", "É um conceito de estudos antigos em cativeiro, corrigido pela ciência: a matilha é uma família, não uma hierarquia de força.", "o-mito-do-lobo-alfa-e-a-matilha-como-metafora-social"),
                ("Como nasce um filhote de lobo?", "Cego, surdo e com 300 a 500 gramas, em ninhadas de quatro a seis filhotes na primavera.", "filhote-de-lobo"),
                ("O lobo-ibérico vive onde?", "No noroeste da Península Ibérica, em Portugal e na Espanha.", "lobo-iberico"),
                ("Qual o nome científico do lobo?", "Canis lupus, o lobo-cinzento.", "lupus"),
            ],
        },
        {
            "id": "cultura",
            "title": "Cultura, livros e filmes",
            "intro": "O lobo e o lobisomem na arte, na literatura e no cinema.",
            "items": [
                ("Quais são os melhores filmes de lobisomem?", "O Lobisomem (1941), Um Lobisomem Americano em Londres (1981), O Grito de Horror (1981) e Dog Soldiers (2002).", "filmes-de-lobisomem"),
                ("Quais são os melhores livros de lobisomem?", "O Lobisomem de Paris, The Wolf's Hour, Mongrels e os contos de Angela Carter.", "livros-de-lobisomem"),
                ("Quem é Fenrir?", "É o lobo gigante da mitologia nórdica, filho de Loki, que devora Odin no Ragnarök.", "fenrir"),
                ("Quem é Licaão?", "É o rei da Arcádia que, segundo o mito grego, foi transformado em lobo por Zeus.", "licaao-de-arcadia-a-origem-grega-do-lobisomem"),
                ("Qual a loba mais famosa da história?", "A lupa capitolina, que amamentou Rômulo e Remo segundo a lenda de Roma.", "a-lupa-capitolina-a-loba-que-virou-simbolo-de-roma"),
                ("Qual o significado do lobo?", "Força, lealdade, instinto, território, memória e o que não se deixa domesticar.", "lobo-significado-etimologia-simbolismo"),
                ("Lobisomem aparece em Harry Potter?", "Sim: Remus Lupin e Fenrir Greyback.", "lobisomem-em-harry-potter"),
                ("O que é um lobo-marinho?", "No Brasil, o nome é usado para mamíferos marinhos (focas e leões-marinhos) e para um peixe; não é o lobo terrestre.", "lobo-cinzento"),
            ],
        },
        {
            "id": "wolfrealm",
            "title": "WolfRealm — A Origem",
            "intro": "Perguntas sobre o livro de LUXORION e o universo do Reino dos Lobos.",
            "items": [
                ("O que é WolfRealm?", "É um romance de ficção científica e fantasia de LUXORION, publicado pela Realsociety, com leitura gratuita no navegador.", "o-que-e-wolfrealm"),
                ("Quem é Kael?", "É o protagonista: um arquivista da Megacidade Atlântica Sul que encontra o registro WOLFREALM_0001.", "quem-e-kael"),
                ("O que são os nove fragmentos?", "São nove trechos com letras e pistas que formam uma palavra de onze caracteres e apontam para a Porta 34.", "o-enigma-dos-fragmentos"),
                ("O que é a Última Letra?", "É a peça final do enigma de WolfRealm, tratada no site como descoberta do leitor.", "o-que-e-a-ultima-letra"),
                ("O que é a Porta 34?", "É a porta que falta na instrução dos Observadores: o prédio tem 33 portas, e a 34 só existe para quem compreende a pergunta.", "porta-34"),
                ("O que são os Doze Reinos?", "São os doze princípios do panteão de WolfRealm, cada um com sua Coroa, da luz primordial ao vazio.", "os-doze-reinos"),
                ("Tem WolfRealm em PDF?", "Não. O livro é publicado só em HTML, para leitura gratuita no navegador.", "wolfrealm-pdf"),
                ("Onde ler WolfRealm grátis?", "Em realsociety.dev.br/livro.html, sem cadastro e sem instalar aplicativo.", "leitura-gratuita-no-navegador"),
            ],
        },
    ],
}
