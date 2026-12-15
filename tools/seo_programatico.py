#!/usr/bin/env python3
"""SEO programático: páginas de "lobo na mitologia de X" + respostas diretas.

Cada página é montada a partir de dados únicos (figura, fonte, símbolo, tabela)
para evitar conteúdo raso. QUICK_ANSWERS alimenta o bloco "Resposta rápida"
(40-55 palavras) das páginas com mais impressões no Search Console.
"""
from __future__ import annotations

_CULTURAS = [
    {
        "slug": "lobo-na-mitologia-turca",
        "povo": "turca",
        "title": "Lobo na mitologia turca: Bozkurt, Asena e Ergenekon",
        "seo_title": "Lobo na mitologia turca: Bozkurt, Asena e Ergenekon",
        "desc": "O lobo cinzento (Bozkurt) é o ancestral dos povos turcos. Conheça as lendas de Asena e Ergenekon, o simbolismo do lobo e as fontes.",
        "keywords": ["lobo na mitologia turca", "bozkurt", "asena", "ergenekon", "lobo cinzento turco", "mitologia turca"],
        "quick": ("O que significa Bozkurt na mitologia turca?", "Bozkurt significa lobo cinzento em turco. É o animal ancestral dos povos túrquicos, ligado às lendas de Asena e Ergenekon, em que um lobo guia e protege o povo na origem da nação. A lenda de Ergenekon conta que ele guiou o povo para fora de um vale."),
        "paras": [
            ("O lobo na mitologia turca", [
                "Entre os povos túrquicos, o lobo não é um animal qualquer: é o ancestral e o guia. A palavra <em>bozkurt</em> significa “lobo cinzento” e aparece em mitos de origem, em símbolos nacionais e em nomes de organizações. O lobo é a criatura que conduz o povo para fora do isolamento e para a história.",
                "As lendas turcas foram transmitidas oralmente e registradas por cronistas e estudiosos em épocas diferentes. Por isso, as versões variam: em algumas, o lobo é uma loba que amamenta um sobrevivente; em outras, é um lobo que guia uma comunidade inteira para fora de um vale cercado.",
            ]),
            ("Asena: a loba que salva o sobrevivente", [
                "A lenda mais conhecida conta que um grupo de inimigos massacrou um povo, deixando apenas um jovem ferido. Uma loba chamada Asena encontrou o rapaz, tratou de seus ferimentos e o alimentou. Depois, os dois tiveram filhos, e esses filhos se tornaram os antepassados dos turcos.",
                "A história tem paralelos com a loba capitolina de Roma: nos dois casos, uma loba nutriz salva um sobrevivente e dá origem a uma linhagem. A diferença é que, em Roma, a loba protege os fundadores de uma cidade; entre os turcos, a loba gera o próprio povo.",
            ]),
            ("Ergenekon: o lobo que abre o caminho", [
                "Na lenda do Ergenekon, um povo derrotado se refugia em um vale cercado por montanhas de ferro. Sem saída, eles vivem ali por gerações até que um lobo cinzento aparece e mostra o caminho. Seguindo o animal, eles conseguem sair pelo ponto em que as montanhas se abrem.",
                "O nome Ergenekon significa algo como “lugar entre montanhas” ou “vale profundo”. O mito explica a saída de um povo do isolamento e a fundação de uma nova era. O lobo é o guia que conhece a passagem: ele não luta contra as montanhas, mas mostra por onde atravessá-las.",
            ]),
            ("Tabela: o lobo na tradição turca", [
                ('table', [
                    ("Elemento", "Significado"),
                    ("Bozkurt", "Lobo cinzento; ancestral e símbolo nacional"),
                    ("Asena", "Loba que amamenta o sobrevivente e gera a linhagem"),
                    ("Ergenekon", "Vale fechado de onde o povo sai guiado pelo lobo"),
                    ("Cor", "O cinza representa a estepe e a fronteira entre mundos"),
                ]),
            ]),
            ("O que aprender com o mito", [
                "O lobo turco é diferente do lobo mau dos contos europeus. Ele é protetor, mestre e antepassado. O mito valoriza a lealdade ao grupo, a coragem para sair do isolamento e a confiança em quem conhece o caminho. Para quem estuda mitologia comparada, a tradição turca mostra como o mesmo animal pode ser visto como origem e não como ameaça.",
            ]),
        ],
        "faq": [
            ("Quem é Asena?", "Asena é a loba que, segundo a lenda turca, encontra um jovem sobrevivente de um massacre, cuida dele e gera com ele os antepassados dos turcos."),
            ("O que é Ergenekon?", "É o vale cercado por montanhas onde um povo ficou preso. Um lobo cinzento mostra a saída, e o povo retoma sua história."),
            ("Bozkurt ainda é usado hoje?", "Sim. O lobo cinzento aparece em símbolos oficiais e em movimentos políticos nacionalistas na Turquia."),
        ],
        "related": ["bozkurt-o-lobo-cinzento-do-mundo-turco", "a-lupa-capitolina-a-loba-que-virou-simbolo-de-roma", "lobo-na-mitologia-persa"],
    },
    {
        "slug": "lobo-na-mitologia-egipcia",
        "povo": "egípcia",
        "title": "Lobo na mitologia egípcia: Anúbis, Wepwawet e o chacal",
        "seo_title": "Lobo na mitologia egípcia: Anúbis, Wepwawet e o chacal",
        "desc": "Existe um deus lobo no Egito? Entenda a diferença entre lobo e chacal, conheça Anúbis, Wepwawet e o papel dos canídeos no Além.",
        "keywords": ["lobo na mitologia egipcia", "anubis", "wepwawet", "chacal egipcio", "deus lobo egipcio", "mitologia egipcia"],
        "quick": ("Existe um deus lobo no Egito?", "Não exatamente. Anúbis e Wepwawet são representados com cabeça de chacal, não de lobo. O chacal era o canídeo do deserto e dos cemitérios; por isso, os egípcios o associaram à morte, ao embalsamamento e aos caminhos do Além. A confusão com o lobo é comum, mas o animal sagrado era o chacal."),
        "paras": [
            ("O lobo na mitologia egípcia", [
                "Muita gente procura “deus lobo egípcio” e encontra Anúbis. A associação é compreensível: Anúbis tem cabeça de canídeo e é uma das divindades mais famosas do Egito. Mas o animal representado é o chacal, e não o lobo. O lobo não era comum no vale do Nilo, e a distinção importa para entender a religião egípcia.",
                "Os egípcios observavam os animais que rondavam os cemitérios do deserto em busca de restos. O chacal era um deles. Ao transformar esse animal em guardião dos mortos, a religião egípcia usava uma presença real do ambiente para falar do que acontece depois da morte.",
            ]),
            ("Anúbis: o senhor do embalsamamento", [
                "Anúbis era o deus que cuidava do corpo do morto, presidia o embalsamamento e acompanhava o falecido até o julgamento. No Livro dos Mortos, ele aparece ao lado de Osíris, pesando o coração contra a pena de Maat, a verdade.",
                "A imagem de Anúbis é a de um homem com cabeça de chacal, às vezes inteiramente em forma de chacal, deitado sobre a câmara funerária. O deus não era um deus do mal: era um guardião da passagem, o que prepara o corpo para a vida eterna.",
            ]),
            ("Wepwawet: o que abre os caminhos", [
                "Wepwawet, “aquele que abre os caminhos”, também tem cabeça de canídeo. Ele era adorado sobretudo em Assiut, no Alto Egito, e acompanhava o rei e os mortos na travessia para o Além. Seu nome indica sua função: abrir a passagem entre o mundo dos vivos e o mundo dos mortos.",
                "Em algumas imagens, Wepwawet aparece como um chacal ou lobo em pé, carregando um estandarte. Ele é menos conhecido que Anúbis, mas sua função de guia é muito próxima: os dois são canídeos que conduzem o morto pelo caminho perigoso do Além.",
            ]),
            ("Tabela: canídeos do Egito antigo", [
                ('table', [
                    ("Divindade", "Animal", "Função"),
                    ("Anúbis", "Chacal", "Embalsamamento e guarda do morto"),
                    ("Wepwawet", "Chacal ou canídeo", "Abrir os caminhos do Além"),
                    ("Khentimentiu", "Chacal", "Antigo deus dos mortos em Abidos"),
                ]),
            ]),
            ("O que aprender com o mito", [
                "A mitologia egípcia mostra que o mesmo animal pode ser associado à morte sem ser demoníaco. O chacal que ronda o cemitério se torna símbolo de proteção e de passagem. Chamar Anúbis de “deus lobo” é uma licença moderna; entender o chacal é entrar de fato no modo como os egípcios pensavam o Além.",
            ]),
        ],
        "faq": [
            ("Anúbis é um lobo ou um chacal?", "Anúbis é representado com cabeça de chacal. O chacal era o canídeo comum no Egito e estava ligado aos cemitérios do deserto."),
            ("Quem é Wepwawet?", "É o deus egípcio “que abre os caminhos”, representado com cabeça de canídeo e ligado à travessia do rei e dos mortos."),
            ("Por que o lobo não era sagrado no Egito?", "O lobo não era um animal comum no Egito do Nilo. O canídeo doméstico e o chacal tinham mais presença na vida cotidiana e nos cemitérios."),
        ],
        "related": ["lobo-na-mitologia-persa", "lobo-na-mitologia-indiana", "a-constelacao-lupus-o-lobo-no-ceu"],
    },
    {
        "slug": "lobo-na-mitologia-japonesa",
        "povo": "japonesa",
        "title": "Lobo na mitologia japonesa: ōkami, Mitsumine e os guardiões da montanha",
        "seo_title": "Lobo na mitologia japonesa: ōkami, Mitsumine e guardiões",
        "desc": "No Japão, o lobo (ōkami) é guardião das montanhas e mensageiro dos deuses. Conheça o santuário de Mitsumine, as lendas e a extinção do lobo japonês.",
        "keywords": ["lobo na mitologia japonesa", "okami", "omkami", "mitsumine", "lobo japones", "deus lobo japones"],
        "quick": ("O que é o ōkami no Japão?", "Ōkami é a palavra japonesa para lobo. Na tradição xintoísta, o lobo é guardião das montanhas e mensageiro dos deuses. O santuário de Mitsumine, em Saitama, tem o lobo como divindade protetora. Ele também é visto como protetor dos viajantes e das colheitas em várias lendas."),
        "paras": [
            ("O lobo na mitologia japonesa", [
                "No Japão, o lobo é chamado de <em>ōkami</em> (狼). A palavra se escreve com um caractere que também pode ser lido como “grande deus”, e os japoneses exploram esse trocadilho em lendas e santuários. O lobo é frequentemente associado à montanha, à floresta e à fronteira entre o mundo humano e o sagrado.",
                "Diferente do lobo mau da Europa, o <em>ōkami</em> aparece muitas vezes como protetor: guia viajantes perdidos, afasta espíritos malignos e protege as colheitas. No entanto, também pode ser um animal temido, que ataca cavalos e pessoas quando a fome aperta.",
            ]),
            ("Mitsumine e os guardiões da montanha", [
                "O santuário de Mitsumine, na província de Saitama, é o centro mais conhecido do culto ao lobo no Japão. A tradição diz que o local foi fundado por um príncipe que se perdeu na montanha e foi guiado por um lobo. Desde então, o lobo é o mensageiro dos deuses e protetor dos viajantes.",
                "Há estátuas de lobos na entrada do santuário, e os fiéis deixam oferendas para pedir proteção contra acidentes, doenças e desastres. O lobo japonês foi declarado extinto em 1905, mas o culto continua vivo.",
            ]),
            ("Lendas de lobos no Japão", [
                "Em várias regiões, existem histórias de lobos que protegem aldeias em troca de alimento, de lobos que guiam crianças perdidas de volta para casa e de lobos que punem quem desrespeita a montanha. A relação é de troca e de respeito, não de dominação.",
                "Também há histórias em que o lobo se transforma em mulher ou em espírito, um motivo comum na literatura japonesa. A fronteira entre animal e ser sobrenatural é fluida: o lobo pode ser um mensageiro divino, um espírito da montanha ou um antepassado.",
            ]),
            ("Tabela: o lobo no Japão", [
                ('table', [
                    ("Elemento", "Significado"),
                    ("Ōkami", "Lobo; guardião da montanha"),
                    ("Mitsumine", "Santuário com o lobo como divindade tutelar"),
                    ("Mensageiro dos deuses", "Categoria religiosa do lobo no xintoísmo"),
                    ("Extinção", "O lobo japonês foi declarado extinto em 1905"),
                ]),
            ]),
            ("O que aprender com o mito", [
                "A tradição japonesa mostra um lobo que protege a comunidade e guarda a passagem entre o mundo humano e o mundo dos espíritos. A montanha é o domínio do sagrado, e o lobo é o seu guardião. É uma visão muito diferente da europeia, em que o lobo é quase sempre o vilão.",
            ]),
        ],
        "faq": [
            ("O que significa ōkami?", "Ōkami é lobo em japonês. A palavra pode ser associada a “grande deus” por causa dos caracteres usados para escrevê-la."),
            ("Qual é o santuário do lobo no Japão?", "O santuário de Mitsumine, em Saitama, tem o lobo como divindade protetora e guardiã dos viajantes."),
            ("O lobo japonês ainda existe?", "Não. O lobo japonês foi declarado extinto em 1905, mas continua presente no folclore e nos santuários."),
        ],
        "related": ["lobo-na-mitologia-chinesa", "lobo-na-mitologia-indiana", "lobo-na-tradicao-cherokee"],
    },
    {
        "slug": "lobo-na-mitologia-chinesa",
        "povo": "chinesa",
        "title": "Lobo na mitologia chinesa: Tiangou, o cão celestial que devora o sol",
        "seo_title": "Lobo na mitologia chinesa: Tiangou, o cão celestial",
        "desc": "Tiangou é o cão celestial que devora o sol e a lua nos eclipses. Conheça a lenda chinesa, o lobo e o cão na tradição e o que os mitos dizem sobre eclipses.",
        "keywords": ["lobo na mitologia chinesa", "tiangou", "cao celestial", "lobo chines", "eclipse mitologia chinesa", "mitologia chinesa"],
        "quick": ("O que é Tiangou na mitologia chinesa?", "Tiangou é o “cão celestial” da mitologia chinesa, associado aos eclipses: ele devoraria o sol ou a lua. O mito explica o escurecimento súbito do céu e aparece em tradições populares de diferentes regiões da China. Em algumas versões, ele é afugentado com tambores e gongos."),
        "paras": [
            ("O lobo na mitologia chinesa", [
                "Na China, o animal canino mais importante dos eclipses é <strong>Tiangou</strong> (天狗), o “cão celestial”. Ele é descrito às vezes como um cão, às vezes como uma criatura monstruosa com características de raposa ou de lobo. A imagem do animal que engole o sol ou a lua explica o eclipse e dá origem a rituais para afugentá-lo.",
                "A palavra <em>láng</em> significa lobo em chinês, mas o lobo não tem o mesmo destaque que o tigre ou o dragão na mitologia oficial. Nas tradições populares, porém, o lobo aparece como predador perigoso, animal noturno e símbolo de fome e de crueldade.",
            ]),
            ("Tiangou e os eclipses", [
                "Quando o sol ou a lua escurecia, muita gente batia em tambores, panelas e gongos para assustar o Tiangou e fazê-lo soltar o astro. O costume foi registrado em várias épocas e regiões da China, e mostra como o eclipse era vivido como um momento de perigo cósmico.",
                "Em algumas versões, Tiangou é um cão que foi punido pelos deuses e vive no céu; em outras, é uma criatura que devora astros porque está faminta. A figura é ambígua: pode ser um demônio a ser afugentado ou um animal poderoso que precisa ser respeitado.",
            ]),
            ("Zhang Xian, o arqueiro contra o cão", [
                "Uma figura ligada à proteção contra Tiangou é <strong>Zhang Xian</strong>, divindade representada com um arco e flechas, apontando para o céu. Ele é invocado para afastar o cão celestial e proteger as crianças. A imagem do arqueiro que atira no cão que devora o sol tem paralelos em outras mitologias, mas na China ela se liga ao culto da proteção familiar.",
                "A relação entre o mito e o rito é direta: o povo faz barulho, o arqueiro atira, o astro volta a brilhar. O eclipse termina, e a comunidade celebra a vitória da ordem sobre o caos.",
            ]),
            ("Tabela: Tiangou e o eclipse", [
                ('table', [
                    ("Elemento", "Significado"),
                    ("Tiangou", "Cão celestial que devora o sol ou a lua"),
                    ("Eclipse", "Momento em que o animal quase engole o astro"),
                    ("Tambores e gongos", "Barulho para afugentar o cão"),
                    ("Zhang Xian", "Arqueiro divino que protege contra Tiangou"),
                ]),
            ]),
            ("O que aprender com o mito", [
                "A mitologia chinesa mostra que o eclipse sempre foi um fenômeno que exigia explicação e ação. Tiangou não é exatamente um lobo, mas pertence à família dos canídeos celestes que aparecem em várias culturas, dos lobos nórdicos aos cães que guardam o reino dos mortos. O ser humano olha para o céu e vê animais.",
            ]),
        ],
        "faq": [
            ("Tiangou é um lobo?", "Tiangou é o “cão celestial” da mitologia chinesa. Algumas descrições o aproximam de um lobo ou de uma raposa, mas o nome o identifica como cão."),
            ("Por que se bate em tambores durante um eclipse?", "Na tradição chinesa, o barulho serve para assustar Tiangou e fazê-lo soltar o sol ou a lua."),
            ("Quem é Zhang Xian?", "É uma divindade chinesa representada com arco e flechas, associada à proteção contra Tiangou e à segurança das crianças."),
        ],
        "related": ["lobo-na-mitologia-japonesa", "lobo-na-mitologia-indiana", "lobos-mitologia-nordica-gleipnir-garmr-managarmr"],
    },
    {
        "slug": "lobo-na-mitologia-indiana",
        "povo": "indiana",
        "title": "Lobo na mitologia indiana: Vṛka, o lobo nos Vedas e na tradição hindu",
        "seo_title": "Lobo na mitologia indiana: Vṛka, o lobo védico e hindu",
        "desc": "O lobo na Índia antiga: Vṛka nos Vedas, o lobo como predador e símbolo, a diferença entre lobo e cão e o que dizem os textos.",
        "keywords": ["lobo na mitologia indiana", "vrka", "vrika", "lobo vedico", "lobo hindu", "mitologia indiana"],
        "quick": ("O que significa Vṛka na mitologia indiana?", "Vṛka é a palavra sânscrita para lobo. Nos Vedas, o lobo aparece como predador perigoso, imagem de fome e de ameaça ao gado. Na tradição hindu posterior, o cão e o chacal têm mais destaque que o lobo. O termo também aparece em nomes próprios e em narrativas de caça."),
        "paras": [
            ("O lobo na mitologia indiana", [
                "Na Índia antiga, o lobo era chamado de <em>vṛka</em> em sânscrito, palavra que também aparece em nomes próprios e em expressões ligadas à violência. Os Vedas, os textos mais antigos da tradição hindu, foram compostos por povos que viviam de pastoreio e agricultura, e o lobo era uma ameaça real aos rebanhos.",
                "Nas escrituras hindus posteriores, o lobo perde espaço para outros animais, como o cão, o chacal, o tigre e a vaca. Ainda assim, o <em>vṛka</em> continua presente na literatura como imagem de predador, de fome e de força que precisa ser contida.",
            ]),
            ("Vṛka nos Vedas e nos nomes", [
                "Nos Vedas, o lobo é mencionado em hinos e em passagens sobre a proteção dos rebanhos. O <em>vṛka</em> é o animal que ronda as ovelhas à noite, e os poemas pedem aos deuses que afastem esse perigo. A imagem é prática: o lobo é o inimigo do pastor.",
                "O termo também aparece em nomes e epítetos. Há personagens chamados Vṛka na epopeia e na tradição purânica, e o lobo pode ser associado a guerreiros e a eremitas que vivem na floresta. O contexto é sempre de fronteira: o lobo é o animal de fora da aldeia.",
            ]),
            ("Lobo, cão e chacal na Índia", [
                "A Índia tem uma grande diversidade de canídeos: lobos, chacais, cães selvagens e cães domésticos. O cão é o animal doméstico por excelência, e o chacal é o necrófago que ronda os cemitérios. O lobo, mais raro, é o predador das montanhas e das florestas.",
                "Na iconografia hindu, o deus da morte <strong>Yama</strong> é acompanhado por dois cães, e o deus <strong>Bhairava</strong> tem o cão como veículo. O lobo, por sua vez, aparece mais em textos védicos e em narrativas de caça do que na arte dos templos.",
            ]),
            ("Tabela: o lobo na Índia antiga", [
                ('table', [
                    ("Elemento", "Significado"),
                    ("Vṛka", "Lobo em sânscrito"),
                    ("Vedas", "Textos antigos em que o lobo ameaça os rebanhos"),
                    ("Chacal", "Necrófago associado aos cemitérios"),
                    ("Cão de Yama", "Guardiões do caminho dos mortos"),
                ]),
            ]),
            ("O que aprender com o mito", [
                "A tradição indiana mostra o lobo como animal real e como imagem de ameaça aos rebanhos. Não há um “deus lobo” central, mas há uma rica família de canídeos simbólicos. Estudar o lobo na Índia é entender a diferença entre o predador selvagem, o cão doméstico e o chacal dos cemitérios.",
            ]),
        ],
        "faq": [
            ("Como se diz lobo em sânscrito?", "Lobo em sânscrito é vṛka. A palavra aparece nos Vedas e em nomes próprios."),
            ("Existe um deus lobo no hinduísmo?", "Não há um deus lobo central. O cão é o veículo de Bhairava, e Yama tem dois cães como guardiões."),
            ("Qual a diferença entre lobo e chacal na Índia?", "O lobo é um predador de montanhas e florestas; o chacal é um necrófago que ronda cemitérios e aparece com frequência nas narrativas."),
        ],
        "related": ["lobo-na-mitologia-persa", "lobo-na-mitologia-egipcia", "lobo-na-mitologia-chinesa"],
    },
    {
        "slug": "lobo-na-mitologia-persa",
        "povo": "persa",
        "title": "Lobo na mitologia persa: o vahrka no Avesta e no zoroastrismo",
        "seo_title": "Lobo na mitologia persa: o vahrka no Avesta e no zoroastrismo",
        "desc": "No zoroastrismo, o lobo (vahrka) é uma criatura de Angra Mainyu, o princípio do mal. Entenda o papel do lobo no Avesta e na tradição persa.",
        "keywords": ["lobo na mitologia persa", "vahrka", "avesta", "zoroastrismo", "lobo zoroastrista", "mitologia persa"],
        "quick": ("O que é o vahrka no zoroastrismo?", "Vahrka é a palavra avéstica para lobo. No zoroastrismo, o lobo é uma criatura ligada a Angra Mainyu, o princípio do mal, e matar lobos era considerado um ato religioso que protegia os rebanhos e a ordem do mundo. A luta contra o lobo simboliza a vitória da ordem sobre o caos."),
        "paras": [
            ("O lobo na mitologia persa", [
                "Na Pérsia antiga, o lobo era visto como uma das criaturas mais perigosas para os rebanhos. Os textos do zoroastrismo, a religião fundada por Zaratustra, classificam o lobo entre os animais criados por Angra Mainyu, o princípio do mal, em oposição às criaturas de Ahura Mazda, o deus do bem.",
                "A palavra avéstica para lobo é <strong>vahrka</strong>. No Avesta, o lobo aparece em passagens sobre a proteção do gado e sobre os deveres religiosos dos fiéis. A luta contra o lobo é uma imagem da luta cósmica entre o bem e o mal.",
            ]),
            ("Matar lobos como dever religioso", [
                "O <em>Videvdad</em>, uma das partes do Avesta, contém prescrições sobre a caça aos animais considerados nocivos, incluindo lobos. Em algumas passagens, matar um lobo é apresentado como um ato meritório, que protege a comunidade e agrada aos deuses.",
                "Essa visão é muito diferente da tradição nórdica, em que o lobo é ao mesmo tempo inimigo dos deuses e companheiro de Odin. No zoroastrismo, a oposição é mais clara: o lobo pertence ao lado do mal, e a comunidade justa deve combater o que ameaça o rebanho e a vida rural.",
            ]),
            ("O lobo na literatura persa posterior", [
                "Na literatura persa posterior, especialmente na epopeia <em>Shahnameh</em>, de Ferdowsi, o lobo aparece em metáforas de crueldade e de traição. A imagem do lobo como animal feroz continua viva, mas já não tem o mesmo peso religioso do Avesta.",
                "A tradição persa também tem histórias de heróis que enfrentam feras, e o lobo é uma das criaturas que simbolizam o perigo do mundo selvagem. A fronteira entre o bem e o mal, tão marcada no zoroastrismo, deixa marcas na forma como a literatura descreve o animal.",
            ]),
            ("Tabela: o lobo na Pérsia antiga", [
                ('table', [
                    ("Elemento", "Significado"),
                    ("Vahrka", "Lobo em avéstico"),
                    ("Angra Mainyu", "Princípio do mal, criador das criaturas nocivas"),
                    ("Videvdad", "Texto com prescrições sobre o combate aos animais nocivos"),
                    ("Shahnameh", "Epopeia persa em que o lobo é imagem de crueldade"),
                ]),
            ]),
            ("O que aprender com o mito", [
                "O lobo persa mostra como o mesmo animal pode ser classificado de acordo com uma cosmologia moral. No zoroastrismo, o lobo não é apenas um predador: é uma criatura do mal a ser combatida. A religião transforma um problema prático dos pastores em uma questão cósmica.",
            ]),
        ],
        "faq": [
            ("O que significa vahrka?", "É a palabra avéstica para lobo, usada nos textos do zoroastrismo."),
            ("Por que o lobo é mau no zoroastrismo?", "Porque é classificado entre as criaturas de Angra Mainyu, o princípio do mal, que ameaçam os rebanhos e a ordem de Ahura Mazda."),
            ("Quem é Ahura Mazda?", "É o deus do bem e da sabedoria no zoroastrismo, oposto a Angra Mainyu."),
        ],
        "related": ["lobo-na-mitologia-indiana", "lobo-na-mitologia-egipcia", "lobo-na-mitologia-turca"],
    },
    {
        "slug": "lobo-na-biblia-significado",
        "povo": "bíblica",
        "title": "Lobo na Bíblia: significado do lobo nas Escrituras",
        "seo_title": "Lobo na Bíblia: significado e versículos",
        "desc": "O que o lobo significa na Bíblia? Veja os principais versículos: lobo em pele de cordeiro, lobo e cordeiro em Isaías, o lobo que ataca o rebanho.",
        "keywords": ["lobo na biblia", "lobo na biblia significado", "lobo em pele de cordeiro", "isaias 11 6", "lobo bible", "significado lobo biblia"],
        "quick": ("O que o lobo significa na Bíblia?", "Na Bíblia, o lobo geralmente representa perigo, crueldade e falsos mestres que ameaçam o rebanho de Deus, como em Mateus 7:15. Em Isaías 11:6, porém, o lobo aparece em uma visão de paz, convivendo com o cordeiro. A imagem do lobo também aparece em Mateus 10:16 e Atos 20:29."),
        "paras": [
            ("O lobo na Bíblia", [
                "O lobo aparece na Bíblia sobretudo como imagem de ameaça ao rebanho. Na Palestina antiga, os pastores conviviam com lobos reais, que atacavam ovelhas e cordeiros. As metáforas bíblicas usam esse medo cotidiano para falar de inimigos, de falsos profetas e de líderes que exploram o povo.",
                "O significado do lobo, portanto, depende do contexto. Em alguns textos, ele é o animal que devora e dispersa; em outros, é um sinal de transformação e de paz messiânica. A Bíblia não tem um “deus lobo”; o lobo é sempre uma criatura, usada para ilustrar a relação entre Deus, os pastores e os inimigos.",
            ]),
            ("O lobo em pele de cordeiro", [
                "A expressão mais famosa vem de Mateus 7:15: “Guardai-vos dos falsos profetas, que vêm até vós vestidos como ovelhas, mas interiormente são lobos devoradores”. O lobo em pele de cordeiro é quem esconde intenções ruins sob aparência gentil.",
                "A mesma imagem aparece em Mateus 10:16, quando Jesus envia os discípulos “como ovelhas no meio de lobos”, e em Atos 20:29, quando Paulo adverte que “lobos cruéis” entrarão entre os fiéis. O lobo é o adversário que ameaça a comunidade.",
            ]),
            ("O lobo e o cordeiro em Isaías", [
                "Em Isaías 11:6, o profeta descreve a paz do reino messiânico: “O lobo habitará com o cordeiro, e o leopardo se deitará junto ao cabrito”. A imagem é de reconciliação: predador e presa vivem juntos sem violência.",
                "Em Isaías 65:25, a mesma imagem aparece: “O lobo e o cordeiro se apascentarão juntos”. O lobo, que antes era ameaça, é transformado em sinal de um mundo renovado por Deus. O profeta usa o animal mais temido para mostrar a radicalidade da paz.",
            ]),
            ("Tabela: versículos com lobos", [
                ('table', [
                    ("Versículo", "Imagem"),
                    ("Mateus 7:15", "Falsos profetas como lobos em pele de cordeiro"),
                    ("Mateus 10:16", "Discípulos como ovelhas entre lobos"),
                    ("Atos 20:29", "Lobos cruéis que atacam o rebanho"),
                    ("Isaías 11:6", "Lobo e cordeiro vivendo em paz"),
                ]),
            ]),
            ("O que aprender com o mito", [
                "O lobo bíblico mostra como um animal real pode se tornar imagem moral. O lobo não é o mal em si; ele representa o perigo que ameaça o rebanho e a comunidade. Ao mesmo tempo, a visão de Isaías lembra que a paz é imaginada como a superação da violência entre predador e presa.",
            ]),
        ],
        "faq": [
            ("Qual versículo fala do lobo em pele de cordeiro?", "Mateus 7:15: “Guardai-vos dos falsos profetas, que vêm até vós vestidos como ovelhas, mas interiormente são lobos devoradores”."),
            ("O que significa o lobo e o cordeiro em Isaías?", "É uma imagem de paz messiânica: o predador e a presa vivem juntos sem violência (Isaías 11:6)."),
            ("Quantas vezes o lobo aparece na Bíblia?", "O lobo aparece cerca de dez vezes na Bíblia, em passagens do Antigo e do Novo Testamento, com sentidos de ameaça e de reconciliação."),
        ],
        "related": ["o-lobo-nos-contos-de-fadas-o-que-o-simbolo-ensina", "o-lobo-nos-proverbios-e-expressoes-brasileiros", "o-simbolo-do-lobo"],
    },
    {
        "slug": "lobo-na-tradicao-cherokee",
        "povo": "cherokee",
        "title": "Lobo na tradição cherokee: Aniwaya, o clã do lobo",
        "seo_title": "Lobo na tradição cherokee: Aniwaya, o clã do lobo",
        "desc": "Aniwaya é o clã do lobo entre os cherokees. Conheça o papel do lobo na tradição, as histórias de proteção e lealdade e o respeito ao animal.",
        "keywords": ["lobo na tradicao cherokee", "aniwaya", "cla do lobo cherokee", "lobo cherokee", "mitologia cherokee", "simbolo lobo cherokee"],
        "quick": ("O que é Aniwaya?", "Aniwaya é o clã do lobo entre os cherokees. O lobo é visto como irmão e protetor, associado à lealdade, à vida em comunidade e ao respeito às regras da natureza. O clã integra uma das sete divisões tradicionais do povo cherokee."),
        "paras": [
            ("O lobo na tradição cherokee", [
                "Entre os cherokees, o lobo ocupa um lugar de respeito. Ele é chamado de <em>wa'ya</em> em cherokee, e o clã do lobo é conhecido como <strong>Aniwaya</strong>. As tradições cherokees variam entre comunidades, mas o lobo costuma ser associado à lealdade, à proteção e à vida em grupo.",
                "Diferente do lobo mau dos contos europeus, o lobo cherokee é um parente e um mestre. As histórias ensinam que o animal tem regras, conhece o território e cuida dos seus. Quem desrespeita essas regras corre o risco de colher consequências.",
            ]),
            ("Aniwaya: o clã do lobo", [
                "Os cherokees se organizam tradicionalmente em sete clãs, e cada clã tem funções e responsabilidades dentro da comunidade. O clã do lobo está ligado à guerra, à defesa e à proteção do povo. Seus membros são chamados a agir com coragem e lealdade.",
                "O clã não é apenas uma divisão social: é uma forma de parentesco. Pertencer ao clã do lobo significa carregar uma herança e uma responsabilidade. O animal não é um totem decorativo; ele define relações de cuidado e de obrigação.",
            ]),
            ("Histórias e ensinamentos", [
                "As narrativas cherokees sobre o lobo costumam destacar a importância de ouvir o grupo e de respeitar os limites. Em algumas histórias, o lobo aparece como caçador que conhece a floresta; em outras, como ser que protege as pessoas de perigos.",
                "Há também histórias que advertem contra a violência e a ganância. O lobo não é santo: é um predador, e sua força deve ser usada com responsabilidade. O ensinamento é de equilíbrio, não de pureza.",
            ]),
            ("Tabela: o lobo cherokee", [
                ('table', [
                    ("Elemento", "Significado"),
                    ("Aniwaya", "Clã do lobo"),
                    ("Waya", "Lobo em cherokee"),
                    ("Valores", "Lealdade, proteção, coragem e responsabilidade"),
                    ("Relação", "Parentesco e respeito, não dominação"),
                ]),
            ]),
            ("O que aprender com o mito", [
                "A tradição cherokee oferece uma das imagens mais positivas do lobo: o animal é membro da família e guardião da comunidade. O lobo não é temido como monstro nem adorado como deus; é um parente que ensina a viver em grupo e a respeitar a natureza.",
            ]),
        ],
        "faq": [
            ("O que é Aniwaya?", "É o clã do lobo entre os cherokees, ligado à proteção, à coragem e à defesa da comunidade."),
            ("Qual é a palavra cherokee para lobo?", "Lobo em cherokee é waya. O clã do lobo é Aniwaya."),
            ("O lobo é sagrado para os cherokees?", "Ele é respeitado como parente e protetor, mas as tradições variam entre comunidades. O lobo não é um deus."),
        ],
        "related": ["aniwaya-o-cla-do-lobo-cherokee", "lobo-na-mitologia-japonesa", "o-lobo-como-animal-de-poder"],
    },
    {
        "slug": "lobo-na-tradicao-eslava",
        "povo": "eslava",
        "title": "Lobo na tradição eslava: volkolak, lobisomem e folclore",
        "seo_title": "Lobo na tradição eslava: volkolak, lobisomem e folclore",
        "desc": "O lobo no folclore eslavo: o volkolak (lobisomem), as peles de lobo, o lobo cinzento dos contos russos e os nomes ligados ao animal.",
        "keywords": ["lobo na tradicao eslava", "volkolak", "vukodlak", "lobisomem eslavo", "lobo folclore russo", "lobo cinzento conto"],
        "quick": ("O que é volkolak?", "Volkolak ou volkodlak é o nome do lobisomem no folclore eslavo. A palavra liga lobo e pele, e designa o homem que se transforma em lobo, seja por magia, maldição ou pacto. O termo aparece em várias línguas eslavas. A figura varia entre regiões e entre versões da história."),
        "paras": [
            ("O lobo na tradição eslava", [
                "O lobo é uma presença constante no folclore dos povos eslavos. Ele aparece em contos populares, em provérbios, em nomes próprios e nas crenças sobre lobisomens. Na Rússia, na Polônia, na Sérvia e na Bulgária, o animal está ligado à floresta, ao inverno e ao perigo noturno.",
                "A palavra eslava para lobo varia conforme o idioma: <em>volk</em> em russo, <em>wilk</em> em polonês, <em>vlk</em> em tcheco, <em>vuk</em> em sérvio. Todas vêm de uma raiz indo-europeia comum e estão presentes em nomes de pessoas, como o sérvio Vuk.",
            ]),
            ("Volkolak: o lobisomem eslavo", [
                "O <strong>volkolak</strong> ou <strong>volkodlak</strong> é o lobisomem do folclore eslavo. A etimologia da palavra é discutida, mas costuma ser ligada a “lobo” e a “pele” ou “pelo”: algo como “o de pele de lobo”. Em algumas regiões, a palavra designa o feiticeiro que se transforma em lobo por vontade própria; em outras, a vítima de uma maldição.",
                "As histórias sobre volkolaks incluem pactos com espíritos, roupas de pele de lobo e rituais noturnos. Em algumas versões, o lobisomem ataca rebanhos e pessoas; em outras, é um guerreiro que protege a aldeia. A figura muda de região para região.",
            ]),
            ("O lobo cinzento nos contos russos", [
                "Nos contos populares russos, o lobo cinzento aparece como personagem ambíguo. Em “Ivan Tsarevich e o Lobo Cinzento”, o lobo ajuda o herói a cumprir tarefas impossíveis, voa, fala e se torna aliado. O animal é esperto e poderoso, mas também imprevisível.",
                "Essa tradição tem paralelos com as fábulas europeias em que o lobo é o enganador ou o enganado. No conto russo, o lobo não é apenas mau: ele é um mestre que testa o herói e o ajuda a amadurecer.",
            ]),
            ("Tabela: o lobo eslavo", [
                ('table', [
                    ("Elemento", "Significado"),
                    ("Volkolak", "Lobisomem no folclore eslavo"),
                    ("Volk / wilk / vlk", "Lobo em russo, polonês e tcheco"),
                    ("Vuk", "Nome sérvio que significa lobo"),
                    ("Lobo cinzento", "Personagem dos contos populares russos"),
                ]),
            ]),
            ("O que aprender com o mito", [
                "A tradição eslava mostra o lobo como ser da floresta, do inverno e da transformação. O lobo é temido, mas também admirado e usado em nomes próprios. O volkolak transforma o medo da fera em uma história sobre os limites do corpo e da identidade.",
            ]),
        ],
        "faq": [
            ("O que é volkolak?", "É o lobisomem do folclore eslavo: um homem que se transforma em lobo por magia, maldição ou pacto."),
            ("Por que Vuk é um nome sérvio?", "Vuk significa lobo em sérvio. O nome é comum e foi usado por figuras históricas, como o linguista Vuk Karadžić."),
            ("Quem é o lobo cinzento dos contos russos?", "É um personagem dos contos populares, como “Ivan Tsarevich e o Lobo Cinzento”, que ajuda o herói em tarefas impossíveis."),
        ],
        "related": ["ivan-tsarevitch-e-o-lobo-cinzento", "rituais-para-virar-lobisomem", "lobo-na-mitologia-persa"],
    },
]

