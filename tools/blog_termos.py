#!/usr/bin/env python3
"""Páginas de palavras isoladas e termos ultra específicos (SEO de cauda longa).

Cada página responde a uma busca de termo exato (uma palavra ou uma expressão
muito específica), com definição no topo, etimologia, contexto, FAQ e links
internos. A categoria é "termos".
"""
from __future__ import annotations

DATE = "2026-12-16"


def _T(slug, term, title, seo_title, desc, keywords, quick, sections, faq, related):
    body = []
    for h2, blocks in sections:
        body.append(f"<h2>{h2}</h2>")
        body.extend(blocks)
    return {
        "slug": slug,
        "term": term,
        "title": title,
        "seo_title": seo_title,
        "desc": desc,
        "category": "termos",
        "date": DATE,
        "keywords": keywords,
        "related": related,
        "quick_answer": {"q": quick[0], "a": quick[1]},
        "body": body,
        "faq": faq,
    }


ARTICLES = [
    # ==================================================================
    # PALAVRAS ISOLADAS
    # ==================================================================
    _T(
        "lupus", "lupus",
        "Lupus: significado, origem e o lobo em latim",
        "Lupus: significado, origem e o lobo em latim",
        "Lupus é a palavra latina para lobo. Veja o significado, a etimologia, a relação com lupa, a constelação Lupus e o uso do termo na medicina e na cultura.",
        ["lupus", "lupus significado", "lupus em latim", "palavra lupus", "lobo em latim", "constelação lupus"],
        (
            "O que significa lupus?",
            "Lupus é a palavra latina para lobo. Deu origem a lupa (loba), lupino (relativo ao lobo) e ao nome da constelação Lupus. Na medicina, lúpus é uma doença autoimune cujo nome vem do latim, associado a lesões que lembram mordidas de lobo.",
        ),
        [
            ("O significado de lupus", [
                "<p><strong>Lupus</strong> é o substantivo latino para lobo. O plural é <em>lupi</em>; o feminino é <em>lupa</em>, loba. A palavra aparece em textos de Virgílio, Ovídio e Plínio, e deu origem a termos que usamos até hoje, como lupino, lupinoide e o nome científico do lobo, <em>Canis lupus</em>.</p>",
                "<p>Do latim, o termo passou às ciências modernas. Em astronomia, Lupus é uma constelação do hemisfério sul. Em medicina, <em>lupus</em> é o nome de uma família de doenças autoimunes. Em cada caso, a imagem do lobo está no centro do nome.</p>",
            ]),
            ("Etimologia e parentesco", [
                "<p>O latim <em>lupus</em> tem parentes em outras línguas indo-europeias, como o grego <em>lykos</em> e o sânscrito <em>vrka</em>. A raiz está ligada à ideia de lobo e, em várias tradições, ao fora da lei. A palavra latina é a base do francês <em>loup</em>, do italiano <em>lupo</em>, do espanhol <em>lobo</em> e do português <em>lobo</em>.</p>",
                "<p>Na forma <em>lupa</em>, a palavra designa a loba. A <a href=\"./a-lupa-capitolina-a-loba-que-virou-simbolo-de-roma.html\">lupa capitolina</a>, que amamentou Rômulo e Remo, é o exemplo mais famoso. O termo também aparece em <em>Lupercal</em>, a caverna sagrada de Roma, e em <em>Lupercália</em>, a festa dos lupercos.</p>",
            ]),
            ("Lupus na astronomia e na ciência", [
                "<p>A constelação <strong>Lupus</strong> fica no hemisfério sudoeste e é visível do Brasil. Os gregos a chamavam de <em>Therion</em>, “a fera”, e os árabes a associavam a animais selvagens. O nome atual foi fixado pelos astrônomos no século XVI, quando as constelações receberam nomes latinos.</p>",
                "<p>Na medicina, o <strong>lúpus eritematoso sistêmico</strong> é uma doença autoimune que pode afetar pele, articulações, rins e outros órgãos. O nome vem do latim e foi associado, no século XIX, a lesões faciais que lembravam mordidas de lobo. A doença não tem relação com lobos de verdade.</p>",
            ]),
            ("Lupus na cultura", [
                "<p>A expressão latina <em>homo homini lupus</em>, “o homem é o lobo do homem”, é atribuída a Plauto e foi popularizada por Hobbes. Ela resume a ideia de que a violência humana é o maior perigo para os próprios humanos. A frase está na base de boa parte da filosofia política moderna.</p>",
                "<p>Para ver mais sobre o lobo no latim e no simbolismo, leia <a href=\"./a-etimologia-de-lobo-e-lupus.html\">a etimologia de lobo e lupus</a>, <a href=\"./a-constelacao-lupus-o-lobo-no-ceu.html\">a constelação Lupus</a> e <a href=\"./lobo-significado-etimologia-simbolismo.html\">lobo: significado, etimologia e simbolismo</a>.</p>",
            ]),
        ],
        [
            ("Lupus é lobo ou loba?", "Lupus é o masculino, lobo. Lupa é o feminino, loba. O plural de lupus é lupi."),
            ("O que significa lúpus? ", "Na medicina, lúpus é uma doença autoimune. O nome vem do latim lupus, lobo, e foi associado a lesões que lembravam mordidas de lobo."),
            ("Qual é a origem de Canis lupus?", "Canis lupus é o nome científico do lobo-cinzento: Canis é cão e lupus é lobo, em latim."),
        ],
        ["a-etimologia-de-lobo-e-lupus", "lobo-significado-etimologia-simbolismo", "a-constelacao-lupus-o-lobo-no-ceu"],
    ),
    _T(
        "loba", "loba",
        "Loba: significado, origem e simbolismo da loba",
        "Loba: significado, origem e simbolismo",
        "Loba é o feminino de lobo. Veja o significado, o simbolismo da loba-mãe, a loba capitolina de Roma, as lobas nutritivas da mitologia e o uso da palavra na cultura.",
        ["loba", "loba significado", "loba simbolismo", "loba-mãe", "loba capitolina", "loba na mitologia"],
        (
            "O que significa loba?",
            "Loba é o feminino de lobo. Simbolicamente, a loba representa a mãe protetora, a nutrição e a força feminina. Na mitologia romana, a lupa capitolina amamentou Rômulo e Remo; em outras tradições, lobas nutrizes fundam linhagens e salvam sobreviventes.",
        ),
        [
            ("Loba: o feminino de lobo", [
                "<p><strong>Loba</strong> é a fêmea do lobo. Em português, a palavra serve tanto para o animal quanto para o símbolo. A loba é frequentemente associada à maternidade, à proteção da matilha e à caça em grupo. No folclore, aparece como nutriz de heróis e como guardiã de passagens.</p>",
                "<p>O latim diz <em>lupa</em>, e a palavra passou ao português como loba. Na mitologia romana, a lupa capitolina é a loba que amamentou os gêmeos Rômulo e Remo. Em outras culturas, lobas nutrem sobreviventes e dão origem a dinastias, como na lenda turca de Asena.</p>",
            ]),
            ("O simbolismo da loba-mãe", [
                "<p>A loba-mãe é uma imagem de proteção feroz. Ela defende os filhotes com violência e cuida da matilha com disciplina. Por isso, a loba simboliza uma maternidade que não é doce nem passiva, mas vigilante e forte. Em muitas tradições, a loba nutriz representa a origem de um povo ou de uma cidade.</p>",
                "<p>Na mitologia romana, a <a href=\"./a-lupa-capitolina-a-loba-que-virou-simbolo-de-roma.html\">lupa capitolina</a> é o símbolo da cidade. Na tradição turca, <a href=\"./asena-e-o-menino-criado-pela-loba.html\">Asena</a> amamenta o sobrevivente que dá origem aos turcos. Na <a href=\"./lobo-na-mitologia-japonesa.html\">mitologia japonesa</a> e em outras tradições, a loba aparece como guardiã de montanhas e de viajantes.</p>",
            ]),
            ("Lobas na história e na arte", [
                "<p>Na arte romana, a loba aparece em moedas, esculturas e relevos. A imagem mais famosa é a <strong>Lupa Capitolina</strong>, estátua de bronze conservada em Roma, com os gêmeos sob as tetas. A obra já foi datada da Antiguidade e, em estudos recentes, de época medieval; a datação ainda é discutida.</p>",
                "<p>Na heráldica, a loba aparece em brasões de cidades e de famílias. Em Siena, a <a href=\"./a-loba-de-siena-um-simbolo-civico.html\">loba de Siena</a> é um símbolo cívico, ligada à fundação da cidade pelos filhos de Remo. A loba, nesses casos, é mãe e guardiã da comunidade.</p>",
            ]),
            ("Loba e lobo: diferenças de sentido", [
                "<p>O lobo, no simbolismo, é frequentemente associado à caça, à guerra e ao fora da lei. A loba é associada ao cuidado, à proteção e à origem. Os dois formam um par complementar: o lobo representa a força que ataca, a loba representa a força que nutre e defende.</p>",
                "<p>Para continuar, leia <a href=\"./lobos-que-fundaram-cidades-o-motivo-da-loba-fundadora.html\">lobos que fundaram cidades</a>, <a href=\"./romulo-e-remo-os-gemeos-criados-pela-loba.html\">Rômulo e Remo</a> e <a href=\"./leto-e-os-lobos-a-deusa-que-teria-chegado-como-loba.html\">Leto e os lobos</a>.</p>",
            ]),
        ],
        [
            ("Loba é o feminino de lobo?", "Sim. Loba é a fêmea do lobo; o masculino é lobo."),
            ("Qual é a loba mais famosa da história?", "A lupa capitolina, que, segundo a lenda romana, amamentou Rômulo e Remo."),
            ("O que a loba simboliza?", "Maternidade protetora, nutrição, força feminina e origem de cidades e linhagens."),
        ],
        ["a-lupa-capitolina-a-loba-que-virou-simbolo-de-roma", "lobos-que-fundaram-cidades-o-motivo-da-loba-fundadora", "asena-e-o-menino-criado-pela-loba"],
    ),
    _T(
        "lupa", "lupa",
        "Lupa: o que é, significado e a loba de Roma",
        "Lupa: o que é, significado e a loba de Roma",
        "Lupa é a palavra latina para loba. Veja o significado, a lupa capitolina, a caverna Lupercal, a festa da Lupercália e o uso de lupa em português como lente.",
        ["lupa", "lupa significado", "lupa capitolina", "lupa em latim", "loba de roma", "lupercal"],
        (
            "O que é lupa?",
            "Lupa é a palavra latina para loba. Na mitologia romana, a lupa capitolina é a loba que amamentou Rômulo e Remo. Em português, lupa também é o nome de uma lente de aumento, objeto que amplia a visão de detalhes.",
        ),
        [
            ("Lupa: a loba em latim", [
                "<p><strong>Lupa</strong> é o feminino de <em>lupus</em>, lobo, em latim. A palavra designa a loba e aparece em textos romanos sobre a fundação de Roma. O diminutivo <em>lupula</em> e o adjetivo <em>lupinus</em> vêm da mesma raiz.</p>",
                "<p>Na língua portuguesa, <em>lupa</em> passou a designar também a lente de aumento. A analogia é visual: a lente “devora” os detalhes, como a loba devora a presa. O uso é comum em relojoaria, joalheria, medicina e ciência.</p>",
            ]),
            ("A lupa capitolina", [
                "<p>A <strong>lupa capitolina</strong> é a loba de bronze que, segundo a tradição, amamentou Rômulo e Remo. A estátua está no Museu Capitolino, em Roma, e se tornou o símbolo da cidade. A imagem aparece em moedas, brasões, cartazes e logotipos.</p>",
                "<p>A lenda conta que os gêmeos foram jogados no rio Tibre e sobreviveram graças à loba, que os alimentou em uma caverna. A <a href=\"./a-lupa-capitolina-a-loba-que-virou-simbolo-de-roma.html\">lupa capitolina</a> é o centro dessa narrativa. Veja também <a href=\"./romulo-e-remo-os-gemeos-criados-pela-loba.html\">Rômulo e Remo</a>.</p>",
            ]),
            ("Lupercal e a Lupercália", [
                "<p>A <strong>Lupercal</strong> é a caverna sagrada onde, segundo a lenda, a loba amamentou os gêmeos. No local, realizava-se a <strong>Lupercália</strong>, festa celebrada em 15 de fevereiro, com corridas de jovens vestidos com peles de cabra e golpes com tiras de couro para promover a fertilidade.</p>",
                "<p>A festa era dedicada a Fauno, deus dos rebanhos e da floresta. Os lupercos corriam ao redor do Palatino e tocavam as pessoas com as tiras, chamadas <em>februa</em>. O mês de fevereiro deve o nome a esses objetos.</p>",
                "<p>Para saber mais, veja <a href=\"./lupercalia-a-festa-romana-em-que-o-lobo-era-celebrado.html\">Lupercália</a>, <a href=\"./lupercos-os-sacerdotes-que-corriam-vestidos-de-lobo.html\">os lupercos</a> e <a href=\"./a-caverna-lupercal-e-o-subsolo-sagrado-de-roma.html\">a caverna Lupercal</a>.</p>",
            ]),
            ("Lupa na cultura popular", [
                "<p>No cinema e na literatura, a loba-mãe aparece como personagem protetora. Em <em>O Livro da Selva</em>, de Rudyard Kipling, a loba Raxxa (ou Raksha) adota Mowgli e o defende na matilha. A imagem da loba que cria um filho de outra espécie é recorrente.</p>",
                "<p>Na ficção científica e na fantasia, a lupa é símbolo de força e de instinto. Em <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central do universo, e a imagem da loba nutriz dialoga com a de mãe protetora.</p>",
            ]),
        ],
        [
            ("Lupa é loba?", "Sim. Lupa é a palavra latina para loba; em português, lupa também é uma lente de aumento."),
            ("O que é a lupa capitolina?", "É a estátua de bronze de uma loba amamentando Rômulo e Remo, símbolo de Roma."),
            ("O que era a Lupercália?", "Uma festa romana celebrada em 15 de fevereiro, com corridas de jovens vestidos de pele de cabra ao redor do Palatino."),
        ],
        ["a-lupa-capitolina-a-loba-que-virou-simbolo-de-roma", "lupercalia-a-festa-romana-em-que-o-lobo-era-celebrado", "a-caverna-lupercal-e-o-subsolo-sagrado-de-roma"],
    ),
    _T(
        "fenrir", "Fenrir",
        "Fenrir: quem é, história e significado do lobo nórdico",
        "Fenrir: quem é, história e significado do lobo nórdico",
        "Fenrir é o lobo gigante da mitologia nórdica, filho de Loki. Veja a história, as correntes Gleipnir, o Ragnarök, os filhos de Fenrir e o simbolismo do lobo no fim do mundo.",
        ["fenrir", "fenrir historia", "fenrir mitologia nordica", "lobo fenrir", "fenrir ragnarok", "gleipnir"],
        (
            "Quem é Fenrir?",
            "Fenrir é um lobo gigante da mitologia nórdica, filho de Loki e da giganta Angrboða. Cresceu tão rápido e tão forte que os deuses o acorrentaram com a corrente Gleipnir. No Ragnarök, ele se solta, engole Odin e é morto por Vidar.",
        ),
        [
            ("Fenrir: o lobo que quebra correntes", [
                "<p><strong>Fenrir</strong> (também chamado Fenrisulfr) é o lobo monstruoso da mitologia nórdica. Filho de Loki e da giganta Angrboða, ele foi criado entre os deuses, que temiam seu crescimento. Num jogo de força, os deuses o desafiaram a romper uma corda; era a corrente mágica Gleipnir, feita de coisas que não existem.</p>",
                "<p>Quando Fenrir percebeu que não conseguiria se libertar, mordeu a mão de Tyr, o deus que lhe deu a garantia. A partir daí, Fenrir ficou preso até o Ragnarök. A história é uma das mais conhecidas da mitologia nórdica e está no <em>Edda</em> de Snorri Sturluson.</p>",
            ]),
            ("Gleipnir e a ilha de Lyngvi", [
                "<p><strong>Gleipnir</strong> é a corrente que prende Fenrir. Segundo a tradição, foi feita pelos anões com seis ingredientes impossíveis: o som do passo de um gato, a barba de uma mulher, as raízes de uma montanha, os tendões de um urso, a respiração de um peixe e a saliva de um pássaro. Por isso a corrente é lisa e resistente.</p>",
                "<p>Fenrir foi levado para a ilha de <strong>Lyngvi</strong>, no lago Ámsvartnir, onde ficou acorrentado. A espada que os deuses colocaram em sua boca serve para mantê-la aberta. Para saber mais, leia <a href=\"./gleipnir-a-corrente-feita-de-coisas-que-nao-existem.html\">Gleipnir</a> e <a href=\"./lyngvi-e-amsvartnir-a-ilha-onde-fenrir-ficou-preso.html\">Lyngvi e Ámsvartnir</a>.</p>",
            ]),
            ("Os filhos de Fenrir e o Ragnarök", [
                "<p>Fenrir tem dois filhos, <strong>Sköll</strong> e <strong>Hati</strong>, que perseguem o sol e a lua. No Ragnarök, quando os lobos alcançam os astros, o mundo entra em colapso. Fenrir se solta, devora Odin e é morto por Vidar, filho de Odin, que pisa em sua mandíbula.</p>",
                "<p>A história de Fenrir é uma das mais importantes do imaginário nórdico. Ela conecta o lobo ao fim do mundo, à traição e à inevitabilidade do destino. Para saber mais, veja <a href=\"./fenrir-o-lobo-que-quebra-correntes.html\">Fenrir: o lobo que quebra correntes</a>, <a href=\"./os-filhos-de-fenrir-e-a-linhagem-dos-lobos.html\">os filhos de Fenrir</a> e <a href=\"./managarmr-e-o-ragnarok-os-lobos-do-fim-do-mundo.html\">Managarmr e o Ragnarök</a>.</p>",
            ]),
            ("Fenrir em WolfRealm", [
                "<p>No universo de <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central da história. A obra de LUXORION não é uma adaptação da mitologia nórdica, mas dialoga com ela: o lobo que quebra correntes inspira a ideia de uma força que não se deixa prender.</p>",
                "<p>Para comparar, leia <a href=\"./primeiro-lobo-de-wolfrealm-ou-fenrir-quem-e-mais-forte.html\">primeiro lobo de WolfRealm ou Fenrir: quem é mais forte?</a> e <a href=\"./lobos-mitologia-nordica-gleipnir-garmr-managarmr.html\">lobos da mitologia nórdica</a>.</p>",
            ]),
        ],
        [
            ("Fenrir é filho de quem?", "Fenrir é filho de Loki e da giganta Angrboða. Seus irmãos são Hel e Jörmungandr."),
            ("Como Fenrir foi preso?", "Os deuses o acorrentaram com Gleipnir, uma corrente mágica feita pelos anões com ingredientes impossíveis."),
            ("Fenrir mata Odin?", "Sim. No Ragnarök, Fenrir se solta e devora Odin; depois é morto por Vidar."),
        ],
        ["fenrir-o-lobo-que-quebra-correntes", "gleipnir-a-corrente-feita-de-coisas-que-nao-existem", "os-filhos-de-fenrir-e-a-linhagem-dos-lobos"],
    ),
    _T(
        "warg", "warg",
        "Warg: o que é, origem e significado do lobo gigante",
        "Warg: o que é, origem e significado",
        "Warg é uma criatura parecida com lobo gigante da fantasia, inspirada no nórdico vargr. Veja a origem da palavra, o uso na mitologia e na obra de Tolkien e o significado do termo.",
        ["warg", "warg significado", "warg o que é", "warg tolkien", "lobo gigante", "vargr"],
        (
            "O que é um warg?",
            "Warg é uma criatura parecida com um lobo gigante, comum na fantasia moderna. A palavra vem do inglês antigo e do nórdico vargr, lobo. Ficou famosa com os wargs de J. R. R. Tolkien, em O Hobbit e O Senhor dos Anéis.",
        ),
        [
            ("Warg: origem da palavra", [
                "<p><strong>Warg</strong> é uma palavra de origem germânica. Vem do inglês antigo <em>wearg</em> e do nórdico antigo <em>vargr</em>, que designam o lobo e, em alguns contextos, o fora da lei. Na tradição nórdica, o <em>vargr</em> é o lobo que vive fora da comunidade e que pode ser morto sem compensação.</p>",
                "<p>A palavra passou ao inglês moderno e à fantasia por meio da obra de J. R. R. Tolkien. Em <em>O Hobbit</em> (1937) e em <em>O Senhor dos Anéis</em> (1954–1955), os wargs são lobos gigantes que servem aos orcs e aos goblins.</p>",
            ]),
            ("Warg na obra de Tolkien", [
                "<p>Na obra de Tolkien, os wargs são inteligentes, falam entre si e servem como montaria para os orcs. Eles aparecem na Batalha dos Cinco Exércitos e em outras cenas. A imagem do lobo gigante como aliado do mal vem da tradição folclórica, mas Tolkien lhe deu uma forma literária que se tornou padrão.</p>",
                "<p>Depois de Tolkien, os wargs aparecem em jogos, filmes e livros de fantasia. A palavra virou sinônimo de lobo gigante e de criatura feroz. O uso é tão comum que muita gente pensa que warg é uma palavra antiga da mitologia nórdica, mas ela foi popularizada pela fantasia moderna.</p>",
            ]),
            ("Vargr: o lobo fora da lei", [
                "<p>No direito nórdico, o <em>vargr</em> era o lobo e também o homem declarado fora da lei. Quem matava um vargr não precisava pagar compensação, porque o lobo estava fora da comunidade. O termo carrega a ideia de exclusão e de natureza selvagem.</p>",
                "<p>Para saber mais sobre o lobo na tradição nórdica, veja <a href=\"./vargr-o-lobo-como-fora-da-lei.html\">vargr: o lobo como fora da lei</a>, <a href=\"./lobos-mitologia-nordica-gleipnir-garmr-managarmr.html\">lobos da mitologia nórdica</a> e <a href=\"./ulfhenar-os-guerreiros-vestidos-de-lobo.html\">os ulfhéðnar</a>.</p>",
            ]),
            ("Warg e lobisomem: diferenças", [
                "<p>O warg é um lobo gigante, geralmente uma espécie diferente do lobo comum. O lobisomem é um ser humano que se transforma em lobo. As duas criaturas aparecem juntas em jogos e livros, mas têm origens e funções diferentes.</p>",
                "<p>No Brasil, a palavra warg ainda é pouco usada fora da fantasia. Para o leitor que quer entender o lobo na mitologia, o caminho passa por <a href=\"./fenrir.html\">Fenrir</a>, <a href=\"./lobisomem.html\">lobisomem</a> e <a href=\"./lobo-significado-etimologia-simbolismo.html\">lobo: significado e simbolismo</a>.</p>",
            ]),
        ],
        [
            ("Warg é uma palavra real?", "Sim. Vem do inglês antigo wearg e do nórdico vargr, que designam o lobo e o fora da lei."),
            ("Warg e lobisomem são a mesma coisa?", "Não. Warg é um lobo gigante; lobisomem é um humano que se transforma em lobo."),
            ("Quem popularizou os wargs?", "J. R. R. Tolkien, em O Hobbit e O Senhor dos Anéis."),
        ],
        ["vargr-o-lobo-como-fora-da-lei", "fenrir-o-lobo-que-quebra-correntes", "ulfhenar-os-guerreiros-vestidos-de-lobo"],
    ),
    _T(
        "werewolf", "werewolf",
        "Werewolf: o que significa e a origem da palavra",
        "Werewolf: o que significa e origem da palavra",
        "Werewolf é a palavra inglesa para lobisomem. Veja a origem (were = homem + wolf = lobo), a diferença para lycanthrope e o uso do termo na literatura e no cinema.",
        ["werewolf", "werewolf significado", "werewolf origem", "lobisomem em inglês", "lycanthrope"],
        (
            "O que significa werewolf?",
            "Werewolf é a palavra inglesa para lobisomem. Ela vem do inglês antigo wer (homem) + wolf (lobo), ou seja, “homem-lobo”. O termo é usado desde a Idade Média e se popularizou na literatura e no cinema.",
        ),
        [
            ("Werewolf: origem e etimologia", [
                "<p><strong>Werewolf</strong> é a forma inglesa de “homem-lobo”. O elemento <em>were</em> vem do inglês antigo <em>wer</em>, homem, e <em>wolf</em> significa lobo. A palavra é parente do latim <em>vir</em> e do galês <em>gŵr</em>, ambos ligados à ideia de homem.</p>",
                "<p>Na Idade Média, o inglês usava <em>werwolf</em> e <em>werewulf</em>. A palavra aparece em leis e crônicas, ao lado de <em>lycanthrope</em>, termo erudito vindo do grego. Hoje, <em>werewolf</em> é o termo mais comum no inglês popular.</p>",
            ]),
            ("Werewolf e lycanthrope", [
                "<p><strong>Lycanthrope</strong> é o termo erudito, formado por <em>lykos</em>, lobo, e <em>anthropos</em>, homem. <strong>Werewolf</strong> é o termo popular. Os dois designam a mesma criatura, mas lycanthrope é mais usado em textos médicos e acadêmicos, enquanto werewolf é mais comum na ficção e no cinema.</p>",
                "<p>Em português, a distinção corresponde a licantropo (erudito) e lobisomem (popular). A palavra <em>werewolf</em> também deu origem a compostos como <em>werewolfism</em> e <em>werewolf syndrome</em>, usados em contextos médicos e folclóricos.</p>",
            ]),
            ("Werewolf na literatura e no cinema", [
                "<p>No inglês, o termo se popularizou com os contos góticos e com a literatura do século XIX. No século XX, o cinema consolidou a imagem: <em>The Wolf Man</em> (1941) e <em>An American Werewolf in London</em> (1981) são exemplos famosos. A palavra aparece em títulos, jogos e séries.</p>",
                "<p>No Brasil, o termo é conhecido pelo público de cinema e de jogos, mas o equivalente em português é lobisomem. Para saber mais, leia <a href=\"./lobisomem.html\">lobisomem</a>, <a href=\"./licantropia.html\">licantropia</a> e <a href=\"./lobisomem-na-ficcao-cientifica.html\">lobisomem na ficção científica</a>.</p>",
            ]),
            ("O lobo em WolfRealm", [
                "<p>Em <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central do universo. A obra de LUXORION não usa a palavra werewolf, mas dialoga com o imaginário do lobo e do homem-lobo.</p>",
                "<p>Para uma visão geral, veja <a href=\"./lobo-significado-etimologia-simbolismo.html\">lobo: significado e simbolismo</a> e <a href=\"./o-que-e-wolfrealm.html\">o que é WolfRealm</a>.</p>",
            ]),
        ],
        [
            ("Werewolf é lobisomem?", "Sim. Werewolf é a palavra inglesa para lobisomem."),
            ("Qual a origem de werewolf?", "Vem do inglês antigo wer (homem) + wolf (lobo), isto é, homem-lobo."),
            ("Qual a diferença entre werewolf e lycanthrope?", "Lycanthrope é o termo erudito, vindo do grego; werewolf é o termo popular em inglês."),
        ],
        ["lobisomem", "licantropia", "lobisomem-na-ficcao-cientifica"],
    ),
    _T(
        "lobizon", "lobizón",
        "Lobizón: o que é, origem e significado na América Latina",
        "Lobizón: o que é, origem e significado",
        "Lobizón é o lobisomem da tradição espanhola e latino-americana, ligado ao sétimo filho homem. Veja a origem da palavra, a lenda na Argentina e no Uruguai e a lei do padrinho presidencial.",
        ["lobizón", "lobizon significado", "lobizon origen", "lobizon argentina", "sétimo filho", "lobisomem america latina"],
        (
            "O que é lobizón?",
            "Lobizón (ou lobisón) é o lobisomem da tradição espanhola e latino-americana. A crença mais comum é que o sétimo filho homem vira lobizón. Na Argentina, uma lei de 1974 fez do presidente o padrinho de todos os sétimos filhos homens.",
        ),
        [
            ("Lobizón: origem da palavra", [
                "<p><strong>Lobizón</strong> é a forma usada na América do Sul, sobretudo na Argentina, no Uruguai e no Paraguai. A palavra vem de <em>lobo</em>, com um sufixo aumentativo ou pejorativo que também aparece em <em>lobisón</em>. A origem exata é discutida: pode ser um cruzamento de <em>lobo</em> com <em>lisión</em> ou uma adaptação do francês <em>loup-garou</em>.</p>",
                "<p>Em espanhol, a forma mais comum na Espanha é <em>hombre lobo</em>. Na América Latina, <em>lobizón</em> se tornou a palavra popular. O termo está ligado ao sétimo filho homem, uma crença trazida da Península Ibérica e adaptada ao contexto local.</p>",
            ]),
            ("A lenda do sétimo filho", [
                "<p>Na tradição ibérica e latino-americana, o <strong>sétimo filho homem</strong> — ou o sétimo filho de sete filhos homens — nasce marcado pelo número e vira lobizón em certas noites. A transformação costuma acontecer na adolescência ou na idade adulta, e o batismo é o principal remédio.</p>",
                "<p>Em algumas versões, o lobizón sai à noite para atacar o gado e volta ao amanhecer. Em outras, ele ataca pessoas e é preciso feri-lo para que a ferida apareça no corpo humano. O batismo com um padrinho especial quebra a maldição.</p>",
            ]),
            ("A lei argentina de 1974", [
                "<p>Na Argentina, uma lei de 1974 determinou que o presidente da República fosse padrinho de todos os sétimos filhos homens. A medida era simbólica: garantir o batismo das crianças e quebrar a maldição. A lei continua em vigor e é um dos exemplos mais curiosos de como uma crença popular pode entrar no ordenamento jurídico.</p>",
                "<p>Na prática, o padrinho presidencial raramente comparece ao batismo, mas a certidão pode ser solicitada ao Ministério do Interior. A lei é lembrada em reportagens e em estudos sobre folclore e direito.</p>",
                "<p>Para comparar, veja <a href=\"./o-setimo-filho-a-lenda-do-lobisomem-no-brasil.html\">o sétimo filho no Brasil</a> e <a href=\"./o-lobisomem-no-interior-do-brasil-variacoes-regionais.html\">variações regionais</a>.</p>",
            ]),
            ("Lobizón na cultura", [
                "<p>O lobizón aparece em contos, em músicas de rock latino-americano e em filmes. A palavra é usada como sinônimo de lobisomem e como símbolo do medo do interior, dos campos e das noites sem luz. Na Argentina, o lobizón é parte do folclore rural.</p>",
                "<p>No Brasil, a palavra mais comum é lobisomem, e a lenda do sétimo filho é forte no interior. Para saber mais, leia <a href=\"./lobisomem.html\">lobisomem</a>, <a href=\"./o-lobisomem-na-tradicao-portuguesa.html\">o lobisomem na tradição portuguesa</a> e <a href=\"./o-setimo-filho-a-lenda-do-lobisomem-no-brasil.html\">o sétimo filho</a>.</p>",
            ]),
        ],
        [
            ("Lobizón é o mesmo que lobisomem?", "Sim. Lobizón é a palavra usada na América Latina, sobretudo na Argentina e no Uruguai, para o lobisomem."),
            ("Quem vira lobizón?", "Segundo a tradição, o sétimo filho homem, ou o sétimo filho de sete filhos homens."),
            ("O que a lei argentina de 1974 diz?", "Que o presidente da República é padrinho de todos os sétimos filhos homens."),
        ],
        ["o-setimo-filho-a-lenda-do-lobisomem-no-brasil", "lobisomem", "o-lobisomem-na-tradicao-portuguesa"],
    ),
    _T(
        "lobishome", "lobishome",
        "Lobishome: o lobisomem galego e seu significado",
        "Lobishome: o lobisomem galego e seu significado",
        "Lobishome é o lobisomem da Galiza. Veja o significado, a origem da palavra, a lenda, as formas de cura e a diferença em relação ao lobisomem português e brasileiro.",
        ["lobishome", "lobishome significado", "lobishome galiza", "lobisomem galego", "lobishome lenda"],
        (
            "O que é lobishome?",
            "Lobishome é o lobisomem da Galiza. A palavra é formada por lobo + is + home (homem) e equivale ao português lobisomem. A lenda galega associa a criatura ao sétimo filho homem, a encruzilhadas e a um castigo divino.",
        ),
        [
            ("Lobishome: origem da palavra", [
                "<p><strong>Lobishome</strong> é a forma galega de lobisomem. A palavra junta <em>lobo</em> e <em>home</em> (homem), com um <em>i</em> de ligação. O português diz <em>lobisomem</em>; o galego, <em>lobishome</em>. As duas formas vêm da mesma raiz e seguem a mesma lógica.</p>",
                "<p>A palavra aparece em recolhimentos folclóricos do início do século XX. O escritor e folclorista galego Vicente Risco e outros estudiosos registraram histórias de <em>lobishomes</em> em aldeias da Galiza. A tradição oral foi preservada em contos, cantigas e relatos de família.</p>",
            ]),
            ("A lenda na Galiza", [
                "<p>Na Galiza, o lobishome é descrito como um homem que se transforma em lobo, muitas vezes por castigo divino ou por ter cometido algum pecado. A crença se mistura com a figura do <em>meigallo</em>, o mau-olhado, e com histórias de crianças trocadas. O lobishome pode ser reconhecido pela ferida que aparece no corpo depois de ferido em forma de lobo.</p>",
                "<p>Em algumas versões, o sétimo filho homem vira lobishome; em outras, a transformação é uma maldição que atinge quem não cumpriu uma promessa. A cura envolve rezar, chamar pelo nome de batismo e aplicar sal ou água benta. A comunidade trata o lobishome como um vizinho que precisa ser reconhecido e curado.</p>",
            ]),
            ("Lobishome e lobisomem: diferenças", [
                "<p>O lobishome galego e o lobisomem português compartilham a maior parte dos elementos: a transformação à noite, a ferida espelhada, o nome de batismo, a água corrente, o sal e a hóstia. A diferença está no sotaque e nos detalhes locais.</p>",
                "<p>Na Galiza, a tradição oral está mais ligada às aldeias e às festas locais. Em Portugal, a lenda se organiza em torno do sétimo filho e das encruzilhadas. No Brasil, a crença incorporou elementos indígenas e africanos. Para saber mais, leia <a href=\"./lobishome-o-lobisomem-da-galiza.html\">lobishome: o lobisomem da Galiza</a> e <a href=\"./o-lobisomem-na-tradicao-portuguesa.html\">o lobisomem na tradição portuguesa</a>.</p>",
            ]),
            ("Cura e prevenção", [
                "<p>Os métodos de cura são os mesmos em toda a Península Ibérica: bater no lobo para que a ferida apareça no corpo humano, chamar o lobisome pelo nome de batismo, rezar e purificar com sal e água. O batismo preventivo é o remédio mais citado.</p>",
                "<p>O lobishome é uma das muitas formas de uma crença comum a Portugal, à Galiza, à Espanha e à América Latina. Para o leitor brasileiro, a comparação ajuda a entender como uma lenda atravessa fronteiras. Veja também <a href=\"./lobisomem.html\">lobisomem</a> e <a href=\"./rituais-para-virar-lobisomem.html\">rituais para virar lobisomem</a>.</p>",
            ]),
        ],
        [
            ("Lobishome é lobisomem?", "Sim. Lobishome é a forma galega de lobisomem."),
            ("Qual a origem da palavra lobishome?", "Vem de lobo + i + home (homem), o mesmo que lobisomem."),
            ("Como se cura um lobishome?", "Chamando-o pelo nome de batismo, ferindo-o e aplicando sal ou água benta."),
        ],
        ["lobishome-o-lobisomem-da-galiza", "o-lobisomem-na-tradicao-portuguesa", "lobisomem"],
    ),
    # ==================================================================
    # TERMOS ULTRA ESPECÍFICOS
    # ==================================================================
    _T(
        "lobisomem-lua-cheia", "lua cheia do lobisomem",
        "Lobisomem e lua cheia: origem da lenda",
        "Lobisomem e lua cheia: origem da lenda",
        "Lobisomem vira lobo na lua cheia? Entenda a origem da associação, o papel do filme de 1941, o folclore antigo e o que a ciência diz sobre a lua e o comportamento.",
        ["lobisomem lua cheia", "lobisomem e lua cheia", "lua cheia lobisomem origem", "lobisomem vira lobo na lua cheia", "lobisomem lua"],
        (
            "Lobisomem vira lobo na lua cheia?",
            "A lua cheia obrigatória é uma invenção moderna, popularizada pelo filme O Lobisomem, de 1941. O folclore antigo associava a transformação a datas variadas, como sextas-feiras, vésperas de São João e Santa Lúcia. A lua aparece em muitas histórias, mas não era regra universal.",
        ),
        [
            ("A origem da associação", [
                "<p>A imagem do lobo uivando para a lua é antiga, mas a ideia de que o lobisomem se transforma na lua cheia é moderna. O filme <em>O Lobisomem</em> (<em>The Wolf Man</em>), de 1941, dirigido por George Waggner e estrelado por Lon Chaney Jr., fixou a regra: o homem se transforma na lua cheia e volta ao normal ao amanhecer.</p>",
                "<p>O roteiro de Curt Siodmak criou o poema “Even a man who is pure in heart...”, que se tornou parte do imaginário. O filme foi um sucesso e teve sequências e remakes. A lua cheia passou a funcionar como um relógio narrativo: o público sabe quando a transformação vai acontecer.</p>",
            ]),
            ("O que o folclore antigo dizia", [
                "<p>Antes do cinema, as tradições populares associavam a transformação a datas variadas: sextas-feiras, vésperas de São João, Natal, Pentecostes, Santa Lúcia, noites de quinta para sexta. Em algumas versões, o lobisomem se transforma todas as noites; em outras, apenas em certas épocas do ano.</p>",
                "<p>A lua aparece em muitas histórias, mas raramente como regra obrigatória. A lua cheia era importante para a agricultura, para a pesca e para o calendário religioso. O lobo uivando para a lua é uma imagem antiga; a ligação com a transformação é que é moderna.</p>",
                "<p>Para saber mais, leia <a href=\"./o-lobo-e-a-lua-por-que-a-associacao-existe.html\">o lobo e a lua</a> e <a href=\"./lobisomem.html\">lobisomem</a>.</p>",
            ]),
            ("A lua e o comportamento: o que a ciência diz", [
                "<p>Estudos científicos não encontraram evidência de que a lua cheia cause transformação física ou comportamento animal em humanos. A crença em efeitos da lua sobre o comportamento é antiga e persistente, mas os dados não confirmam uma relação causal forte.</p>",
                "<p>A lua cheia afeta as marés e a luz noturna, o que pode influenciar o comportamento de alguns animais. Em humanos, não há evidência de que cause licantropia. A crença é cultural, não biológica.</p>",
            ]),
            ("Lua cheia na ficção moderna", [
                "<p>O cinema transformou a lua cheia em marca visual. Filmes como <em>The Howling</em> (1981) e <em>An American Werewolf in London</em> (1981) mantiveram a regra e a reinventaram. A lua cheia passou a ser um gatilho narrativo, e outros gatilhos foram criados: a raiva, o sangue, a música, a puberdade.</p>",
                "<p>Em <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central, mas o livro não trabalha com a lua cheia como gatilho. Para uma comparação, veja <a href=\"./licantropia.html\">licantropia</a> e <a href=\"./lobisomem-na-ficcao-cientifica.html\">lobisomem na ficção científica</a>.</p>",
            ]),
        ],
        [
            ("Lobisomem vira lobo na lua cheia?", "A lua cheia obrigatória é uma invenção moderna, popularizada pelo filme O Lobisomem, de 1941. O folclore antigo associava a transformação a datas variadas."),
            ("Qual filme criou a lua cheia obrigatória?", "O Lobisomem (The Wolf Man), de 1941, com Lon Chaney Jr."),
            ("A lua cheia realmente muda o comportamento?", "Não há evidência científica de que a lua cheia cause transformação ou mudança de comportamento em humanos."),
        ],
        ["o-lobo-e-a-lua-por-que-a-associacao-existe", "lobisomem", "licantropia"],
    ),
    _T(
        "lobisomem-origem", "origem do lobisomem",
        "Lobisomem: origem histórica da lenda",
        "Lobisomem: origem histórica da lenda",
        "Qual é a origem do lobisomem? Veja o mito de Licaão na Grécia, a Lupercália em Roma, os processos judiciais da Europa moderna e a chegada da lenda ao Brasil.",
        ["lobisomem origem", "origem do lobisomem", "lobisomem historia", "lobisomem grecia", "lobisomem roma", "origem da lenda do lobisomem"],
        (
            "Qual é a origem do lobisomem?",
            "A origem do lobisomem é antiga e múltipla. Na Grécia, o mito de Licaão, ligado a Zeus Liceu e ao monte Licaion, é uma das raízes. Em Roma, a Lupercália e a lupa capitolina deram ao lobo um lugar central. Na Europa moderna, os processos judiciais e o folclore fixaram a criatura.",
        ),
        [
            ("Grécia: o mito de Licaão", [
                "<p>A referência grega mais famosa é o mito de <strong>Licaão</strong>, rei da Arcádia. Segundo a tradição, ele ofereceu a Zeus um banquete com carne humana para testar a onisciência do deus. Zeus percebeu a armadilha, destruiu a casa e transformou Licaão em lobo. O mito aparece em Ovídio, nas <em>Metamorfoses</em>, e tem ecos em Pausânias.</p>",
                "<p>Pausânias descreve o santuário de Zeus Liceu no monte Licaion, na Arcádia, e conta que quem provava a carne humana misturada às dos animais sacrificados se transformava em lobo por nove anos. Platão, na <em>República</em>, usa a história para falar do tirano. Para saber mais, leia <a href=\"./licaao-de-arcadia-a-origem-grega-do-lobisomem.html\">Licaão de Arcádia</a> e <a href=\"./zeus-liceu-o-deus-do-monte-onde-o-lobo-era-sagrado.html\">Zeus Liceu</a>.</p>",
            ]),
            ("Roma: a lupa e a Lupercália", [
                "<p>Em Roma, o lobo tinha um lugar ambíguo. A <strong>lupa capitolina</strong>, a loba que amamentou Rômulo e Remo, era o símbolo da fundação da cidade. Ao mesmo tempo, a <strong>Lupercália</strong>, festa celebrada em 15 de fevereiro, envolvia os lupercos, jovens que corriam vestidos com peles de cabra e golpeavam as pessoas com tiras de couro para promover a fertilidade.</p>",
                "<p>A festa estava ligada à caverna Lupercal e ao culto de Fauno. O lobo aparecia como protetor e como ameaça. O escritor Petrônio, no <em>Satyricon</em>, deixou um dos relatos mais antigos de transformação em lobo: um soldado vê o companheiro se despir, urinar em círculo ao redor das roupas e se transformar em lobo.</p>",
            ]),
            ("Idade Média e Europa moderna", [
                "<p>Na Idade Média, o lobisomem aparece em crônicas, tratados de demonologia e processos judiciais. Entre 1400 e 1700, tribunais europeus julgaram dezenas de pessoas acusadas de licantropia. Gilles Garnier (1573), Peter Stumpp (1589), Jean Grenier (1603) e Thiess, o Velho (1691–1692), são os casos mais famosos.</p>",
                "<p>As confissões misturam pacto diabólico, unguento, pele e voo noturno. Os processos foram produzidos sob tortura e revelam mais sobre o sistema judicial do que sobre a criatura. Para saber mais, leia <a href=\"./os-julgamentos-de-lobisomens-na-europa-moderna.html\">os julgamentos de lobisomens</a> e <a href=\"./peter-stumpp-o-lobisomem-que-virou-panfleto.html\">Peter Stumpp</a>.</p>",
            ]),
            ("A chegada ao Brasil", [
                "<p>No Brasil, a lenda chegou com a colonização portuguesa e se misturou a crenças indígenas e africanas. O folclorista Câmara Cascudo sistematizou o verbete no <em>Dicionário do Folclore Brasileiro</em>, publicado em 1954. A versão mais conhecida é a do sétimo filho homem.</p>",
                "<p>Para o panorama completo, leia <a href=\"./lobisomem.html\">lobisomem</a>, <a href=\"./licantropia.html\">licantropia</a> e <a href=\"./rituais-para-virar-lobisomem.html\">rituais para virar lobisomem</a>.</p>",
            ]),
        ],
        [
            ("Qual é a origem do lobisomem?", "A crença tem raízes na Grécia (mito de Licaão), em Roma (lupa capitolina e Lupercália) e no folclore europeu, que se fixou nos processos judiciais e nos contos populares."),
            ("Licaão foi o primeiro lobisomem?", "Licaão é uma das origens mais antigas da ideia de transformação em lobo, registrada por Ovídio e Pausânias."),
            ("Como a lenda chegou ao Brasil?", "Com a colonização portuguesa, misturando-se a crenças indígenas e africanas."),
        ],
        ["licaao-de-arcadia-a-origem-grega-do-lobisomem", "os-julgamentos-de-lobisomens-na-europa-moderna", "lobisomem"],
    ),
    _T(
        "lobisomem-e-real", "lobisomem é real",
        "Lobisomem é real? O que a ciência e o folclore dizem",
        "Lobisomem é real? O que a ciência e o folclore dizem",
        "Lobisomem é real? Entenda a diferença entre crença cultural e transformação física, o que a ciência diz, a licantropia clínica e a raiva.",
        ["lobisomem é real", "lobisomem existe", "lobisomem e real", "licantropia é real", "lobisomem ciência"],
        (
            "Lobisomem é real?",
            "Como criatura que se transforma fisicamente em lobo, não há evidência científica. Como crença cultural, sim: está documentado em fontes históricas, folclore e processos judiciais. A licantropia clínica é um sintoma psiquiátrico raro, diferente da crença popular.",
        ),
        [
            ("O que a ciência diz", [
                "<p>A ciência não reconhece a transformação física de um ser humano em lobo. A biologia não permite que um corpo humano mude de espécie, e não há registro de tal fenômeno. O que existe é a crença, documentada em milhares de fontes, e o delírio, documentado em relatos clínicos.</p>",
                "<p>Algumas doenças e condições podem explicar casos individuais. A <strong>raiva</strong> causa agressividade, hidrofobia e alucinações. A <strong>porfiria</strong> causa sensibilidade à luz e alterações de pele. A <strong>esquizofrenia</strong> e o <strong>transtorno delirante</strong> podem produzir convicções de transformação. Nenhuma dessas condições transforma o corpo em lobo.</p>",
            ]),
            ("Licantropia clínica", [
                "<p>A <strong>licantropia clínica</strong> é um sintoma psiquiátrico raro em que o paciente acredita ser um lobo ou estar se transformando em lobo. Os relatos descrevem alucinações, agitação, comportamento animal e sensação de mudança corporal. Não é um diagnóstico formal no DSM-5.</p>",
                "<p>O tratamento é o da condição de base: antipsicóticos, estabilizadores de humor, tratamento da intoxicação. A maioria dos pacientes melhora quando a causa é tratada. Para saber mais, leia <a href=\"./a-licantropia-na-psiquiatria.html\">a licantropia na psiquiatria</a> e <a href=\"./licantropia.html\">licantropia</a>.</p>",
            ]),
            ("Crença cultural: por que persiste", [
                "<p>A crença em lobisomens persiste porque é transmitida por histórias. Contos, filmes, jogos e séries mantêm viva a imagem da criatura. A crença não precisa ser verdadeira para ser significativa: ela ajuda as pessoas a falar de medo, de violência e de identidade.</p>",
                "<p>O folclore registra a crença como fato cultural, não como fato biológico. O lobisomem é real como personagem da cultura popular, como símbolo e como tema de estudo. Para o panorama completo, leia <a href=\"./lobisomem.html\">lobisomem</a> e <a href=\"./lobisomem-origem.html\">origem do lobisomem</a>.</p>",
            ]),
            ("O lobo em WolfRealm", [
                "<p>Em <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central de uma história de ficção científica e fantasia. A obra de LUXORION não afirma que lobisomens existem; usa o lobo como imagem de memória, instinto e perguntas apagadas.</p>",
                "<p>Para o leitor que gosta do tema, leia <a href=\"./lobisomem-na-ficcao-cientifica.html\">lobisomem na ficção científica</a> e <a href=\"./rituais-para-virar-lobisomem.html\">rituais para virar lobisomem</a>.</p>",
            ]),
        ],
        [
            ("Lobisomem existe?", "Como criatura que se transforma fisicamente em lobo, não há evidência científica. Como crença cultural, existe e está documentado."),
            ("Lobisomem é real?", "Não no sentido biológico. A crença é real como fenômeno cultural e histórico."),
            ("O que é licantropia clínica?", "É um sintoma psiquiátrico raro em que o paciente acredita ser ou estar se transformando em lobo."),
        ],
        ["licantropia", "a-licantropia-na-psiquiatria", "lobisomem"],
    ),
    _T(
        "lobisomem-mordida", "mordida de lobisomem",
        "Mordida de lobisomem: o que a tradição e a ciência dizem",
        "Mordida de lobisomem: o que a tradição e a ciência dizem",
        "Mordida de lobisomem transmite licantropia? Veja a origem da crença, o que o folclore diz, a mordida de lobo de verdade e o risco de raiva.",
        ["mordida de lobisomem", "lobisomem mordida", "mordida transmite lobisomem", "lobisomem mordida transfere", "mordida de lobo raiva"],
        (
            "Mordida de lobisomem transmite licantropia?",
            "Na ficção moderna, sim: a mordida de um lobisomem transmite a maldição. No folclore antigo, a transmissão por mordida não era regra; a maldição vinha do sétimo filho, do pacto ou do castigo. A mordida de um lobo de verdade pode transmitir raiva, uma doença grave.",
        ),
        [
            ("A crença na transmissão por mordida", [
                "<p>A ideia de que a mordida de um lobisomem transmite a licantropia é uma invenção da literatura e do cinema modernos. No folclore antigo, a transformação vinha de outras causas: o sétimo filho, o pacto com o diabo, a vestimenta de uma pele, o castigo divino ou a quebra de um tabu.</p>",
                "<p>A transmissão por mordida se popularizou no século XX, com os filmes de terror. Em <em>O Lobisomem</em> (1941), a maldição é transmitida por uma mordida. A partir daí, a regra se repetiu em centenas de filmes, quadrinhos e jogos.</p>",
            ]),
            ("O que o folclore diz", [
                "<p>No folclore ibérico e brasileiro, a maldição costuma ser hereditária, e não contagiosa. O sétimo filho homem nasce marcado pelo número. Em algumas versões, a pessoa se transforma porque não foi batizada ou porque um pecado a condenou.</p>",
                "<p>Em algumas tradições europeias, o sangue do lobisomem pode transmitir a maldição, mas a mordida não é a via principal. A ideia de contágio por mordida é mais comum na ficção do que nos recolhimentos folclóricos. Para saber mais, leia <a href=\"./lobisomem.html\">lobisomem</a> e <a href=\"./rituais-para-virar-lobisomem.html\">rituais para virar lobisomem</a>.</p>",
            ]),
            ("Mordida de lobo de verdade: o risco de raiva", [
                "<p>A mordida de um lobo de verdade é perigosa. Além dos ferimentos, o animal pode transmitir a <strong>raiva</strong>, uma doença viral grave que afeta o sistema nervoso e pode ser fatal. A raiva é transmitida pela saliva de animais infectados.</p>",
                "<p>Quem for mordido por um lobo ou por um animal selvagem deve lavar o ferimento com água e sabão e procurar atendimento médico imediatamente. A vacina e o soro antirrábico são necessários em muitos casos. A raiva não transforma a pessoa em lobo, mas pode causar sintomas neurológicos graves.</p>",
            ]),
            ("Na ficção moderna", [
                "<p>Na ficção, a mordida é um gatilho narrativo poderoso. Ela cria uma cadeia de transmissão e permite que a maldição se espalhe como uma epidemia. Filmes, séries e jogos usam a mordida para criar tensão e para explicar por que o protagonista foi infectado.</p>",
                "<p>Em <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central, mas o livro não trabalha com a transmissão por mordida. Para comparar, veja <a href=\"./lobisomem-na-ficcao-cientifica.html\">lobisomem na ficção científica</a> e <a href=\"./licantropia.html\">licantropia</a>.</p>",
            ]),
        ],
        [
            ("Mordida de lobisomem transmite?", "Na ficção moderna, sim. No folclore antigo, a transmissão por mordida não era regra."),
            ("Mordida de lobo transmite raiva?", "Sim. A raiva é uma doença viral grave transmitida pela saliva de animais infectados."),
            ("O que fazer se for mordido por um lobo?", "Lavar o ferimento com água e sabão e procurar atendimento médico imediatamente."),
        ],
        ["lobisomem", "rituais-para-virar-lobisomem", "lobisomem-na-ficcao-cientifica"],
    ),
    _T(
        "lobo-cinzento", "lobo-cinzento",
        "Lobo-cinzento: espécie, subespécies e significado",
        "Lobo-cinzento: espécie, subespécies e significado",
        "Lobo-cinzento (Canis lupus): características, habitat, subespécies, comportamento em matilha, diferença para cães e lobos e presença na mitologia e no simbolismo.",
        ["lobo-cinzento", "lobo cinzento", "canis lupus", "lobo cinzento características", "lobo cinzento habitat", "subespécies de lobo"],
        (
            "O que é o lobo-cinzento?",
            "O lobo-cinzento (Canis lupus) é a maior espécie de lobo. Vive na América do Norte, na Europa e na Ásia, em matilhas organizadas. É o ancestral do cão doméstico e aparece em mitos e símbolos de vários povos.",
        ),
        [
            ("Características do lobo-cinzento", [
                "<p>O <strong>lobo-cinzento</strong> é a maior espécie de lobo e o ancestral do cão doméstico. Os machos adultos podem pesar entre 30 e 60 kg, e as fêmeas são um pouco menores. O corpo é adaptado para corridas longas, com patas compridas, peito estreito e dentição forte.</p>",
                "<p>A pelagem varia entre cinza, marrom, preto e branco, dependendo da subespécie e do ambiente. Os lobos vivem em matilhas organizadas, em geral formadas por um casal dominante e seus descendentes. A comunicação inclui uivos, cheiros e posturas corporais.</p>",
            ]),
            ("Subespécies e parentes", [
                "<p>Existem várias subespécies de lobo-cinzento, como o lobo-ártico, o lobo-ibérico, o lobo-italiano, o lobo-eurasiático e o lobo-mexicano. Algumas são classificadas como subespécies distintas; outras, como populações regionais. A taxonomia ainda é discutida pelos biólogos.</p>",
                "<p>O lobo-cinzento se diferencia do coiote, do chacal e do cão doméstico pela combinação de tamanho, crânio e comportamento. Ele também pode se cruzar com cães, gerando o <a href=\"./cao-lobo.html\">cão-lobo</a>. Para saber mais, veja <a href=\"./lobo-ou-cachorro-qual-e-mais-forte.html\">lobo ou cachorro</a> e <a href=\"./lobo-ou-lobo-guara-diferenca.html\">lobo ou lobo-guará</a>.</p>",
            ]),
            ("O lobo-cinzento no simbolismo", [
                "<p>Na mitologia, o lobo-cinzento aparece como animal ancestral, guardião e predador. Na Turquia, o <strong>Bozkurt</strong> é o lobo cinzento ancestral dos turcos. Na Mongólia, o povo descende do lobo azul. Na Europa, o lobo era o grande predador das florestas e, por isso, símbolo de força e de ameaça.</p>",
                "<p>Para saber mais sobre o simbolismo, leia <a href=\"./lobo-significado-etimologia-simbolismo.html\">lobo: significado, etimologia e simbolismo</a> e <a href=\"./o-simbolo-do-lobo.html\">o símbolo do lobo</a>.</p>",
            ]),
            ("Conservação", [
                "<p>Em muitas regiões, o lobo-cinzento foi caçado até desaparecer. Programas de reintrodução e proteção legal permitiram a recuperação de populações no Yellowstone, na Itália e em partes da Europa. A convivência com rebanhos e com áreas urbanas é um desafio.</p>",
                "<p>Para o leitor interessado em mitologia e ficção, o lobo-cinzento é o modelo real por trás de muitas histórias. Em <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central do universo.</p>",
            ]),
        ],
        [
            ("Qual é o nome científico do lobo-cinzento?", "Canis lupus."),
            ("Qual é o tamanho do lobo-cinzento?", "Os machos adultos podem pesar entre 30 e 60 kg; as fêmeas são um pouco menores."),
            ("O lobo-cinzento é o ancestral do cachorro?", "Sim. O cão doméstico descende de lobos-cinzentos domesticados."),
        ],
        ["lobo-ou-lobo-guara-diferenca", "lobo-significado-etimologia-simbolismo", "cao-lobo"],
    ),
    _T(
        "lobo-guara", "lobo-guará",
        "Lobo-guará: o que é, hábitat e folclore brasileiro",
        "Lobo-guará: o que é, hábitat e folclore",
        "Lobo-guará (Chrysocyon brachyurus) é o maior canídeo da América do Sul. Veja características, cerrado, alimentação, relação com o folclore e diferença para o lobo-cinzento.",
        ["lobo-guará", "lobo guara", "chrysocyon brachyurus", "lobo-guará características", "lobo-guará cerrado", "lobo guará folclore"],
        (
            "O que é o lobo-guará?",
            "O lobo-guará (Chrysocyon brachyurus) é o maior canídeo da América do Sul. Vive no Cerrado e em áreas de mata, tem pernas longas, pelagem avermelhada e hábitos onívoros. Apesar do nome, não é um lobo de verdade.",
        ),
        [
            ("O que é o lobo-guará", [
                "<p>O <strong>lobo-guará</strong> é o maior canídeo da América do Sul. O nome científico é <em>Chrysocyon brachyurus</em>, “cão dourado de cauda curta”. Ele tem pernas muito longas, pelagem avermelhada, orelhas grandes e uma crina escura. O peso fica entre 20 e 30 kg.</p>",
                "<p>Apesar do nome, o lobo-guará não é um lobo e não caça em matilha. É um animal solitário, de hábitos noturnos e crepusculares, e se alimenta de frutas, pequenos vertebrados e insetos. A fruta-do-lobo é uma de suas favoritas.</p>",
            ]),
            ("Habitat e conservação", [
                "<p>O lobo-guará vive sobretudo no <strong>Cerrado</strong>, mas também aparece na Mata Atlântica, no Pantanal e nas Pampas. Ele é um animal vulnerável, ameaçado pela destruição do habitat, por atropelamentos e pela caça. Programas de conservação tentam proteger corredores ecológicos.</p>",
                "<p>No Brasil, o lobo-guará é símbolo do Cerrado e aparece em notas de dinheiro antigas. A preservação do animal está ligada à preservação do bioma. Para saber mais, leia <a href=\"./o-lobo-guara-e-o-folclore-brasileiro.html\">o lobo-guará e o folclore brasileiro</a> e <a href=\"./lobo-ou-lobo-guara-diferenca.html\">lobo ou lobo-guará</a>.</p>",
            ]),
            ("Lobo-guará no folclore e na cultura", [
                "<p>O lobo-guará aparece em histórias do interior do Brasil, às vezes como animal místico, às vezes como personagem de contos. A região do Cerrado tem uma relação próxima com o animal, que é visto como símbolo da fauna local.</p>",
                "<p>A imagem do lobo-guará é usada em campanhas ambientais, em livros escolares e em logotipos. O animal também aparece em <a href=\"./lobisomem.html\">histórias de lobisomem</a>, ainda que a lenda clássica se refira ao lobo europeu e ao sétimo filho homem.</p>",
            ]),
            ("Lobo-guará e lobo-cinzento: diferenças", [
                "<p>O lobo-guará e o <a href=\"./lobo-cinzento.html\">lobo-cinzento</a> pertencem à mesma família, mas têm corpos e hábitos muito diferentes. O lobo-guará é alto e esguio, vive na América do Sul e se alimenta de frutas e pequenos animais. O lobo-cinzento é robusto, vive no Hemisfério Norte e caça em matilha.</p>",
                "<p>Para o leitor brasileiro, o lobo-guará é o “lobo” mais próximo da realidade. Em <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central, e a obra dialoga com o imaginário do lobo em várias tradições.</p>",
            ]),
        ],
        [
            ("Lobo-guará é um lobo?", "Não. Apesar do nome, é um canídeo sul-americano, parente mais próximo de cães e raposas do que do lobo-cinzento."),
            ("Onde vive o lobo-guará?", "Principalmente no Cerrado, mas também na Mata Atlântica, no Pantanal e nas Pampas."),
            ("O lobo-guará está ameaçado?", "Sim. É classificado como vulnerável, sobretudo por causa da destruição do habitat e de atropelamentos."),
        ],
        ["o-lobo-guara-e-o-folclore-brasileiro", "lobo-ou-lobo-guara-diferenca", "lobo-cinzento"],
    ),
    _T(
        "lobo-iberico", "lobo-ibérico",
        "Lobo-ibérico: espécie, história e conservação",
        "Lobo-ibérico: espécie, história e conservação",
        "Lobo-ibérico (Canis lupus signatus): características, habitat na Península Ibérica, caça, conservação, folclore espanhol e português e diferença para o lobo-cinzento.",
        ["lobo-ibérico", "lobo iberico", "canis lupus signatus", "lobo ibérico conservação", "lobo ibérico portugal", "lobo ibérico espanha"],
        (
            "O que é o lobo-ibérico?",
            "O lobo-ibérico (Canis lupus signatus) é uma subespécie de lobo-cinzento que vive na Península Ibérica, em Portugal e na Espanha. Tem pelagem mais escura e marcas negras nas patas dianteiras. É protegido por lei, mas ainda enfrenta caça e perda de habitat.",
        ),
        [
            ("Características do lobo-ibérico", [
                "<p>O <strong>lobo-ibérico</strong> é uma subespécie de lobo-cinzento, classificada como <em>Canis lupus signatus</em>. Ele tem pelagem mais escura que a do lobo europeu e marcas negras nas patas dianteiras, no focinho e nas orelhas. O peso fica entre 25 e 40 kg.</p>",
                "<p>Vive em matilhas e se alimenta de cervos, javalis, ovelhas e outros animais. A caça em grupo permite que ataque presas maiores. O lobo-ibérico é um animal territorial e evita áreas densamente povoadas.</p>",
            ]),
            ("Habitat e história", [
                "<p>O lobo-ibérico vive no noroeste da Península Ibérica, sobretudo na Galiza, em Portugal, em Castela e Leão e nas Astúrias. A população foi reduzida pela caça e pela destruição do habitat ao longo dos séculos. Em Portugal, a espécie é protegida por lei desde 1988.</p>",
                "<p>Na história, o lobo-ibérico foi temido e perseguido. Ele aparece em leis, em recompensas pela caça e em contos populares. Em Portugal e na Galiza, a lenda do <a href=\"./lobishome.html\">lobishome</a> e do <a href=\"./lobisomem.html\">lobisomem</a> conviveu com o medo real do animal.</p>",
            ]),
            ("Conservação", [
                "<p>O lobo-ibérico é protegido em Portugal e na Espanha, mas ainda enfrenta caça ilegal, atropelamentos e conflitos com pecuaristas. Programas de compensação e de prevenção tentam reduzir o conflito com o gado. A expansão da espécie para novas áreas é acompanhada por biólogos.</p>",
                "<p>Para o leitor interessado em mitologia, o lobo-ibérico é o animal real por trás das lendas de lobisomem da Península. Para saber mais, leia <a href=\"./o-lobo-iberico-e-a-tradicao-espanhola.html\">o lobo-ibérico e a tradição espanhola</a> e <a href=\"./lobo-cinzento.html\">lobo-cinzento</a>.</p>",
            ]),
            ("Lobo-ibérico no folclore", [
                "<p>Na tradição espanhola e portuguesa, o lobo aparece em contos, provérbios e festas. O lobo é símbolo de fome, de inverno e de ameaça, mas também de força e de liberdade. Em algumas regiões, a caça ao lobo era uma atividade comunitária e uma forma de proteção dos rebanhos.</p>",
                "<p>Em <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central. Para o leitor que quer comparar tradições, veja <a href=\"./o-lobo-nos-pireneus.html\">o lobo nos Pirineus</a> e <a href=\"./o-lobo-na-tradicao-gaucha.html\">o lobo na tradição gaúcha</a>.</p>",
            ]),
        ],
        [
            ("Qual é o nome científico do lobo-ibérico?", "Canis lupus signatus."),
            ("Onde vive o lobo-ibérico?", "No noroeste da Península Ibérica, em Portugal e na Espanha."),
            ("O lobo-ibérico está ameaçado?", "É protegido por lei, mas ainda enfrenta caça ilegal, atropelamentos e perda de habitat."),
        ],
        ["o-lobo-iberico-e-a-tradicao-espanhola", "lobo-cinzento", "o-lobo-nos-pireneus"],
    ),
    _T(
        "cao-lobo", "cão-lobo",
        "Cão-lobo: o que é, características e diferença do lobo",
        "Cão-lobo: o que é, características e diferença",
        "Cão-lobo é o híbrido entre cão doméstico e lobo. Veja características, comportamento, riscos, legislação, diferença para o lobo e o cão-lobo na mitologia e na ficção.",
        ["cão-lobo", "cao lobo", "cão lobo híbrido", "diferença entre cão e lobo", "cão-lobo características", "cão lobo domestico"],
        (
            "O que é um cão-lobo?",
            "Cão-lobo é o animal resultante do cruzamento entre um cão doméstico e um lobo. Os filhotes herdam características dos dois: porte físico do lobo e maior tolerância humana do cão. O comportamento é imprevisível e exige cuidados especiais.",
        ),
        [
            ("O que é um cão-lobo", [
                "<p><strong>Cão-lobo</strong> é o nome dado ao híbrido entre um cão doméstico (<em>Canis lupus familiaris</em>) e um lobo (<em>Canis lupus</em>). O cruzamento pode ocorrer em cativeiro ou na natureza, onde lobos e cães selvagens se encontram.</p>",
                "<p>Os filhotes herdam uma mistura de características. O corpo pode lembrar o do lobo, com pelagem densa, patas compridas e focinho maior. O comportamento é imprevisível: alguns se tornam dóceis, outros mantêm instintos selvagens difíceis de controlar.</p>",
            ]),
            ("Diferença entre cão e lobo", [
                "<p>O cão doméstico foi selecionado ao longo de milênios para viver com humanos. O lobo, por sua vez, tem instintos de caça, de territorialidade e de hierarquia que não se adaptam bem à vida doméstica. O cão-lobo fica no meio: pode ser sociável, mas costuma ser desconfiado e difícil de treinar.</p>",
                "<p>Para saber mais, leia <a href=\"./lobo-ou-cachorro-qual-e-mais-forte.html\">lobo ou cachorro: qual é mais forte?</a> e <a href=\"./lobo-ou-husky-diferenca.html\">lobo ou husky: diferença</a>.</p>",
            ]),
            ("Cuidados e legislação", [
                "<p>Em muitos países, a criação de cão-lobo é controlada ou proibida. O animal exige espaço, alimentação adequada e socialização desde filhote. O abandono é comum e grave, porque o cão-lobo pode ser perigoso para pessoas e outros animais.</p>",
                "<p>No Brasil, a legislação varia. O cão-lobo não é uma raça reconhecida e não deve ser tratado como cão comum. Quem pensa em adquirir um híbrido precisa procurar orientação veterinária e verificar as regras locais.</p>",
            ]),
            ("Cão-lobo na mitologia e na ficção", [
                "<p>Na mitologia, o cão-lobo aparece em figuras como Garmr, o cão que guarda o reino de Hel, e em várias narrativas de cães que fazem a passagem entre os mundos. Na ficção, o cão-lobo é usado como companheiro de heróis e como criatura perigosa em histórias de fantasia.</p>",
                "<p>Em <a href=\"./o-que-e-wolfrealm.html\">WolfRealm — A Origem</a>, o lobo é o símbolo central. Para saber mais, leia <a href=\"./garmr-o-cao-lobo-que-guarda-o-reino-de-hel.html\">Garmr</a> e <a href=\"./lobo-cinzento.html\">lobo-cinzento</a>.</p>",
            ]),
        ],
        [
            ("Cão-lobo é uma raça?", "Não. É um híbrido entre cão doméstico e lobo, e não uma raça reconhecida."),
            ("Cão-lobo pode ser domesticado?", "Pode ser socializado, mas mantém instintos selvagens e exige cuidados especiais."),
            ("Qual a diferença entre cão e lobo?", "O cão foi selecionado para viver com humanos; o lobo mantém instintos de caça e territorialidade."),
        ],
        ["lobo-ou-cachorro-qual-e-mais-forte", "garmr-o-cao-lobo-que-guarda-o-reino-de-hel", "lobo-cinzento"],
    ),
]
