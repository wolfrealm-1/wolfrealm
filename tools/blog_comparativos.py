#!/usr/bin/env python3
"""Artigos comparativos ("X ou Y: quem é mais forte?" e "X ou Y: diferença").

Páginas de fundo de funil para buscas de decisão e dúvida. Cada artigo tem
resposta rápida, tabela comparativa, seções próprias, FAQ e links internos.
"""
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
        "lobisomem-ou-lobo-quem-e-mais-forte",
        "Lobisomem ou lobo: quem é mais forte?",
        "Lobisomem ou lobo: quem é mais forte? Comparação completa",
        "Lobisomem ou lobo: quem vence em força, velocidade, resistência e fraqueza? Compare o folclore do lobisomem com o lobo-cinzento real, com tabela e veredito por cenário.",
        ["lobisomem ou lobo", "quem e mais forte lobisomem ou lobo", "lobisomem vs lobo", "lobo ou lobisomem", "lobisomem mais forte que lobo", "lobo cinzento força", "lobisomem folclore"],
        ("Quem é mais forte: lobisomem ou lobo?", "Depende do critério. No folclore, o lobisomem vence em força e resistência porque é sobrenatural, imune a armas comuns e fraco só diante da prata em muitas versões. Na vida real, o lobo vence porque o lobisomem não existe: o lobo-cinzento pesa 30 a 70 kg e tem instinto de caça. Em velocidade e faro, o lobo real é competitivo; em imortalidade e resistência a ferimentos, o lobisomem das lendas leva vantagem."),
        [
            ("A pergunta não tem uma resposta única", [
                "Comparar um lobisomem com um lobo é comparar duas coisas de naturezas diferentes: uma criatura do folclore e um animal real. Por isso, a resposta muda conforme o critério. Se a pergunta é sobre força bruta dentro das lendas, o lobisomem costuma vencer: ele é descrito como mais forte que um homem, capaz de arrancar portas e resistir a golpes que matariam uma pessoa. Se a pergunta é sobre o que existe de fato na natureza, o lobo vence por ausência de adversário: o lobisomem é ficção.",
                "O jeito mais honesto de responder é separar os cenários. Em um duelo de folclore contra folclore, valem as regras da lenda: lua cheia, prata, água corrente, transformação. Em um duelo de folclore contra biologia, o lobo-cinzento (Canis lupus) tem peso de 30 a 70 kg, mordida potente e comportamento de matilha. A comparação abaixo organiza os dois universos sem misturar as regras.",
            ]),
            ("Força e resistência: o lobisomem do folclore", [
                "Nas tradições europeias e latino-americanas, o lobisomem é descrito como um humano transformado em lobo, ou em um híbrido de homem e lobo, com força sobre-humana. Em muitas versões, ele é invulnerável a armas comuns e só pode ser ferido com bala de prata, estaca, ferro ou outros objetos rituais. A resistência a ferimentos é o seu maior trunfo: enquanto o lobo real sangra e recua, o lobisomem de lenda continua lutando.",
                "Há também versões em que o lobisomem é um predador de rebanhos, não um combatente. Nesses relatos, ele ataca ovelhas e cavalos à noite e foge de pessoas armadas. O caso de Peter Stumpp, executado em 1589, e o de Thiess, o Velho, julgado em 1691, mostram que a crença era aplicada a pessoas reais acusadas de crimes. Fora do processo judicial, a criatura mítica mantém a aura de força que a tornou famosa.",
            ]),
            ("Velocidade e instinto: o lobo real", [
                "O lobo-cinzento real corre a cerca de 50 a 60 km/h em distâncias curtas e mantém um trote resistente por horas. Ele tem faro apurado, audição aguda e instinto de caça em grupo. Em um confronto com um humano comum, o lobo é obviamente mais forte e mais rápido. Em um confronto com o lobisomem das lendas, o lobo leva vantagem em coerência biológica: não precisa de lua cheia, não perde a forma e não teme a prata.",
                "A comparação de instinto também favorece o lobo em termos de realismo. O lobo caça para comer, evita riscos desnecessários e conhece o próprio território. O lobisomem, nas lendas, costuma agir por compulsão, maldição ou desejo, o que o torna imprevisível. Imprevisibilidade pode ser força em uma história, mas é desvantagem em um confronto direto: quem luta com raiva costuma errar mais do que quem luta com método.",
            ]),
            ("Quem vence em cada cenário", [
                ("table", [
                    ("Critério", "Vencedor", "Por quê"),
                    ("Força bruta (folclore)", "Lobisomem", "Sobrenatural, mais forte que um humano e resistente a armas comuns"),
                    ("Existência real", "Lobo", "O lobisomem é criatura do folclore; o lobo-cinzento é animal real"),
                    ("Velocidade e faro", "Empate", "O lobo corre 50–60 km/h e tem faro apurado; o lobisomem varia por lenda"),
                    ("Resistência a ferimentos", "Lobisomem", "Em muitas versões, só a prata ou rituais o ferem"),
                    ("Inteligência de caça", "Lobo", "Caça em matilha, conhece território e evita riscos"),
                    ("Fraqueza decisiva", "Lobisomem", "Prata, lua cheia, água corrente e rituais de exorcismo"),
                ]),
                "A tabela mostra por que a resposta popular é “o lobisomem é mais forte”, enquanto a resposta biológica é “o lobo é mais forte”. As duas estão certas dentro do seu próprio quadro. O erro é misturar os quadros: aplicar a força sobre-humana do folclore a um animal real ou exigir que a lenda obedeça à biologia. Para uma história ou jogo, o lobisomem costuma ser o adversário mais perigoso; para entender a natureza, o lobo é o protagonista.",
            ]),
            ("O veredito em uma frase", [
                "Se o duelo acontece no mundo das lendas, o lobisomem vence em força e resistência, e o lobo vence em método e previsibilidade. Se o duelo acontece no mundo real, o lobo vence por desistência do adversário: o lobisomem não existe. Em WolfRealm — A Origem, o lobo tem outro sentido: não é uma fera de combate, mas o símbolo da percepção que fareja o que foi apagado. O Reino dos Lobos não é um lugar de luta; é uma forma de olhar.",
                "Para continuar a comparação, leia <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a>, <a href=\"./rituais-para-virar-lobisomem.html\">Rituais para virar lobisomem</a> e <a href=\"./lobisomem-ou-vampiro-quem-e-mais-forte.html\">Lobisomem ou vampiro</a>.",
            ]),
        ],
        [
            ("Lobisomem ou lobo: quem ganha na força?", "No folclore, o lobisomem ganha em força e resistência por ser sobrenatural. Na vida real, não há comparação possível: o lobisomem não existe e o lobo-cinzento é um animal real."),
            ("Lobisomem tem medo de lobo?", "Nas lendas, não há uma regra única. Em algumas versões, lobos de verdade reconhecem o lobisomem como semelhante; em outras, a criatura é tratada como uma fera solitária que evita outros lobos."),
            ("Qual é a fraqueza do lobisomem?", "Em muitas versões, a bala de prata, o fogo, o ferro, a água corrente e rituais com sal e reza. A lua cheia e a prata foram popularizadas pela literatura e pelo cinema dos séculos XIX e XX."),
        ],
        ["reino-dos-lobos", "rituais-para-virar-lobisomem", "arranhao-de-lobisomem"],
    ),
    _A(
        "lobo-ou-cachorro-qual-e-mais-forte",
        "Lobo ou cachorro: qual é mais forte?",
        "Lobo ou cachorro: qual é mais forte? Lobo vs cão comparados",
        "Lobo ou cachorro: quem vence em força, mordida e resistência? Compare o lobo-cinzento com cães de grande porte e entenda a diferença entre animal selvagem e doméstico.",
        ["lobo ou cachorro", "lobo vs cachorro", "qual e mais forte lobo ou cachorro", "lobo ou cao", "lobo cinzento vs pitbull", "lobo vs pastor alemao", "diferenca entre lobo e cachorro"],
        ("Quem é mais forte: lobo ou cachorro?", "Em tamanho igual, o lobo vence: tem mordida mais forte, instinto de caça e resistência para correr por horas. Cães de raças gigantes, como mastins e dinamarqueses, podem pesar mais de 80 kg e vencer em peso bruto contra um lobo de 40 kg. Na maioria dos confrontos reais, porém, o lobo evita o cão e o cão evita o lobo."),
        [
            ("O que a comparação mede", [
                "“Lobo ou cachorro” é uma comparação desigual porque “cachorro” abrange de um chihuahua de 2 kg a um mastim de 100 kg. O lobo-cinzento é uma única espécie, Canis lupus, com peso típico entre 30 e 70 kg, mordida forte e comportamento selvagem. O cachorro é o mesmo lobo domesticado, Canis lupus familiaris, moldado por milênios de seleção humana para funções diferentes: guarda, pastoreio, caça, companhia.",
                "Por isso a pergunta útil é: qual é mais forte em condições iguais? Se compararmos animais de porte semelhante, o lobo leva vantagem em força de mordida, resistência e instinto de sobrevivência. Se compararmos o lobo com as maiores raças de cães, o cão vence em peso, mas não necessariamente em técnica. E se considerarmos o contexto real, os dois tendem a evitar o confronto: o risco de ferimento é alto para ambos.",
            ]),
            ("Força, mordida e endurance", [
                "O lobo-cinzento tem crânio robusto, mandíbula potente e dentes adaptados a segurar e cortar. Sua força não está só na mordida: está na capacidade de correr longas distâncias, resistir ao frio e coordenar ataques em matilha. Um lobo sozinho raramente enfrenta um cão de grande porte de frente; em grupo, cerca, desgasta e ataca pelos flancos.",
                "Um cão de raça grande e treinada para guarda ou briga pode ter mais massa muscular e mais peso. O pitbull, por exemplo, pesa de 15 a 30 kg, menos que um lobo adulto, mas tem grande tenacidade. Raças gigantes passam de 70 kg, mas tendem a ser mais lentas e menos resistentes a longas perseguições. A força bruta depende do tamanho; a capacidade de luta prolongada depende da seleção e do condicionamento.",
            ]),
            ("Comportamento: o que muda tudo", [
                "Cães foram selecionados para conviver com humanos e, muitas vezes, para depender deles. Um cão doméstico pode ser corajoso e leal, mas não foi criado para sobreviver sozinho na natureza. O lobo foi. Ele conhece o terreno, economiza energia, evita riscos e ataca quando tem vantagem. Em um confronto fora de casa, essa diferença de ambiente pesa mais do que alguns quilos de músculo.",
                "Além disso, o lobo tem um repertório de comunicação e caça coletiva que o cão comum não aprende em vida. Em contrapartida, cães treinados para guarda podem ser mais agressivos em defesa do território. A conclusão prática é que o lobo é mais forte em condições naturais, mas não é invencível: um cão grande e decidido pode ferir gravemente um lobo, e o lobo evitará o combate se puder.",
            ]),
            ("Tabela: lobo contra cão", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Cão doméstico"),
                    ("Peso típico", "30–70 kg", "2–100 kg según la raça"),
                    ("Mordida", "Muito forte, crânio robusto", "Varia; forte em raças grandes"),
                    ("Resistência", "Alta, corre por horas", "Varia; menor em longas distâncias"),
                    ("Instinto", "Caça em matilha, território selvagem", "Depende da raça e do adestramento"),
                    ("Relação com humanos", "Evita pessoas", "Depende do dono e do contexto"),
                ]),
                "Na tabela, o lobo ganha em resistência e instinto; o cão pode ganhar em peso máximo, dependendo da raça. Em igualdade de porte, o lobo é mais forte. Contra um cão gigante, o peso do cão pode compensar. Para o leitor que procura uma resposta curta: lobo em condições selvagens; cachorro se for um mastim bem maior e estiver defendendo o seu território.",
            ]),
            ("Veredito e links", [
                "O lobo é mais forte que o cachorro na maioria dos cenários naturais, especialmente em porte semelhante. O cachorro só leva vantagem quando o tamanho da raça supera o do lobo ou quando o confronto ocorre na defesa de casa, com um cão treinado. Ainda assim, o encontro real entre os dois costuma terminar em fuga, não em luta: ambos medem o risco.",
                "Para entender o lobo como animal social, leia <a href=\"./a-matilha-como-rede-descentralizada.html\">A matilha como rede descentralizada</a>, <a href=\"./o-mito-do-lobo-alfa-e-a-matilha-como-metafora-social.html\">O mito do lobo alfa</a> e <a href=\"./lobo-ou-leao-quem-e-mais-forte.html\">Lobo ou leão</a>.",
            ]),
        ],
        [
            ("Um pitbull ganha de um lobo?", "Em porte semelhante, o lobo leva vantagem em mordida, resistência e instinto. Um pitbull adulto pesa menos que um lobo-cinzento típico; é um cão forte e tenaz, mas não foi feito para sobreviver na natureza."),
            ("Lobo e cachorro são a mesma espécie?", "Sim. O cão doméstico é uma subespécie do lobo-cinzento, Canis lupus familiaris. A domesticação começou há dezenas de milhares de anos."),
            ("Qual é a diferença entre lobo e cachorro?", "O lobo é selvagem, vive em matilha familiar e tem instinto de caça; o cachorro foi selecionado por humanos para tarefas e companhia, com tamanho, focinho e comportamento muito variáveis."),
        ],
        ["reino-dos-lobos", "lobo-ou-leao-quem-e-mais-forte", "a-matilha-como-rede-descentralizada"],
    ),
    _A(
        "fenrir-ou-lobisomem-quem-e-mais-forte",
        "Fenrir ou lobisomem: quem é mais forte?",
        "Fenrir ou lobisomem: quem é mais forte? Comparação",
        "Fenrir, o lobo cósmico da mitologia nórdica, contra o lobisomem do folclore: quem vence em força, tamanho e fraqueza? Tabela e veredito mitológico.",
        ["fenrir ou lobisomem", "fenrir vs lobisomem", "quem e mais forte fenrir ou lobisomem", "fenrir lobo mitologia nordica", "lobisomem ou fenrir", "fenrir força", "lobisomem fraqueza"],
        ("Quem é mais forte: Fenrir ou lobisomem?", "Fenrir vence com folga. Na mitologia nórdica, ele é o lobo cósmico filho de Loki, que quebra correntes, só pode ser preso com a fita mágica Gleipnir e devora Odin no Ragnarök. O lobisomem é uma criatura de escala humana, limitada pela lua, pela prata e pelo corpo de homem transformado."),
        [
            ("Escalas diferentes", [
                "Fenrir e lobisomem são criaturas de tradições distintas e de escalas distintas. Fenrir pertence à mitologia nórdica: é filho de Loki, cresce sem parar, assusta os deuses e participa do fim do mundo. O lobisomem pertence ao folclore europeu e latino-americano: é um ser humano que se transforma em lobo, geralmente à noite ou em datas específicas, e tem fraquezas rituais como a prata e a água corrente.",
                "Comparar os dois é como comparar um furacão com um lobo de verdade. O lobo de verdade é forte; o furacão é de outra ordem. Fenrir não é apenas mais forte que o lobisomem: ele age em escala cósmica, mexendo com o destino dos deuses. O lobisomem age em escala de aldeia, atacando rebanhos e assustando vizinhos. A diferença de escala resolve a maior parte da pergunta.",
            ]),
            ("A força de Fenrir na mitologia nórdica", [
                "Os deuses tentaram prender Fenrir com Lædingr e Dromi, duas correntes forjadas por eles. O lobo quebrou as duas. Diante disso, os anões forjaram Gleipnir, uma fita feita de seis coisas que não existem — o som do passo de um gato, a barba de uma mulher, as raízes de uma montanha, os tendões de um urso, o hálito de um peixe e a saliva de um pássaro. A fita parecia um simples laço de seda.",
                "Fenrir só aceitou ser atado se um dos deuses colocasse a mão na sua boca como garantia. Týr aceitou. Quando o lobo percebeu que estava preso, mordeu e perdeu a mão do deus. No Ragnarök, Fenrir se solta, devora Odin e é finalmente morto por Víðarr. Em termos de força, Fenrir é uma das criaturas mais poderosas da mitologia nórdica, ao lado de Jörmungandr e do próprio Surt.",
            ]),
            ("O que o lobisomem pode fazer", [
                "O lobisomem, em suas versões mais generosas, é mais forte que um humano, resiste a armas comuns e pode se transformar à vontade ou por maldição. Em algumas lendas, é imune a balas comuns e só morre com prata; em outras, é um doente que precisa de exorcismo. Mesmo na versão mais poderosa, ele continua sendo um corpo material, do tamanho de um homem ou de um lobo grande, com limites físicos.",
                "Além disso, o lobisomem tem fraquezas conhecidas e exploráveis: prata, lua, rituais, água corrente, nome de batismo. Fenrir não tem uma fraqueza simples: ele é preso por uma fita mágica proposta pelos deuses com um truque, não por um caçador com bala de prata. Em um confronto direto, Fenrir simplesmente engoliria o lobisomem, como engole o próprio Odin no fim dos tempos.",
            ]),
            ("Tabela: Fenrir contra lobisomem", [
                ("table", [
                    ("Critério", "Fenrir", "Lobisomem"),
                    ("Origem", "Mitologia nórdica; filho de Loki", "Folclore europeu e latino-americano"),
                    ("Escala", "Cósmica; cresce sem limite", "Humana; homem transformado"),
                    ("Prisão", "Gleipnir, fita mágica dos anões", "Correntes, grades ou rituais de exorcismo"),
                    ("Fraqueza", "Gleipnir e o fim dos tempos", "Prata, água, lua e rituais"),
                    ("Poder máximo", "Devora Odin no Ragnarök", "Força sobre-humana e resistência a armas"),
                ]),
                "A tabela confirma a resposta: Fenrir vence em todos os critérios de força e escala. O lobisomem só teria chance em uma história em que o autor decidisse mudar as regras, por exemplo, colocando prata no caminho de Fenrir. Mas a prata não é uma fraqueza de Fenrir nas fontes nórdicas; o que o prende é Gleipnir, e só temporariamente.",
            ]),
            ("Veredito", [
                "Fenrir é mais forte que o lobisomem. O resultado não é surpresa: um é o lobo do fim do mundo, o outro é o lobo da noite da aldeia. Para o leitor de WolfRealm, a comparação é útil porque ajuda a ver como o universo de LUXORION trabalha com os dois níveis: o cosmo nórdico e o susto doméstico. O <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a> não é uma reencenação do Ragnarök, mas usa imagens semelhantes para falar de perguntas que valem mais que respostas.",
                "Leia também <a href=\"./fenrir-o-lobo-que-quebra-correntes.html\">Fenrir: o lobo que quebra correntes</a>, <a href=\"./lobos-mitologia-nordica-gleipnir-garmr-managarmr.html\">Os lobos da mitologia nórdica</a> e <a href=\"./primeiro-lobo-de-wolfrealm-ou-fenrir-quem-e-mais-forte.html\">Primeiro lobo de WolfRealm ou Fenrir</a>.",
            ]),
        ],
        [
            ("Fenrir é mais forte que Odin?", "Sim, no Ragnarök. Segundo as fontes nórdicas, Fenrir se solta, devora Odin e só é morto depois por Víðarr, filho de Odin."),
            ("Qual é a fraqueza de Fenrir?", "Gleipnir, a fita mágica forjada pelos anões, que parecia seda e prendeu o lobo até o fim do mundo. Não há registro de que a prata o afete."),
            ("O lobisomem pode vencer Fenrir?", "Nas regras das lendas, não. Fenrir é uma criatura cósmica; o lobisomem é humano e tem fraquezas rituais. Só uma história nova poderia inverter o resultado."),
        ],
        ["reino-dos-lobos", "fenrir-o-lobo-que-quebra-correntes", "lobos-mitologia-nordica-gleipnir-garmr-managarmr"],
    ),
    _A(
        "lobisomem-ou-vampiro-quem-e-mais-forte",
        "Lobisomem ou vampiro: quem é mais forte?",
        "Lobisomem ou vampiro: quem é mais forte? Comparação",
        "Lobisomem ou vampiro: força, velocidade, imortalidade e fraquezas. Compare as duas criaturas do folclore e das lendas modernas e veja quem vence em cada cenário.",
        ["lobisomem ou vampiro", "lobisomem vs vampiro", "quem e mais forte lobisomem ou vampiro", "vampiro ou lobisomem", "lobisomem ou dracula", "vampiro fraqueza", "lobisomem fraqueza"],
        ("Quem é mais forte: lobisomem ou vampiro?", "Depende do critério. O lobisomem vence em força física bruta e combate corpo a corpo. O vampiro vence em inteligência, velocidade, hipnose, imortalidade e recursos. Nas fraquezas, os dois empatam: o lobisomem teme a prata, e o vampiro teme o sol, a estaca e a água corrente."),
        [
            ("Duas criaturas, duas lógicas", [
                "Lobisomem e vampiro são as duas criaturas mais famosas do folclore europeu e da ficção moderna, mas não pertencem à mesma lógica. O lobisomem é uma criatura da força: representa o instinto, a transformação do corpo, a fera que se solta. O vampiro é uma criatura da sedução e do controle: representa a morte que não morre, a inteligência predadora, o aristocrata que hipnotiza a vítima antes de morder.",
                "Por isso, a resposta a “quem é mais forte?” depende do tipo de luta. Em uma briga direta, sem armas e sem preparação, o lobisomem costuma levar vantagem, porque é descrito como mais forte que um homem e capaz de rasgar e morder com fúria. Em uma disputa de longo prazo, com planejamento, recursos e manipulação, o vampiro leva vantagem: ele é imortal, paciente e muitas vezes mais inteligente que o adversário.",
            ]),
            ("Força física e velocidade", [
                "O lobisomem é a criatura do corpo. Nas lendas modernas, ele tem força sobre-humana, garras, presas e reflexos rápidos. Em algumas versões, é imune a armas comuns e só pode ser ferido com prata. A sua fraqueza é a perda de controle: o lobisomem luta com raiva, o que pode ser força, mas também é previsível. Quem tem frieza consegue explorar a impulsividade da fera.",
                "O vampiro também é forte e rápido, e em versões modernas chega a ser muito mais rápido que um humano. Mas a sua força varia muito conforme a obra: Drácula, de Bram Stoker, tem força sobre-humana e pode se transformar em morcego, lobo e névoa; vampiros mais recentes são esportistas ou quase invulneráveis. A vantagem do vampiro não é a força bruta, e sim a combinação de força, charme, invisibilidade e imortalidade.",
            ]),
            ("Fraquezas: o que decide a luta", [
                "As fraquezas são o ponto mais interessante da comparação, porque mudam conforme a lenda. O lobisomem teme a prata em muitas versões, e às vezes a lua cheia, a água corrente e rituais de exorcismo. O vampiro teme o sol, a estaca no coração, a água corrente, o alho e símbolos religiosos, dependendo da tradição. Os dois têm fraquezas exploráveis: nenhum é invencível.",
                "Em um confronto prático, o caçador pode usar prata contra o lobisomem e sol ou estaca contra o vampiro. Se o lobisomem e o vampiro lutarem entre si, o resultado depende de quem tiver acesso às fraquezas do outro. O lobisomem poderia rasgar o vampiro, mas o vampiro poderia hipnotizá-lo ou fugir em forma de morcego. A luta tende a ser decidida pela preparação, não pela força.",
            ]),
            ("Tabela: lobisomem contra vampiro", [
                ("table", [
                    ("Critério", "Lobisomem", "Vampiro"),
                    ("Força bruta", "Muito alta, sobre-humana", "Alta, variável"),
                    ("Velocidade", "Alta", "Muito alta em muitas versões"),
                    ("Inteligência e estratégia", "Baixa a média; age por instinto", "Alta; planeja e manipula"),
                    ("Imortalidade", "Não; é humano transformado", "Sim; pode viver séculos"),
                    ("Fraquezas", "Prata, lua, água, rituais", "Sol, estaca, água corrente, alho"),
                    ("Veredito", "Vence em combate direto", "Vence em longo prazo e preparação"),
                ]),
                "A tabela resume o empate: o lobisomem é mais forte no corpo, o vampiro é mais forte na mente e no tempo. Em uma história de terror, o vampiro costuma ser o vilão mais perigoso porque planeja; o lobisomem costuma ser a ameaça mais imediata porque ataca. Os dois são igualmente eficazes para assustar — cada um à sua maneira.",
            ]),
            ("Veredito", [
                "Se você precisa de uma resposta única: o lobisomem vence em força física e em um combate direto; o vampiro vence em inteligência, imortalidade e estratégia. Os dois têm fraquezas conhecidas, e nenhum vence sempre. A comparação depende menos das criaturas e mais do tipo de história que você quer contar.",
                "Para o folclore do lobisomem, leia <a href=\"./rituais-para-virar-lobisomem.html\">Rituais para virar lobisomem</a> e <a href=\"./lobisomem-ou-lobo-quem-e-mais-forte.html\">Lobisomem ou lobo</a>. Para o universo de WolfRealm, o artigo <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a> mostra como o lobo aparece como símbolo de percepção, e não como monstro.",
            ]),
        ],
        [
            ("Quem ganha entre lobisomem e vampiro?", "Em combate direto, o lobisomem costuma vencer pela força bruta. Em uma disputa de longo prazo, o vampiro vence pela inteligência, imortalidade e capacidade de planejar."),
            ("Vampiro pode virar lobisomem?", "Nas lendas, não há regra única. Em algumas obras modernas, as condições são separadas; em outras, as duas criaturas são tratadas como espécies diferentes de mortos-vivos."),
            ("Qual é a fraqueza do vampiro?", "O sol, a estaca no coração, a água corrente, o alho e símbolos religiosos, variando conforme a tradição e a obra."),
        ],
        ["reino-dos-lobos", "rituais-para-virar-lobisomem", "lobisomem-ou-lobo-quem-e-mais-forte"],
    ),
    _A(
        "lobo-ou-leao-quem-e-mais-forte",
        "Lobo ou leão: quem é mais forte?",
        "Lobo ou leão: quem é mais forte? Lobo vs leão comparados",
        "Lobo ou leão: quem vence em um combate? Compare peso, mordida, estratégia e comportamento de caça do lobo-cinzento e do leão africano, com tabela e veredito.",
        ["lobo ou leao", "lobo vs leao", "quem e mais forte lobo ou leao", "leao ou lobo", "lobo contra leao", "leao peso", "lobo peso"],
        ("Quem é mais forte: lobo ou leão?", "O leão vence em um combate individual: um macho adulto pesa de 150 a 250 kg, contra 30 a 70 kg de um lobo-cinzento. O lobo leva vantagem em resistência para corridas longas e em cooperação de matilha. Contra um grupo de lobos, o leão ainda é favorito, mas pode ser ferido ou recuar."),
        [
            ("A diferença de porte", [
                "A comparação mais direta entre lobo e leão começa pelo peso. O leão (Panthera leo) adulto macho pesa entre 150 e 250 kg; as fêmeas ficam entre 100 e 180 kg. O lobo-cinzento (Canis lupus) adulto pesa entre 30 e 70 kg, com alguns exemplares chegando a 80 kg. Mesmo um lobo enorme pesa menos da metade de um leão médio. Em um confronto físico, essa diferença de massa é decisiva.",
                "O leão também tem garras retráteis, patas dianteiras muito fortes e mandíbula capaz de esmagar ossos. O lobo tem mordida potente e dentes adaptados a cortar, mas não tem garras retráteis nem a mesma musculatura de combate corpo a corpo. O leão passou evolutivamente a derrubar presas grandes sozinho ou em pequeno grupo; o lobo depende mais da matilha para derrubar presas maiores que ele.",
            ]),
            ("Onde o lobo leva vantagem", [
                "O lobo vence em resistência: consegue trotar por horas e correr distâncias longas a 50–60 km/h em curtos intervalos. O leão é explosivo: corre rápido em distâncias curtas, mas desiste rápido de perseguições longas e passa muito tempo descansando. Em uma disputa de desgaste, o lobo teria mais fôlego, embora isso não seja suficiente para compensar a diferença de tamanho.",
                "O lobo também vive e caça em matilha, com comunicação e estratégia de cerco. Uma matilha de cinco ou seis lobos pode incomodar um leão, atacando pelas costas e recuando. Mas o leão adulto é um predador de topo com couro grosso, juba que protege o pescoço e experiência em lidar com predadores que atacam em grupo, como hienas. O resultado de um encontro raro entre matilha e leão costuma ser o leão evitando o confronto.",
            ]),
            ("Estratégia e território", [
                "Lobos e leões raramente se encontram na natureza: o lobo-cinzento vive no hemisfério norte, em florestas, tundras e montanhas; o leão africano vive em savanas e áreas abertas da África. A comparação é, portanto, teórica e serve para medir força relativa. Em um cenário imaginário, o ambiente mudaria tudo: em uma savana aberta, o leão tem vantagem; em uma floresta escura, o lobo poderia usar o terreno para emboscar e recuar.",
                "No confronto direto, o leão é mais forte e mais bem armado para matar uma presa grande. O lobo é mais rápido em longas distâncias e mais cooperativo. Em uma luta individual, o leão vence com facilidade. Em um encontro entre matilha e leão, o leão ainda é favorito, mas uma mordida no rosto ou nas patas pode custar caro. Por isso, os dois tendem a evitar o risco quando podem.",
            ]),
            ("Tabela: lobo contra leão", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Leão africano"),
                    ("Peso adulto", "30–70 kg", "150–250 kg (macho)"),
                    ("Armas", "Mordida forte, dentes cortantes", "Mordida potente, garras retráteis"),
                    ("Resistência", "Alta; corre longas distâncias", "Explosivo; desiste rápido"),
                    ("Caça", "Em matilha, por cerco e desgaste", "Solitário ou em grupo pequeno, por emboscada"),
                    ("Veredito", "Vence em resistência e cooperação", "Vence no combate individual"),
                ]),
                "A tabela deixa claro que a força bruta é do leão e a resistência é do lobo. Em uma luta de um contra um, o leão vence; em uma análise de adaptação, os dois são igualmente impressionantes. Para o leitor brasileiro, vale lembrar que o lobo-guará não é um lobo de verdade e que a onça-pintada é o maior felino das Américas.",
            ]),
            ("Veredito", [
                "O leão é mais forte que o lobo em um confronto direto, por causa do porte, das garras e da força física. O lobo só leva vantagem em resistência e em cooperação de matilha. Se o duelo fosse em uma floresta e o lobo pudesse escolher o terreno, ainda seria difícil: o leão continua sendo um predador de topo.",
                "Para comparar com outro felino, leia <a href=\"./lobo-ou-onca-pintada-quem-e-mais-forte.html\">Lobo ou onça-pintada</a> e <a href=\"./lobo-ou-urso-quem-e-mais-forte.html\">Lobo ou urso</a>. Para o contexto mitológico, veja <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a> e o dossiê <a href=\"./mitologia-lobos.html\">Mitologia dos Lobos</a>.",
            ]),
        ],
        [
            ("Um leão ganha de quantos lobos?", "Depende do cenário. Contra dois ou três lobos, o leão tem grande vantagem. Contra uma matilha maior, o leão pode ser ferido e recuar, mas continua sendo o adversário mais forte individualmente."),
            ("Quem é mais rápido, lobo ou leão?", "Os dois correm em velocidades parecidas em sprint, cerca de 50 a 60 km/h. O lobo mantém o trote por muito mais tempo; o leão depende de explosões curtas."),
            ("Leão e lobo vivem no mesmo lugar?", "Não. O lobo-cinzento vive no hemisfério norte; o leão africano vive na África. Um encontro natural entre os dois é praticamente impossível."),
        ],
        ["reino-dos-lobos", "lobo-ou-onca-pintada-quem-e-mais-forte", "lobo-na-mitologia-indiana"],
    ),
    _A(
        "lobo-ou-onca-pintada-quem-e-mais-forte",
        "Lobo ou onça-pintada: quem é mais forte?",
        "Lobo ou onça-pintada: quem é mais forte? Comparação",
        "Lobo ou onça-pintada: quem vence em um confronto? Compare o lobo-cinzento e a onça-pintada, com peso, mordida, habitat e veredito por cenário.",
        ["lobo ou onca pintada", "lobo vs onca pintada", "quem e mais forte lobo ou onca", "onca pintada vs lobo", "onca pintada forca", "lobo cinzento vs onca", "onca ou lobo"],
        ("Quem é mais forte: lobo ou onça-pintada?", "A onça-pintada vence em um combate individual. Ela pesa de 56 a 140 kg, tem a mordida mais forte entre os grandes felinos em relação ao tamanho e caça jacarés e capivaras. O lobo-cinzento pesa de 30 a 70 kg e depende da matilha. Em grupo, os lobos podem incomodar a onça, mas a onça é favorita em qualquer confronto corpo a corpo."),
        [
            ("Dois predadores de topo", [
                "O lobo-cinzento é o predador de topo de boa parte do hemisfério norte: caça veados, alces, bisões e animais domésticos, geralmente em matilha. A onça-pintada (Panthera onca) é o maior felino das Américas e o predador de topo da Amazônia, do Pantanal e do Cerrado. Ela é solitária, territorial e capaz de matar presas muito maiores que ela, como jacarés, antas e até gado.",
                "Comparar os dois é comparar estilos de caça diferentes. O lobo é um corredor de longa distância que desgasta a presa em grupo. A onça é uma emboscadora muscular que salta sobre a presa e a mata com uma mordida na cabeça ou no pescoço. Em um confronto direto, a onça tem a vantagem da força e das garras; o lobo tem a vantagem da cooperação, se estiver acompanhado.",
            ]),
            ("Força e mordida", [
                "A onça-pintada tem a mordida mais forte entre os grandes felinos em proporção ao tamanho do crânio, capaz de perfurar a pele e o casco de répteis e de animais de couro grosso. Ela também tem mandíbula robusta, patas maciças e garras retráteis. Seu peso típico fica entre 60 e 100 kg, com machos de até 130 kg em algumas regiões.",
                "O lobo-cinzento tem mordida forte e dentes adaptados a cortar, mas não tem garras retráteis nem a mesma estrutura de combate. Em um duelo individual, a diferença de porte e de armas é grande: mesmo um lobo grande de 60 kg enfrentaria uma onça de 90 kg com vantagem para a onça. Em uma matilha, o lobo pode cercar e atacar pelos flancos, mas a onça tem a opção de subir em árvores ou recuar para a água, onde é excelente nadadora.",
            ]),
            ("Onde cada um leva vantagem", [
                "O lobo leva vantagem em resistência para viagens longas e em cooperação. Uma matilha pode percorrer dezenas de quilômetros por dia e atacar em grupo. A onça leva vantagem em força explosiva, mordida e capacidade de matar sozinha. Ela não precisa de um grupo para derrubar uma presa grande.",
                "O ambiente também muda o resultado. Na floresta fechada, a onça é mais ágil e se camufla; na savana ou tundra, o lobo usa a resistência. Como os dois não vivem no mesmo continente — o lobo-cinzento não é nativo das Américas do Sul e a onça não vive no hemisfério norte —, a comparação é teórica. Vale lembrar que o lobo-guará brasileiro é outro animal, bem menor e parente distante.",
            ]),
            ("Tabela: lobo contra onça-pintada", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Onça-pintada"),
                    ("Peso adulto", "30–70 kg", "56–140 kg"),
                    ("Mordida", "Forte, adaptada a cortar", "Muito forte, perfura crânio e casco"),
                    ("Garras", "Não retráteis", "Retráteis e potentes"),
                    ("Caça", "Em matilha, por desgaste", "Solitária, por emboscada"),
                    ("Habitat", "Hemisfério norte", "Américas, do México à Argentina"),
                    ("Veredito", "Vence em grupo e resistência", "Vence em combate individual"),
                ]),
                "A resposta curta é que a onça-pintada é mais forte no corpo a corpo. O lobo só teria chance real em matilha, e mesmo assim a onça poderia escapar para uma árvore, para a água ou para o território dela. Para quem busca um símbolo de força entre os animais brasileiros, a onça é a escolha mais direta.",
            ]),
            ("Veredito", [
                "A onça-pintada é mais forte que o lobo-cinzento em combate individual. O lobo leva vantagem em cooperação e em resistência de longa distância. Em WolfRealm — A Origem, o lobo não é tratado como o animal mais forte da natureza, mas como o símbolo da percepção; o <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a> está mais perto do faro do que da força bruta.",
                "Leia também <a href=\"./lobo-ou-leao-quem-e-mais-forte.html\">Lobo ou leão</a>, <a href=\"./lobo-ou-lobo-guara-diferenca.html\">Lobo ou lobo-guará: diferença</a> e o artigo <a href=\"./o-lobo-guara-e-o-folclore-brasileiro.html\">O lobo-guará e o folclore brasileiro</a>.",
            ]),
        ],
        [
            ("Onça-pintada come lobo?", "Não há registro de encontro natural frequente: os dois não vivem no mesmo continente. A onça-pintada não é predadora de lobos-cinzentos."),
            ("Qual é o maior felino das Américas?", "A onça-pintada é o maior felino das Américas, com machos podendo passar de 100 kg. O puma é o segundo maior."),
            ("Lobo-guará é mais forte que lobo-cinzento?", "Não. O lobo-guará pesa cerca de 20 a 30 kg e é onívoro; o lobo-cinzento é maior e caça presas grandes em matilha."),
        ],
        ["reino-dos-lobos", "lobo-ou-lobo-guara-diferenca", "lobo-ou-leao-quem-e-mais-forte"],
    ),
    _A(
        "lobo-ou-urso-quem-e-mais-forte",
        "Lobo ou urso: quem é mais forte?",
        "Lobo ou urso: quem é mais forte? Lobo vs urso comparados",
        "Lobo ou urso: quem vence em um confronto? Compare peso, força, comportamento e estratégia do lobo-cinzento e do urso-pardo, com tabela e veredito.",
        ["lobo ou urso", "lobo vs urso", "quem e mais forte lobo ou urso", "urso contra lobo", "urso pardo forca", "lobo contra urso pardo", "urso ou lobo"],
        ("Quem é mais forte: lobo ou urso?", "O urso-pardo vence em um combate individual: um adulto pesa de 150 a 600 kg, contra 30 a 70 kg de um lobo-cinzento. Uma matilha de lobos pode incomodar ou ferir um urso, mas raramente mata um adulto saudável. Os lobos costumam evitar confronto direto com ursos e aproveitar restos de caça."),
        [
            ("Tamanho e poder", [
                "O urso-pardo (Ursus arctos), também chamado de urso-cinzento na América do Norte, é um dos maiores carnívoros terrestres do planeta. Um macho adulto pode pesar de 150 kg a mais de 600 kg, dependendo da subespécie e da alimentação. Ele tem patas enormes, garras longas, pelagem espessa e força para derrubar troncos e escavar o solo em busca de raízes e pequenos animais.",
                "O lobo-cinzento adulto pesa entre 30 e 70 kg. É ágil, resistente e caça em matilha, mas não tem a força física nem a massa de um urso. Em um confronto direto, o urso leva vantagem clara. A única chance do lobo é atuar em grupo, atacar pelas costas e cansar o adversário, mas mesmo isso é arriscado: uma única patada de urso pode matar ou incapacitar um lobo.",
            ]),
            ("Quando os lobos atacam ursos", [
                "Em algumas regiões, como o Parque Nacional de Yellowstone, nos Estados Unidos, pesquisadores observam interações entre lobos e ursos. Os lobos geralmente evitam ursos adultos, mas podem tentar afastar ursos de carcaças ou atacar filhotes em situações raras. Os ursos, por sua vez, roubam carcaças de lobos, comportamento conhecido como cleptoparasitismo.",
                "Esses encontros mostram que a força da matilha não é suficiente para derrotar um urso adulto. Os lobos tendem a recuar quando o urso se aproxima, e os ursos aproveitam para se alimentar. Em um confronto imposto, o urso é o favorito em quase todos os cenários. A cooperação dos lobos serve para caçar presas grandes, não para vencer o predador de topo da floresta.",
            ]),
            ("Estratégia e ambiente", [
                "Os dois animais compartilham partes do hemisfério norte e podem se encontrar em florestas e tundras. O urso é onívoro e passa boa parte do tempo procurando frutos, raízes, insetos e salmões; o lobo é carnívoro e vive atrás de veados, alces e outros herbívoros. A competição entre eles acontece mais por carcaças do que por combate direto.",
                "O ambiente pode ajudar o lobo: em terreno acidentado ou na neve, a agilidade ajuda. Mas o urso também é rápido em uma corrida curta, chegando a cerca de 50 km/h, e tem reservas de gordura que o sustentam no frio. Em um duelo, o lobo pode correr para longe, mas não pode vencer o urso pela força. A fuga é a estratégia mais racional.",
            ]),
            ("Tabela: lobo contra urso-pardo", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Urso-pardo"),
                    ("Peso adulto", "30–70 kg", "150–600 kg"),
                    ("Armas", "Mordida forte, dentes cortantes", "Patas com garras longas, mordida potente"),
                    ("Velocidade", "50–60 km/h e longa resistência", "Até 50 km/h em corrida curta"),
                    ("Caça", "Em matilha", "Solitário; onívoro"),
                    ("Veredito", "Vence em resistência e cooperação", "Vence em força e combate individual"),
                ]),
                "A tabela mostra por que a resposta é clara: o urso é mais forte. O lobo é mais resistente em longas distâncias e mais cooperativo, mas essas qualidades não compensam a diferença de massa em um combate. Em termos de sobrevivência, o lobo é bem-sucedido em seu nicho; em termos de força bruta, o urso é o dono da floresta.",
            ]),
            ("Veredito", [
                "O urso é mais forte que o lobo em um combate individual. A matilha de lobos pode ser perigosa para ursos jovens ou doentes, mas ursos adultos saudáveis são dominantes. O lobo vence em coordenação e em resistência de corrida; o urso vence em força, tamanho e capacidade de defesa.",
                "Leia também <a href=\"./lobo-ou-leao-quem-e-mais-forte.html\">Lobo ou leão</a>, <a href=\"./lobo-ou-onca-pintada-quem-e-mais-forte.html\">Lobo ou onça-pintada</a> e <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a>.",
            ]),
        ],
        [
            ("Urso é mais forte que lobo?", "Sim. O urso-pardo adulto é muito maior e mais forte; em um confronto individual, o urso vence com facilidade."),
            ("Lobos conseguem matar um urso?", "Em situações raras, uma matilha pode atacar filhotes ou ursos debilitados. Um urso adulto saudável raramente é morto por lobos."),
            ("Quem corre mais rápido, lobo ou urso?", "O urso alcança cerca de 50 km/h em corridas curtas; o lobo corre 50–60 km/h e mantém o trote por horas."),
        ],
        ["reino-dos-lobos", "lobo-ou-leao-quem-e-mais-forte", "lobo-ou-onca-pintada-quem-e-mais-forte"],
    ),
    _A(
        "lobo-ou-lobo-guara-diferenca",
        "Lobo ou lobo-guará: qual é a diferença?",
        "Lobo ou lobo-guará: qual é a diferença? Guia completo",
        "Lobo-cinzento e lobo-guará não são a mesma espécie. Entenda o que o lobo-guará é, onde vive, o que come, por que é chamado de lobo e o que o distingue do lobo-cinzento e do lobo-vermelho.",
        ["lobo ou lobo guara", "lobo guara e lobo", "diferenca entre lobo e lobo guara", "lobo guara e um lobo", "lobo guara peso", "lobo guara cerrado", "chrysocyon brachyurus"],
        ("Lobo-guará é um lobo de verdade?", "Não. O lobo-guará (Chrysocyon brachyurus) é um canídeo sul-americano de pernas longas e hábitos onívoros, sem parentesco próximo com o lobo-cinzento (Canis lupus). Ele recebeu o nome popular de “lobo” pelo tamanho e pela aparência, mas é uma espécie própria, típica do Cerrado e do Pantanal."),
        [
            ("Dois animais, dois continentes", [
                "O lobo-cinzento (Canis lupus) vive no hemisfério norte: América do Norte, Europa e Ásia. É um predador social que caça em matilha e se alimenta principalmente de grandes herbívoros, como veados, alces e bisões. O lobo-guará (Chrysocyon brachyurus) vive na América do Sul, sobretudo no Brasil, no Cerrado, no Pantanal e em áreas de campos e matas. É solitário, territorial e tem hábitos diferentes.",
                "O nome popular “lobo-guará” vem da língua tupi-guarani: “guará” é uma referência ao animal, e “lobo” foi acrescentado pela semelhança geral com um lobo de pernas longas. O lobo-guará também é chamado de aguará guazú (“raposa grande”, em guarani) na Argentina e no Paraguai. A confusão é comum: muitas pessoas pensam que o lobo-guará é uma subespécie de lobo, mas não é.",
            ]),
            ("Aparência e alimentação", [
                "O lobo-guará tem pernas muito longas, orelhas grandes, pelo avermelhado e uma crina escura no pescoço. Pesa cerca de 20 a 30 kg e tem altura de até 90 cm na cernelha. O porte esguio ajuda a enxergar por cima do capim alto do Cerrado. Já o lobo-cinzento é mais robusto, com peso de 30 a 70 kg, pelagem densa e focinho largo.",
                "A dieta também difere. O lobo-guará é onívoro: come frutas (especialmente a lobeira, Solanum lycocarpum), pequenos vertebrados, insetos e aves. O lobo-cinzento é carnívoro e depende de carne, caçando em grupo. Por isso, o lobo-guará não é uma ameaça para rebanhos grandes como o lobo-cinzento é em algumas regiões; ele pode atacar galinhas, mas raramente cria problemas para o gado.",
            ]),
            ("O lobo vermelho e outros “lobos”", [
                "Além do lobo-cinzento e do lobo-guará, há o lobo-vermelho (Canis rufus), uma espécie criticamente ameaçada que vive no sudeste dos Estados Unidos. Há também o lobo-etiope (Canis simensis), o lobo-asiático (Canis lupus pallipes) e o lobo-ártico (Canis lupus arctos), entre outros. Todos são canídeos diferentes, e alguns são subespécies do lobo-cinzento.",
                "O lobo-guará, por sua vez, é o maior canídeo da América do Sul e está ameaçado de extinção em várias regiões por causa da perda de habitat, de atropelamentos e da perseguição humana. No folclore brasileiro, o animal aparece em histórias regionais, e o artigo <a href=\"./o-lobo-guara-e-o-folclore-brasileiro.html\">O lobo-guará e o folclore brasileiro</a> explora essas narrativas.",
            ]),
            ("Tabela: lobo-cinzento contra lobo-guará", [
                ("table", [
                    ("Critério", "Lobo-cinzento", "Lobo-guará"),
                    ("Nome científico", "Canis lupus", "Chrysocyon brachyurus"),
                    ("Peso", "30–70 kg", "20–30 kg"),
                    ("Dieta", "Carnívora; caça em matilha", "Onívora; frutas e pequenos animais"),
                    ("Habitat", "Hemisfério norte", "América do Sul, sobretudo Cerrado e Pantanal"),
                    ("Vida social", "Matilha familiar", "Solitário, territorial"),
                ]),
                "A tabela mostra que o lobo-guará é outro animal: menor, onívoro, solitário e sul-americano. Ele não é uma versão brasileira do lobo-cinzento. Chamar os dois de “lobo” é uma conveniência da linguagem popular, não uma classificação científica.",
            ]),
            ("Veredito", [
                "O lobo-cinzento e o lobo-guará são espécies diferentes, com tamanho, dieta, comportamento e habitat distintos. O lobo-guará é um símbolo do Cerrado e um animal ameaçado, que merece proteção. O lobo-cinzento é o lobo clássico das florestas do hemisfério norte e o símbolo que inspirou o universo de <a href=\"./reino-dos-lobos.html\">WolfRealm — A Origem</a>.",
                "Leia também <a href=\"./o-lobo-guara-e-o-folclore-brasileiro.html\">O lobo-guará e o folclore brasileiro</a>, <a href=\"./lobo-ou-cachorro-qual-e-mais-forte.html\">Lobo ou cachorro</a> e <a href=\"./a-etimologia-de-lobo-e-lupus.html\">A etimologia de lobo e lupus</a>.",
            ]),
        ],
        [
            ("Lobo-guará é perigoso para humanos?", "Não. É um animal tímido que evita pessoas. Pode atacar galinheiros, mas não é uma ameaça direta aos humanos."),
            ("Lobo-guará é parente do lobo-cinzento?", "É um canídeo, mas não é parente próximo do lobo-cinzento. Pertence a um gênero próprio, Chrysocyon."),
            ("Onde vive o lobo-guará?", "No Brasil, principalmente no Cerrado, no Pantanal e em áreas de transição; também ocorre na Argentina, no Paraguai, na Bolívia e no Uruguai."),
        ],
        ["reino-dos-lobos", "o-lobo-guara-e-o-folclore-brasileiro", "lobo-ou-cachorro-qual-e-mais-forte"],
    ),
    _A(
        "primeiro-lobo-de-wolfrealm-ou-fenrir-quem-e-mais-forte",
        "Primeiro lobo de WolfRealm ou Fenrir: quem é mais forte?",
        "Primeiro lobo de WolfRealm ou Fenrir: comparação",
        "Primeiro lobo de WolfRealm — A Origem contra Fenrir da mitologia nórdica: quem é mais forte, qual a diferença de papel e o que cada um representa no universo de LUXORION.",
        ["primeiro lobo de wolfrealm", "primeiro lobo ou fenrir", "fenrir ou primeiro lobo", "fenrir vs primeiro lobo", "primeiro lobo wolfrealm", "fenrir mitologia nordica", "reino dos lobos"],
        ("Quem é mais forte: o primeiro lobo de WolfRealm ou Fenrir?", "Em força bruta e escala cósmica, Fenrir vence: ele é o lobo do Ragnarök que devora Odin. O primeiro lobo de WolfRealm — A Origem não é um guerreiro nem um destruidor: é uma figura simbólica, a primeira criatura capaz de perceber a separação. Não há um duelo canônico entre os dois; a comparação é de funções, não de poder."),
        [
            ("Dois lobos, dois papéis", [
                "Fenrir é uma figura da mitologia nórdica: filho de Loki, cresceu sem controle, foi preso por duas correntes que quebrou e só aceitou a terceira, Gleipnir, quando Týr pôs a mão em sua boca. No Ragnarök, devora Odin. Ele é o lobo do fim, da destruição, do caos que engole a ordem. Seu poder é físico e cósmico, e sua função na narrativa é encerrar um ciclo.",
                "O primeiro lobo de WolfRealm — A Origem é uma figura do romance de LUXORION. Ele não destrói o mundo; ele fareja o que foi apagado. É a primeira criatura capaz de sentir a Grande Separação sem aceitá-la, o símbolo da percepção que procura o que falta. O primeiro lobo é chave do Reino dos Lobos porque encarna a pergunta que o livro considera mais importante: o que existe entre a resposta e a pergunta?",
            ]),
            ("Quem ganha em força e poder", [
                "Se a pergunta for “quem ganha em uma luta”, a resposta é Fenrir. Ele é descrito como um lobo que cresce sem parar, quebra correntes mágicas e devora o pai dos deuses. O primeiro lobo de WolfRealm não tem uma descrição de combate: ele é presença, símbolo e enigma. Não há registro de que lute contra alguém, nem de que possua um poder destrutivo comparável.",
                "Em escala mitológica, Fenrir é uma das criaturas mais poderosas da tradição nórdica. Em escala simbólica, o primeiro lobo de WolfRealm é igualmente poderoso, mas em outro sentido: ele é a chave que permite ao leitor entender o universo. Um é o lobo que termina o mundo; o outro é o lobo que faz a pergunta que pode abrir um mundo novo. São forças de natureza diferente.",
            ]),
            ("O que cada um representa", [
                "Fenrir representa o medo dos deuses de perder o controle, a força indomável que não pode ser domesticada e que um dia vai cobrar o preço. Representa também a lealdade de Týr, que aceita perder a mão para manter o pacto. A história de Fenrir é uma história trágica sobre destino e responsabilidade.",
                "O primeiro lobo de WolfRealm representa a consciência que investiga, o faro que encontra rastros onde todos veem vazio e a resistência à comodidade da Era da Resposta. Em 2147, a humanidade acredita ter todas as respostas; o primeiro lobo é o que lembra que ainda há perguntas. Sua força é a força do método e da atenção, não a da destruição.",
            ]),
            ("Tabela: primeiro lobo contra Fenrir", [
                ("table", [
                    ("Critério", "Primeiro lobo (WolfRealm)", "Fenrir (mitologia nórdica)"),
                    ("Origem", "WolfRealm — A Origem, de LUXORION", "Mitologia nórdica, filho de Loki"),
                    ("Função", "Símbolo e chave do Reino dos Lobos", "Lobo do Ragnarök que devora Odin"),
                    ("Força física", "Não descrita como guerreiro", "Cósmica; quebra correntes mágicas"),
                    ("Prisão", "Não se aplica", "Gleipnir, a fita dos anões"),
                    ("Sentido", "Percepção, memória e pergunta", "Fim dos tempos e destino"),
                ]),
                "A tabela mostra que os dois não competem no mesmo terreno. O primeiro lobo é uma chave interpretativa; Fenrir é uma força escatológica. Colocá-los frente a frente é um exercício de imaginação, não uma comparação canônica. Em uma história que juntasse os dois cosmos, Fenrir venceria pela força bruta; o primeiro lobo venceria pela capacidade de fazer a pergunta certa.",
            ]),
            ("Veredito", [
                "Fenrir é mais forte no sentido físico e cósmico. O primeiro lobo de WolfRealm é mais importante no sentido simbólico e narrativo, porque é a chave do Reino dos Lobos. Para conhecer o primeiro lobo, leia <a href=\"./o-primeiro-lobo.html\">O primeiro lobo</a> e <a href=\"./reino-dos-lobos.html\">Reino dos Lobos</a>. Para conhecer Fenrir, leia <a href=\"./fenrir-o-lobo-que-quebra-correntes.html\">Fenrir: o lobo que quebra correntes</a>.",
                "Se quiser comparar os dois universos em outros pontos, veja <a href=\"./os-doze-reinos.html\">Os Doze Reinos</a>, <a href=\"./lobos-mitologia-nordica-gleipnir-garmr-managarmr.html\">Os lobos da mitologia nórdica</a> e <a href=\"./o-que-e-wolfrealm.html\">O que é WolfRealm</a>.",
            ]),
        ],
        [
            ("O primeiro lobo de WolfRealm é Fenrir?", "Não. São figuras de origens diferentes: o primeiro lobo pertence ao romance de LUXORION; Fenrir pertence à mitologia nórdica. Eles dialogam pelo simbolismo do lobo, mas não são o mesmo personagem."),
            ("O primeiro lobo é o lobo mais forte de WolfRealm?", "O livro não o descreve como lutador nem como o mais forte em combate. Ele é o símbolo e a chave do Reino dos Lobos, a primeira criatura capaz de perceber a separação."),
            ("Fenrir aparece em WolfRealm?", "WolfRealm usa imagens de lobos da mitologia, mas mantém seu próprio panteão e sua própria história. A obra não é uma adaptação direta da mitologia nórdica."),
        ],
        ["reino-dos-lobos", "o-primeiro-lobo", "fenrir-o-lobo-que-quebra-correntes"],
    ),
]