ARTICLES = []
for c in _CULTURAS:
    body = []
    for h2, blocks in c["paras"]:
        body.append(f"<h2>{h2}</h2>")
        for b in blocks:
            if isinstance(b, tuple) and b[0] == "table":
                rows = b[1]
                th = "".join(f"<th>{cell}</th>" for cell in rows[0])
                trs = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in r) + "</tr>" for r in rows[1:])
                body.append(f'<div class="b-table-wrap"><table class="b-table"><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
            else:
                body.append(f"<p>{b}</p>")
    body.append("<h2>Continue lendo</h2>")
    body.append(
        "<p>Este é um dos guias da série sobre o lobo na mitologia mundial. Veja o <a href=\"./lobo-significado-etimologia-simbolismo.html\">significado do lobo</a>, "
        "o <a href=\"./lobos-mitologia-nordica-gleipnir-garmr-managarmr.html\">guia dos lobos nórdicos</a> e todos os artigos de "
        "<a href=\"./mitologia-lobos.html\">Mitologia dos Lobos</a>. Para a ficção, leia <a href=\"../livro.html\">WolfRealm — A Origem</a>.</p>"
    )
    q, ans = c["quick"]
    ARTICLES.append({
        "slug": c["slug"],
        "title": c["title"],
        "seo_title": c["seo_title"],
        "desc": c["desc"],
        "category": "mitologia",
        "date": "2026-12-15",
        "keywords": c["keywords"],
        "related": c["related"],
        "body": body,
        "faq": c["faq"],
        "quick_answer": {"q": q, "a": ans},
    })

# Resposta rápida (40-55 palavras) para páginas com impressões no Search Console.
QUICK_ANSWERS = {
    "a-etimologia-de-lobo-e-lupus": ("Qual é o lobo em latim?", "Em latim, lobo é lupus. O acusativo lupum deu origem ao português lobo. A fêmea é lupa, e o adjetivo é lupinus, que originou lupino. A palavra latina também gerou lupanar, lúpus e o nome científico do lobo-cinzento, Canis lupus."),
    "apolo-liceu-o-deus-que-tambem-era-chamado-de-lobo": ("O que significa Apolo Liceu?", "Apolo Liceu (Lykeios) é o epíteto de Apolo ligado ao lobo, à luz ou ao Liceu de Atenas. O deus era invocado como protetor dos rebanhos e tinha um santuário perto do ginásio onde Aristóteles ensinou. O epíteto também se liga à luz e ao lugar."),
    "licaao-de-arcadia-a-origem-grega-do-lobisomem": ("Quem foi Licaão de Arcádia?", "Licaão foi um rei da Arcádia que serviu carne humana a Zeus e foi transformado em lobo. O mito, contado por Pausânias e Ovídio, é apontado como uma das origens gregas da licantropia e do lobisomem. A história ajuda a explicar o medo grego do canibalismo."),
    "zeus-liceu-o-deus-do-monte-onde-o-lobo-era-sagrado": ("O que era o culto de Zeus Liceu?", "Zeus Liceu era adorado no monte Licaion, na Arcádia, em uma festa chamada Liceia. O ritual incluía sacrifícios e a crença de que quem provasse carne humana virava lobo por nove anos. O rito era secreto e chamava a atenção dos autores antigos."),
    "gleipnir-a-corrente-feita-de-coisas-que-nao-existem": ("O que é Gleipnir?", "Gleipnir é a corrente mágica que prende Fenrir. Foi feita pelos anões com seis coisas que não existem e resistiu ao lobo mais forte do mundo. Týr perdeu a mão ao servir de garantia no teste. A fita parecia seda e só se rompe no fim do mundo."),
    "garmr-o-cao-lobo-que-guarda-o-reino-de-hel": ("Quem é Garmr?", "Garmr é o cão-lobo que uiva na caverna Gnipahellir antes do Ragnarök. Ele guarda o caminho para o reino de Hel e é comparado ao Cérbero grego, embora as fontes nórdicas não o descrevam com detalhes. Seu uivo é um dos sinais do fim do mundo."),
    "managarmr-e-o-ragnarok-os-lobos-do-fim-do-mundo": ("Quem é Mánagarmr?", "Mánagarmr é o cão da lua, filho de Fenrir. No Ragnarök ele devora a lua, o céu fica vermelho de sangue e o mundo caminha para o fim. As fontes nórdicas também ligam a lua ao lobo Hati. Ele é uma das criaturas que anunciam o fim dos tempos."),
    "bozkurt-o-lobo-cinzento-do-mundo-turco": ("O que significa Bozkurt?", "Bozkurt significa lobo cinzento em turco. É o animal ancestral dos povos túrquicos, ligado às lendas de Asena e Ergenekon, em que um lobo guia e protege o povo na origem da nação. A lenda de Ergenekon conta que ele guiou o povo para fora de um vale."),
    "o-simbolo-do-lobo": ("O que o lobo simboliza?", "O lobo simboliza força, lealdade, liberdade, instinto e perigo. O sentido depende da cultura: pode ser o animal de Odin, a loba que amamentou Rômulo e Remo ou o predador dos contos infantis. Também pode aparecer como imagem de instinto e de proteção da família."),
    "o-lobo-como-animal-de-poder": ("Qual é o significado do lobo como animal de poder?", "O lobo como animal de poder representa instinto, lealdade, família, comunicação e independência. A expressão vem de tradições indígenas e da espiritualidade moderna, e não de uma doutrina única. Cada tradição dá um sentido diferente ao animal, sem uma regra fixa."),
    "o-lobo-nos-proverbios-e-expressoes-brasileiros": ("Quais são as expressões com lobo?", "As expressões mais comuns são lobo em pele de cordeiro, lobo solitário, lobo do mar e o homem é o lobo do homem. Elas usam o lobo para falar de falsidade, solidão, experiência e violência. Elas mostram como o medo antigo do lobo virou linguagem do dia a dia."),
    "livros-para-quem-gosta-de-matrix": ("Quais livros ler se gostei de Matrix?", "Quem gosta de Matrix pode ler ficção científica e filosofia sobre realidade simulada, como Neuromancer, de William Gibson, e obras sobre a hipótese da simulação. WolfRealm — A Origem também mistura ficção científica, memória e filosofia. A obra de Gibson fala de realidade virtual, corporações e identidade."),
    "o-que-e-wolfrealm": ("O que é WolfRealm — A Origem?", "WolfRealm — A Origem é um romance de ficção científica e fantasia criado por LUXORION. A história acompanha Kael em 2147, em um universo de Doze Coroas, memória e um enigma sobre a última pergunta dos fundadores. A leitura é gratuita no navegador, sem cadastro."),
    "perguntas-frequentes-wolfrealm": ("WolfRealm é um livro ou uma marca?", "WolfRealm é o título de um romance de ficção científica e fantasia de LUXORION, publicado pela Realsociety. Não é uma marca de mochila nem um canal de vídeo. O texto completo está em realsociety.dev.br/livro.html e a leitura é gratuita, sem cadastro."),
    "romulo-e-remo-os-gemeos-criados-pela-loba": ("Quem eram Rômulo e Remo?", "Rômulo e Remo eram gêmeos filhos de Marte e da vestal Reia Sílvia. Foram amamentados pela loba capitolina e criados pelo pastor Fáustulo. Rômulo fundou Roma e matou Remo na disputa pelo poder. A loba se tornou o símbolo da cidade de Roma até hoje."),
    "lobo-significado-etimologia-simbolismo": ("Qual é o significado do lobo?", "O lobo representa instinto, lealdade, liberdade e perigo. Em latim é lupus, e a raiz indo-europeia do nome aparece do grego lykos ao inglês wolf. Cada cultura projeta no animal seus próprios valores. O animal também aparece em sonhos, na heráldica e na arte."),
    "licaao-apolo-liceu-zeus-liceu-mitologia-grega": ("Qual é a origem grega do lobisomem?", "A origem mais citada é o mito de Licaão, rei da Arcádia transformado em lobo por Zeus. O culto de Zeus Liceu no monte Licaion incluía um ritual em que quem provava carne humana podia virar lobo por nove anos."),
    "lobos-mitologia-nordica-gleipnir-garmr-managarmr": ("Quais são os principais lobos da mitologia nórdica?", "Os principais são Fenrir, o lobo acorrentado com Gleipnir; Garmr, o cão-lobo de Gnipahellir; Mánagarmr, o cão da lua; Hati e Sköll, que perseguem lua e sol; e Geri e Freki, os lobos de Odin. As fontes são as eddas islandesas, escritas no século XIII."),
}


def apply_quick_answers(articles: list[dict]) -> list[dict]:
    for a in articles:
        if "quick_answer" not in a and a["slug"] in QUICK_ANSWERS:
            q, ans = QUICK_ANSWERS[a["slug"]]
            a["quick_answer"] = {"q": q, "a": ans}
    return articles
