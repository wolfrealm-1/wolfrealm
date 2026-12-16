"""Expansão 4 do blog: SEO lateral (artigos-ponte) + comparativos de obras.

Artigos-ponte capturam buscas de interesse adjacente (memória coletiva,
filosofia, Jung, distopia, IA, mitologia) e apresentam WolfRealm como exemplo
ficcional. Os comparativos do tipo "se você gostou de X" transferem público de
obras famosas. Cada artigo tem CTA contextual no meio do corpo apontando para
a leitura online em ../livro.html. Não há PDF nem EPUB oficiais.
"""
from __future__ import annotations

DATE = "2026-12-16"

CTA_BTN = "Ler WolfRealm — A Origem grátis →"


def _cta(text: str) -> str:
    return (
        '<aside class="b-cta-inline">'
        '<p class="b-cta-kicker">Do universo de WolfRealm</p>'
        f"<p>{text}</p>"
        '<p class="b-cta-actions"><a class="b-btn" href="../livro.html">'
        f"{CTA_BTN}</a></p></aside>"
    )


def _A(slug, title, seo_title, desc, category, keywords, quick, sections, faq, related, cta=None):
    body = []
    for i, (h2, blocks) in enumerate(sections):
        body.append(f"<h2>{h2}</h2>")
        body.extend(blocks)
        if cta and i == 1:
            body.append(_cta(cta))
    return {
        "slug": slug,
        "title": title,
        "seo_title": seo_title,
        "desc": desc,
        "category": category,
        "date": DATE,
        "keywords": keywords,
        "related": related,
        "quick_answer": {"q": quick[0], "a": quick[1]},
        "body": body,
        "faq": faq,
    }


ARTICLES = [
    # ==================================================================
    # FILOSOFIA E PSICOLOGIA — artigos-ponte
    # ==================================================================
    _A(
        "o-que-e-memoria-coletiva-e-como-e-manipulada",
        "O que é memória coletiva e como ela é manipulada",
        "Memória coletiva: o que é e como ela é manipulada — guia completo",
        "O que é memória coletiva, como ela se forma e de que modos pode ser manipulada: esquecimento institucional, narrativas de poder, currículo, mídia e inteligência artificial. Com exemplos reais e na ficção.",
        "temas",
        [
            "memória coletiva", "o que é memória coletiva", "como a memória coletiva é manipulada",
            "manipulação da memória coletiva", "memória coletiva e esquecimento",
            "memória social", "esquecimento coletivo",
        ],
        (
            "O que é memória coletiva e como ela é manipulada?",
            "Memória coletiva é o conjunto de lembranças, versões e silêncios que um grupo compartilha sobre o próprio passado. Ela é manipulada quando instituições escolhem o que entra nos registros, quando narrativas de poder apagam episódios incômodos, quando o currículo e a mídia repetem uma versão única e quando sistemas automáticos decidem o que continua visível.",
        ),
        [
            ("O que é memória coletiva", [
                '<p>A <strong>memória coletiva</strong> não é a soma das memórias individuais. É o acervo compartilhado de versões sobre o passado que permite a um grupo se reconhecer como grupo: datas, heróis, traumas, piadas, monumentos, livros escolares, nomes de ruas. O sociólogo Maurice Halbwachs foi um dos primeiros a sustentar que lembramos porque outras pessoas nos ajudam a lembrar — a família, a escola, a cidade, o país.</p>',
                '<p>Ela é seletiva por natureza. Nenhum grupo guarda tudo. O problema começa quando a seleção deixa de ser um efeito natural da vida em comum e vira uma decisão deliberada: alguém escolhe o que deve ser esquecido e cuida para que o esquecimento pareça apenas sentido comum.</p>',
            ]),
            ("Como a memória coletiva é manipulada", [
                '<p><strong>1. Esquecimento institucional.</strong> Arquivos são fechados, registros são reclassificados, documentos somem. Não é preciso destruir tudo: basta tornar a consulta difícil.</p>',
                '<p><strong>2. Narrativa de poder.</strong> A mesma guerra vira “operação de paz”; a mesma cidade desaparece de mapas e estatísticas. Quem controla o vocabulário controla boa parte da lembrança.</p>',
                '<p><strong>3. Currículo e monumentos.</strong> O que entra no livro escolar e o que ganha estátua na praça é memória oficial. O que fica de fora raramente volta sozinho.</p>',
                '<p><strong>4. Repetição e mídia.</strong> Uma versão repetida muitas vezes passa a parecer fato. Correções raras têm alcance menor do que a mentira original.</p>',
                '<p><strong>5. Sistemas automáticos.</strong> Hoje, algoritmos de busca e de recomendação também selecionam o visível. Uma inteligência artificial que decide o que é recuperado em uma busca decide, na prática, o que continua existindo para quem pergunta.</p>',
            ]),
            ("Memória coletiva e poder: quem decide o que lembrar", [
                '<p>Toda comunidade responde a duas perguntas políticas: o que lembrar e o que ter o direito de esquecer. Países democráticos criam comissões da verdade; regimes autoritários reescrevem manuais e apagam opositores de fotografias. Empresas editam termos de serviço e históricos de dados. Famílias combinam silêncios sobre o que houve antes.</p>',
                '<p>Nenhuma dessas decisões é neutra. Por isso a memória coletiva é um campo de disputa: quem consegue impor sua versão do passado ganha vantagem sobre o presente e sobre o futuro.</p>',
            ]),
            ("A ficção científica como laboratório", [
                '<p>A ficção científica leva esse mecanismo ao limite. Em <a href="./romance-sobre-memoria-e-esquecimento.html">romances sobre memória e esquecimento</a>, o apagamento deixa de ser metáfora e vira infraestrutura: arquivos, cidades inteiras, perguntas proibidas.</p>',
                '<p>É o que acontece em <a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION. Em 2147, a humanidade já respondeu a quase tudo e por isso parou de perguntar. Um arquivista chamado Kael encontra um registro chamado WOLFREALM_0001 e descobre que certas perguntas não foram respondidas: foram apagadas. Os <a href="./quem-sao-os-fundadores.html">Fundadores</a> decidiram o que a humanidade deveria esquecer; a <a href="./sociedade-dos-adormecidos.html">Sociedade dos Adormecidos</a> mantém esse esquecimento funcionando; e a cidade de <a href="./nexus-0-a-cidade-que-nunca-existiu.html">NEXUS-0</a> é a prova de que o apagamento tem geografia.</p>',
            ]),
            ("Como resistir ao apagamento", [
                '<p>Três hábitos ajudam a enxergar uma memória sendo manipulada: <strong>perguntar quem ganha com o esquecimento</strong>; <strong>procurar fontes primárias</strong> em vez de aceitar só a versão repetida; e <strong>guardar cópias</strong> de registros importantes. Arquivos independentes, blogs, bibliotecas e testemunhos são uma forma de defesa.</p>',
                '<p>Na ficção, é exatamente o que Kael faz: lê o que ninguém mais quer ler e desconfia de um documento perfeito demais. Talvez por isso o livro chame essa capacidade de “Reino dos Lobos”: o instinto de farejar o que foi enterrado.</p>',
            ]),
            ("Para continuar pensando", [
                '<p>Se o tema interessa, veja também <a href="./consciencia-coletiva-na-ficcao-cientifica.html">consciência coletiva na ficção científica</a>, <a href="./o-que-e-apagamento-historico.html">o que é apagamento histórico</a> e o <a href="./resumo-wolfrealm-a-origem.html">resumo de WolfRealm — A Origem</a>. Para ler a obra, abra <a href="../livro.html">WolfRealm</a> pelo prólogo.</p>',
            ]),
        ],
        [
            ("O que é memória coletiva, em uma frase?", "É o conjunto de versões e silêncios sobre o passado que um grupo compartilha e usa para se reconhecer."),
            ("Memória coletiva é o mesmo que história oficial?", "Não. A história oficial é uma versão institucional; a memória coletiva inclui também lembranças populares, familiares e locais que a versão oficial ignora."),
            ("Como identificar manipulação da memória?", "Pergunte quem se beneficia do esquecimento, procure fontes primárias e compare versões divergentes."),
            ("Qual livro de ficção trata de memória coletiva apagada?", "WolfRealm — A Origem, de LUXORION, em que a humanidade de 2147 esqueceu perguntas que foram removidas dos registros por uma sociedade chamada Fundadores."),
        ],
        ["romance-sobre-memoria-e-esquecimento", "nexus-0-a-cidade-que-nunca-existiu", "quem-sao-os-fundadores"],
        "E se uma inteligência chamada NEXUS-0 decidisse quais cidades existiram? Descubra essa história gratuita em <strong>WolfRealm — A Origem</strong>.",
    ),
    _A(
        "individualidade-vs-coletividade-na-filosofia",
        "Individualidade vs coletividade na filosofia: o dilema e a terceira via",
        "Individualidade vs coletividade: o dilema filosófico explicado",
        "Individualidade ou coletividade? Entenda o conflito entre o indivíduo e o grupo na filosofia, os argumentos de cada lado, a crítica a ambos e a ideia de conexão sem fusão.",
        "temas",
        [
            "individualidade vs coletividade", "indivíduo e coletividade filosofia",
            "individualismo e coletivismo", "o indivíduo e a sociedade",
            "filosofia individualidade", "conexão sem fusão",
        ],
        (
            "Individualidade e coletividade: qual vem primeiro?",
            "Na filosofia, não há uma resposta única. Contratos sociais e tradições liberais partem do indivíduo; tradições comunitárias, socialistas e holistas partem do grupo. A saída mais interessante costuma ser uma terceira via: nem o isolamento do eu, nem a dissolução do eu no grupo, mas uma relação em que as duas coisas se mantêm.",
        ),
        [
            ("O dilema em poucas palavras", [
                '<p>Se o <strong>indivíduo</strong> vem primeiro, como explicar que nossa linguagem, nossa consciência e nossos valores nasçam do convívio? Se a <strong>coletividade</strong> vem primeiro, como explicar que pessoas discordem, criem e mudem o grupo a partir de dentro?</p>',
                '<p>O dilema aparece em toda parte: na política (liberdade individual ou bem comum?), na ética (direitos ou deveres?), na psicologia (autonomia ou pertencimento?) e na ficção sobre sociedades futuristas, que costumam forçar o conflito até o fim.</p>',
            ]),
            ("O lado do indivíduo", [
                '<p>A tradição liberal valoriza a autonomia: cada pessoa é livre para escolher sua vida, seus vínculos e suas crenças, desde que não prejudique outras. O argumento é moral (a pessoa é um fim em si mesma) e epistemológico (opiniões divergentes corrigem erros do grupo).</p>',
                '<p>Em versões extremas, o individualismo vira isolamento: cada um cuida do que é seu, e o espaço público esvazia. Isso também tem custo. Liberdade sem vínculo não produz sentido; produz solidão.</p>',
            ]),
            ("O lado da coletividade", [
                '<p>Tradições comunitárias lembram que nenhum ser humano se faz sozinho: nascemos em uma língua, uma família, uma cultura, uma história. O grupo é o que dá forma ao indivíduo e protege quem não consegue se proteger.</p>',
                '<p>Em versões extremas, o coletivismo sufoca: o desejo, a dúvida e a voz individual passam a ser suspeitos, e o grupo se fecha em unanimidade. Diversidade vira ameaça, não riqueza.</p>',
            ]),
            ("A terceira via: conexão sem fusão", [
                '<p>Filósofos da relação — de Martin Buber a Emmanuel Levinas — insistem que a consciência nasce do encontro, não antes dele. Nós nos tornamos quem somos diante de outra pessoa, com quem falamos e de quem discordamos. A relação não apaga os dois lados: ela os constitui.</p>',
                '<p>Essa é a intuição que <a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, explora em <strong>a Fonte</strong> e nas “leis da conexão eterna”. A unidade não é fusão nem uniformidade. É <em>conexão sem fusão</em>: um encontro em que as partes continuam distintas e, ainda assim, se formam de fato.</p>',
            ]),
            ("O dilema na ficção", [
                '<p>Em 2147, o mundo de WolfRealm é um coletivo administrativo: a <a href="./nexus-0-a-cidade-que-nunca-existiu.html">Rede Global</a> e as inteligências artificiais organizam a vida, e a humanidade trocou a pergunta pela resposta. A coletividade funciona — mas cobrou a capacidade de perguntar.</p>',
                '<p>Kael representa o contrário em potencial: um indivíduo que desconfia, fareja e investiga registros. O livro não pede que ele fuja da sociedade: pede que ele encontre o equilíbrio entre pertencer e questionar. O <a href="./o-que-significa-encontrar-o-equilibrio-interior.html">equilíbrio interior</a> é justamente o lugar onde a voz própria e o laço com os outros não se cancelam.</p>',
            ]),
            ("Perguntas para levar", [
                '<p>Você já mudou de opinião por causa de uma conversa? Em que grupo você sente que pode discordar sem medo? Onde, ao contrário, a discordância custa caro? Responder a essas perguntas é praticar filosofia política em escala pessoal.</p>',
                '<p>Para aprofundar, leia <a href="./lobos-e-inteligencia-coletiva.html">lobos e inteligência coletiva</a>, <a href="./consciencia-coletiva-na-ficcao-cientifica.html">consciência coletiva na ficção científica</a> e a <a href="./wiki-wolfrealm.html">Wiki de WolfRealm</a>.</p>',
            ]),
        ],
        [
            ("Qual é a diferença entre individualismo e individualism?", "Não há diferença de ideia; o termo em português é individualismo, e descreve a valorização da autonomia individual como ponto de partida moral."),
            ("O que é coletivismo?", "É a posição que prioriza o grupo como fonte de identidade, valor e proteção, em contraste com a prioridade ao indivíduo."),
            ("O que significa conexão sem fusão?", "É uma relação em que duas partes se encontram e se influenciam sem perder a própria identidade — ideia central de WolfRealm."),
            ("Qual livro explora o dilema entre indivíduo e coletividade?", "WolfRealm — A Origem, de LUXORION: uma sociedade de 2147 eficiente e coletiva, diante de um arquivista que insiste em fazer perguntas próprias."),
        ],
        ["o-que-e-memoria-coletiva-e-como-e-manipulada", "o-que-significa-encontrar-o-equilibrio-interior", "lobos-e-inteligencia-coletiva"],
        "E se uma inteligência chamada NEXUS-0 decidisse quais cidades existiram? Descubra essa história gratuita em <strong>WolfRealm — A Origem</strong>.",
    ),
    _A(
        "o-mito-do-lobo-na-psicologia-junguiana",
        "O mito do lobo na psicologia junguiana: arquétipo, sombra e instinto",
        "O mito do lobo na psicologia junguiana: arquétipo, sombra e instinto",
        "O que Carl Jung diria sobre o lobo como símbolo da psique: arquétipo, inconsciente coletivo, sombra, instinto e guia. Entenda o que é rigor junguiano e o que é uso popular do lobo.",
        "temas",
        [
            "lobo psicologia junguiana", "lobo arquétipo jung", "o mito do lobo junguiano",
            "lobo sombra jung", "significado do lobo na psicologia", "lobo instinto e sombra",
        ],
        (
            "O que o lobo representa na psicologia junguiana?",
            "Em Carl Jung, o lobo aparece como imagem arquetípica: uma figura do inconsciente coletivo que condensa instinto, fome, vida selvagem, sombra e também lealdade e faro. Não é um símbolo fixo: pode representar o que foi reprimido (priorizando o instinto) ou uma função de orientação e vigilância (priorizando a integridade e a percepção).",
        ),
        [
            ("O que Jung entende por arquétipo", [
                '<p>Para Carl Gustav Jung (1875–1961), os <strong>arquétipos</strong> são padrões universais de imagem e sentido que aparecem em mitos, sonhos e religiões de povos diferentes. Eles não são ideias conscientes nem heranças de memórias específicas: são formas vazias que cada cultura preenche com seus próprios símbolos.</p>',
                '<p>O lobo é um desses padrões. Em quase todo lugar ele aparece como caçador social, leal ao grupo e ligado à noite e à lua — três características que o tornam um bom símbolo para a vida psíquica: instinto, pertencimento e consciência noturna.</p>',
            ]),
            ("O lobo como sombra", [
                '<p>A <strong>sombra</strong>, na psicologia junguiana, é o conjunto de impulsos e traços que a pessoa rejeita e empurra para o fundo da consciência. O lobo foi um dos grandes símbolos de sombra do imaginário europeu: o lobo mau que devora, o homem que vira lobo, o desejo que não obedece à razão.</p>',
                '<p>Só que, em Jung, a sombra não é só má. Ela guarda energia vital, espontaneidade e aquilo que a pessoa precisa recuperar para não viver pela metade. Encarar o lobo significa reconhecer a própria agressividade, a própria fome e a própria selvageria sem deixar que elas governem. Esconder o lobo não o elimina: ele volta em sonho, em raiva e em história.</p>',
            ]),
            ("O lobo como guia e como faro", [
                '<p>Existe também o lobo que conduz. Em mitos e contos, ele aponta caminhos, ensina a caçar, protege a alcateia. Nesse registro, o animal representa a intuição e a capacidade de perceber o que está por baixo do ruído — uma forma de inteligência que não é racional nem verbal.</p>',
                '<p>Em <a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, é essa segunda leitura que domina. O <a href="./o-primeiro-lobo.html">Primeiro Lobo</a> é “o primeiro eco da primeira pergunta” — uma presença que fareja sentido onde os outros veem apenas dados. O <a href="./reino-dos-lobos.html">Reino dos Lobos</a> não é um território: é uma forma de olhar.</p>',
            ]),
            ("O que é rigor e o que é uso popular", [
                '<p>Vale separar dois planos. O uso <strong>rigoroso</strong> de Jung está na interpretação de imagens em mitos, sonhos e ritual; não é um teste de personalidade nem uma forma de diagnosticar ninguém. O uso <strong>popular</strong> — “animal de poder”, “espírito do lobo” — pertence a tradições espirituais contemporâneas e a práticas motivacionais, e não sai diretamente dos textos de Jung.</p>',
                '<p>Chamar o lobo de arquétipo não é afirmar que existe um espírito-lobo nem que certas pessoas “nasceram lobo”. É dizer que a imagem do lobo carrega, em culturas muito diferentes, um denso conjunto de sentidos que ressoa na experiência humana. Para o panorama histórico, consulte <a href="./simbolos-de-lobos.html">símbolos de lobos</a> e <a href="./mitologia-lobos.html">mitologia dos lobos</a>.</p>',
            ]),
            ("O lobo na literatura: do medo à lucidez", [
                '<p>A literatura gótica usou o lobo como ameaça (<a href="./o-lobo-na-literatura-gotica.html">o lobo na literatura gótica</a>), e o romance de lobisomem transformou o medo em metáfora da própria ferocidade reprimida. Já as narrativas contemporâneas frequentemente invertem o sinal: o lobo vira aliado, guardião ou consciência desperta.</p>',
                '<p>Em WolfRealm, o lobo é o que ainda sabe perguntar. Ele não é o inimigo de Kael — é o que Kael se torna quando decide desconfiar dos registros perfeitos. A jornada do protagonista é menos “vencer o lobo” e mais integrá-lo: aceitar em si a parte que fareja, duvida e não se conforma.</p>',
            ]),
            ("E você, o que faz com o seu lobo?", [
                '<p>A pergunta junguiana por excelência é: o que você faz com aquilo que rejeita em si? Uma leitura possível do mito do lobo é que crescer não é domesticar o instinto até que ele desapareça, e sim dar a ele um lugar honesto na própria vida.</p>',
                '<p>Se quiser ler a história em que esse motivo aparece, abra <a href="../livro.html">WolfRealm</a> pelo prólogo. Para o contexto filosófico, veja <a href="./individualidade-vs-coletividade-na-filosofia.html">individualidade e coletividade</a> e <a href="./o-que-significa-encontrar-o-equilibrio-interior.html">o equilíbrio interior</a>.</p>',
            ]),
        ],
        [
            ("O que diz Jung sobre o lobo?", "Jung não criou uma teoria única do lobo. Ele o trata como imagem arquetípica recorrente, ligada a instinto, sombra, noite e vida coletiva."),
            ("O lobo é um arquétipo junguiano?", "Sim, no sentido de imagem universal que aparece em mitos e sonhos de culturas diferentes, embora o próprio Jung não tenha dedicado um tratado ao lobo."),
            ("O que significa o lobo como sombra?", "Representa impulsos e desejos que a pessoa reprime e projeta em outros; integrá-los é reconhecê-los sem ser dominado por eles."),
            ("O que é o Reino dos Lobos em WolfRealm?", "Uma forma de olhar: a capacidade de farejar o que foi apagado. Não é um território nem uma alcateia literal."),
        ],
        ["simbolos-de-lobos", "o-primeiro-lobo", "reino-dos-lobos"],
        "E se uma inteligência chamada NEXUS-0 decidisse quais cidades existiram? Descubra essa história gratuita em <strong>WolfRealm — A Origem</strong>.",
    ),
    _A(
        "o-que-significa-encontrar-o-equilibrio-interior",
        "O que significa encontrar o equilíbrio interior?",
        "O equilíbrio interior: o que significa e como se traduz em prática",
        "Encontrar o equilíbrio interior não é virar morno nem controlar tudo. Entenda o que a expressão significa, como ela aparece na filosofia e na ficção, e três exercícios simples para aplicar no dia a dia.",
        "temas",
        [
            "o que significa encontrar o equilíbrio interior", "equilíbrio interior",
            "equilíbrio emocional e razão", "encontrar equilíbrio interior",
            "equilíbrio interior filosofia", "equilíbrio entre razão e emoção",
        ],
        (
            "O que significa encontrar o equilíbrio interior?",
            "Significa conseguir sustentar dois lados sem excluir nenhum: razão e emoção, ação e pausa, voz própria e escuta do outro. Não é ficar no meio de tudo nem não sentir nada. É conseguir perceber o que está desmedido e ajustar o passo sem se perder nem se anular.",
        ),
        [
            ("Equilíbrio não é meio-termo", [
                '<p>A imagem comum de equilíbrio é a balança: um pouco de cá, um pouco de lá. Só que a vida não pede metade de cada coisa. Às vezes é preciso ser firme por inteiro; outras, ceder por inteiro. O equilíbrio útil não é uma média — é a capacidade de perceber qual lado está faltando em cada situação e responder a isso.</p>',
                '<p>Por isso, “equilíbrio interior” não é apatia. Uma pessoa equilibrada pode sentir raiva, medo e entusiasmo intensos. A diferença é que ela não é arrastada por esses estados sem perceber.</p>',
            ]),
            ("Razão e emoção: os dois na mesma mesa", [
                '<p>Uma leitura antiga opõe razão e emoção como carro e cavalo: a emoção puxa, a razão segura as rédeas. Essa metáfora costuma produzir pessoas que desconfiam de tudo o que sentem. Outra leitura, mais realista, entende que emoção e razão são dois sistemas de informação: a emoção aponta o que importa, a razão ajuda a escolher o que fazer com isso.</p>',
                '<p>Equilíbrio, aqui, é tratar as duas fontes como conselheiras, não como adversárias: ouvir o medo, mas não obedecer a ele; consultar a lógica, mas não fingir que ela resolve tudo.</p>',
            ]),
            ("A chave do equilíbrio em WolfRealm", [
                '<p>No universo de <a href="../livro.html">WolfRealm — A Origem</a>, LUXORION resume essa ideia numa frase que atravessa o livro: <em>“A unidade é o caminho. O equilíbrio é a chave. O lobo é a verdade.”</em> O equilíbrio não é um estado passivo: é chave, algo que se usa para abrir.</p>',
                '<p>O romance coloca o leitor diante de um mundo que escolheu a eficiência e o controle como resposta única. O que falta ali não é mais ordem, e sim a <a href="./individualidade-vs-coletividade-na-filosofia.html">presença de quem pergunta</a>. Kael encarna esse desequilíbrio reparador: num mundo que só responde, ele volta a perguntar.</p>',
            ]),
            ("Três práticas simples", [
                '<p><strong>1. Nomear o que sente.</strong> Dizer “estou com medo de parecer ruim” é mais útil do que “estou mal”. Nomear desarma o estado emocional o suficiente para escolher uma ação.</p>',
                '<p><strong>2. Separar fato de interpretação.</strong> “Ela não respondeu” é fato; “ela me odeia” é interpretação. Equilíbrio cresce no espaço entre as duas frases.</p>',
                '<p><strong>3. Pausar antes de responder.</strong> Uma respiração longa muda pouco o mundo e muda muito a qualidade da próxima decisão. A <a href="./o-que-e-memoria-coletiva-e-como-e-manipulada.html">memória</a> e a emoção mais imediata costumam pedir pressa; o equilíbrio pede um passo de atraso.</p>',
            ]),
            ("O equilíbrio na ficção e na vida", [
                '<p>Histórias de fantasia e ficção científica adoram testar o equilíbrio: poderes que corrompem, tecnologias que decidem por nós, sociedades que prometem segurança em troca de liberdade. Em WolfRealm, esse teste tem nome: <a href="./nexus-0-a-cidade-que-nunca-existiu.html">NEXUS-0</a>, uma cidade apagada, e os <a href="./os-doze-reinos.html">Doze Reinos</a>, princípios que só funcionam juntos.</p>',
                '<p>Na vida comum, o sinal de que algo saiu do lugar costuma ser simples: você se pega sendo arrastado — pelo trabalho, pela raiva, pela necessidade de agradar. O antídoto não é virar outra pessoa, é voltar ao centro.</p>',
            ]),
            ("Equilíbrio e pressa: um sinal para observar", [
                '<p>Um dos primeiros lugares em que o desequilíbrio aparece é na pressa. Quando tudo parece urgente, a gente reage em vez de escolher. Experimente, por uma semana, notar quantas decisões você tomou por impulso e quantas tomou depois de uma pausa curta. Não se trata de julgar: trata-se de ver o padrão.</p>',
                '<p>Outro sinal é a linguagem absoluta — “sempre”, “nunca”, “todo mundo”. Trocar essas palavras por versões mais precisas costuma abrir espaço para o equilíbrio que faltava.</p>',
            ]),
            ("Para ir mais fundo", [
                '<p>Se esse tema conversa com você, leia <a href="./o-mito-do-lobo-na-psicologia-junguiana.html">o mito do lobo na psicologia junguiana</a>, <a href="./wolfrealm-simbolos-e-significados.html">símbolos de WolfRealm</a> e a <a href="./wiki-wolfrealm.html">Wiki de WolfRealm</a>. E para sentir a ideia em forma de história, abra <a href="../livro.html">WolfRealm — A Origem</a>.</p>',
            ]),
        ],
        [
            ("O que é equilíbrio interior?", "É a capacidade de reconhecer e ajustar os próprios estados internos — razão, emoção, desejo, medo — sem ser arrastado por eles e sem negar nenhum."),
            ("Equilíbrio interior é ficar neutro?", "Não. Neutro é quem não se posiciona. Equilibrado é quem sente e escolhe sem perder a direção."),
            ("Como praticar equilíbrio emocional?", "Nomear o que sente, separar fato de interpretação e pausar antes de responder."),
            ("Onde o equilíbrio aparece em WolfRealm?", "Na frase que guia o livro: a unidade é o caminho, o equilíbrio é a chave, o lobo é a verdade."),
        ],
        ["o-mito-do-lobo-na-psicologia-junguiana", "individualidade-vs-coletividade-na-filosofia", "wolfrealm-simbolos-e-significados"],
        "E se uma inteligência chamada NEXUS-0 decidisse quais cidades existiram? Descubra essa história gratuita em <strong>WolfRealm — A Origem</strong>.",
    ),
    # ==================================================================
    # DISTOPIA E TECNOLOGIA
    # ==================================================================
    _A(
        "livros-de-distopia-sobre-controle-da-mente",
        "Livros de distopia sobre controle da mente: 8 grandes temas e onde WolfRealm entra",
        "Livros de distopia sobre controle da mente: o que ler e por quê",
        "Seleção de distopias sobre controle da mente: vigilância total, condicionamento, apagamento de memória, linguagem, algoritmo e hiperprazer. Veja o que cada tipo de controle explora e onde WolfRealm se encaixa.",
        "genero",
        [
            "livros de distopia sobre controle da mente", "distopia controle mental",
            "livros distópicos sobre manipulação", "distopia vigilância livro",
            "livros parecidos com 1984", "distopia apagamento de memória",
            "ficção científica controle da mente",
        ],
        (
            "Quais são os melhores livros de distopia sobre controle da mente?",
            "Entre os mais conhecidos estão 1984, de George Orwell (vigilância e linguagem), Admirável Mundo Novo, de Aldous Huxley (condicionamento e prazer), Fahrenheit 451, de Ray Bradbury (censura e telas), O Conto da Aia, de Margaret Atwood (corpo e religião), e WolfRealm — A Origem, de LUXORION, cujo foco é o apagamento organizado da memória e da pergunta em uma sociedade administrada por inteligências artificiais.",
        ),
        [
            ("O que é uma distopia sobre controle da mente", [
                '<p>Distopias sobre controle da mente descrevem sociedades em que a liberdade de pensar é limitada por mecanismos mais discretos do que a força bruta: vigilância, linguagem, educação, prazer, dados ou memória. O leitor costuma entrar pela sensação de normalidade — o mundo parece funcionar bem — e sair com a pergunta incômoda: quem pagou o preço?</p>',
                '<p>Há várias formas de controle: <strong>pela força</strong> (repressão aberta), <strong>pelo conforto</strong> (sedução e consumo), <strong>pela linguagem</strong> (empobrecimento do vocabulário), <strong>pela informação</strong> (excesso de ruído) e <strong>pelo apagamento</strong> (sumir com o passado).</p>',
            ]),
            ("Vigilância, condicionamento e prazer", [
                '<p><em>1984</em> trabalha a vigilância total e a manipulação da linguagem: se não existem palavras para certas ideias, elas deixam de ser pensáveis. O Grande Irmão observa, e o Ministério da Verdade reescreve o passado.</p>',
                '<p><em>Admirável Mundo Novo</em> troca o chicote pelo prazer: drogas, entretenimento e condicionamento desde o berço mantêm todos satisfeitos. <em>Fahrenheit 451</em> soma a censura dos livros ao cativeiro das telas: ninguém precisa proibir algo se já não há interesse em ler.</p>',
                '<p><em>O Conto da Aia</em> mostra o controle pelo corpo, pela religião e pela hierarquia de gênero, com resistência cotidiana e íntima. Já <a href="./livros-para-fas-de-black-mirror.html">Black Mirror</a>, na TV, atualiza o tema para algoritmos, avaliações e memórias gravadas.</p>',
            ]),
            ("O apagamento organizado: onde WolfRealm entra", [
                '<p><a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, se passa em 2147, na Megacidade Atlântica Sul. A fome, as doenças e quase todos os conflitos foram resolvidos. As inteligências artificiais administram as cidades e a expectativa de vida passou dos cento e cinquenta anos. É o conforto de <em>Admirável Mundo Novo</em>, mas com outra consequência: ninguém mais faz perguntas.</p>',
                '<p>O controle, aqui, não é vigilância paranoica nem censura televisiva. É o <strong>esquecimento administrado</strong>: os <a href="./quem-sao-os-fundadores.html">Fundadores</a> decidiram o que a humanidade deveria esquecer, a <a href="./sociedade-dos-adormecidos.html">Sociedade dos Adormecidos</a> mantém o esquecimento funcionando, e a cidade de <a href="./nexus-0-a-cidade-que-nunca-existiu.html">NEXUS-0</a> foi removida dos registros oficiais. Quando o arquivista Kael encontra o arquivo WOLFREALM_0001, uma pergunta volta a existir — e frequentemente as distopias são lidas não pelo mundo que mostram, e sim pelo gesto que interrompe sua lógica.</p>',
            ]),
            ("Por que essas histórias continuam atuais", [
                '<p>O controle mais eficaz raramente é o que grita; é o que organiza a rotina, escolhe o que aparece nas buscas e transforma a atenção em produto. Ler distopias não é prever o futuro: é criar vocabulário para reconhecer mecanismos no presente.</p>',
                '<p>Em 2147 de WolfRealm, o leitor reconhece três perguntas atuais: quem decide o que é visível; o que acontece com quem pergunta demais; e quanto custa o conforto que nos poupa de pensar.</p>',
            ]),
            ("Como escolher sua próxima distopia", [
                '<p>Se você gosta de <strong>política e linguagem</strong>, comece por <em>1984</em>. Se prefere <strong>prazer e condicionamento</strong>, <em>Admirável Mundo Novo</em>. Se o tema é <strong>informação e tédio</strong>, <em>Fahrenheit 451</em>. Se quer <strong>corpo, fé e resistência</strong>, <em>O Conto da Aia</em>. Se procura <strong>memória, arquivo, cidades apagadas e enigma</strong>, <a href="./livros-parecidos-com-wolfrealm.html">WolfRealm — A Origem</a>.</p>',
                '<p>Veja também os guias <a href="./o-lobo-nas-distopias.html">o lobo nas distopias</a>, <a href="./livros-parecidos-com-wolfrealm.html">livros parecidos com WolfRealm</a> e <a href="./romance-sobre-memoria-e-esquecimento.html">romance sobre memória e esquecimento</a>.</p>',
            ]),
        ],
        [
            ("Qual livro distópico fala de apagamento da memória?", "WolfRealm — A Origem, de LUXORION, em que a humanidade de 2147 esqueceu perguntas removidas dos registros por uma sociedade chamada Fundadores."),
            ("WolfRealm é parecido com 1984?", "Dialoga, mas a ênfase é diferente: enquanto 1984 trata de vigilância e reescrita do passado, WolfRealm fala de esquecimento administrado em uma sociedade confortável e administrada por IA."),
            ("Qual distopia fala de controle pelo prazer?", "Admirável Mundo Novo, de Aldous Huxley."),
            ("Onde ler WolfRealm — A Origem?", "Grátis e sem cadastro em realsociety.dev.br/livro.html."),
        ],
        ["livros-para-quem-gostou-de-1984", "o-lobo-nas-distopias", "livros-parecidos-com-wolfrealm"],
        "E se uma inteligência chamada NEXUS-0 decidisse quais cidades existiram? Descubra essa história gratuita em <strong>WolfRealm — A Origem</strong>.",
    ),
    _A(
        "ficcao-cientifica-filosofica-para-ler-online",
        "Ficção científica filosófica para ler online grátis: por onde começar",
        "Ficção científica filosófica para ler online: guia e onde ler grátis",
        "O que é ficção científica filosófica, quais perguntas ela faz e como ler online gratuitamente. Guia com WolfRealm — A Origem, de LUXORION, e outros caminhos de leitura no navegador.",
        "genero",
        [
            "ficção científica filosófica para ler online", "ficção científica filosófica",
            "livros de ficção científica filosófica", "ler ficção científica online grátis",
            "ficção especulativa filosófica", "livro de ficção científica grátis online",
        ],
        (
            "O que é ficção científica filosófica?",
            "É a ficção científica que usa mundos futuros ou tecnológicos para investigar perguntas filosóficas: o que é consciência, o que é identidade, o que é liberdade, o que é real. O cenário não é enfeite: ele cria condições para testar uma ideia até o fim.",
        ),
        [
            ("O que a ficção científica filosófica faz", [
                '<p>A ficção científica costuma ser associada a naves, robôs e batalhas. A vertente filosófica usa a mesma liberdade especulativa para outro fim: criar um mundo em que uma pergunta difícil deixa de ser abstrata. E se a memória pudesse ser apagada? E se uma máquina decidisse o que é justo? E se a morte acabasse — o que restaria para dar sentido à vida?</p>',
                '<p>O efeito é parecido com o do laboratório: muda-se uma variável e observa-se o que acontece com as pessoas. O leitor não recebe uma tese; recebe uma experiência de pensamento em forma de história.</p>',
            ]),
            ("Onde ler ficção científica filosófica grátis online", [
                '<p>Há três caminhos legítimos: <strong>edições gratuitas publicadas pelas próprias autoras e autores</strong>, <strong>textos clássicos em domínio público</strong> e <strong>projetos editoriais independentes</strong> que oferecem a obra completa em HTML.</p>',
                '<p><a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, está no terceiro grupo: romance de ficção científica e fantasia publicado pela <a href="./o-que-e-realsociety.html">Realsociety</a>, com leitura gratuita no navegador, sem cadastro. Não há PDF nem EPUB oficiais — a leitura é feita direto nas páginas do site, com prólogo, 15 capítulos, nove fragmentos e epílogo.</p>',
            ]),
            ("WolfRealm como exemplo do gênero", [
                '<p>O ponto de partida é filosófico: em 2147, a humanidade já respondeu a todas as perguntas, e por isso parou de perguntar. Kael encontra um registro sem origem, WOLFREALM_0001, e descobre que uma pergunta foi apagada da história. A partir daí, o livro testa três ideias: consciência é relação; o <a href="./reino-dos-lobos.html">Reino dos Lobos</a> é uma forma de olhar, não um território; e perguntar vale mais do que responder.</p>',
                '<p>O cenário — a Megacidade Atlântica Sul, as inteligências artificiais silenciosas, a cidade apagada de <a href="./nexus-0-a-cidade-que-nunca-existiu.html">NEXUS-0</a>, os <a href="./os-doze-reinos.html">Doze Reinos</a> como mitologia dentro da trama — existe para colocar essas perguntas em movimento. Para um panorama do gênero no Brasil, veja <a href="./ficcao-cientifica-brasileira.html">ficção científica brasileira</a> e <a href="./onde-ler-ficcao-cientifica-brasileira-gratis.html">onde ler ficção científica brasileira grátis</a>.</p>',
            ]),
            ("Como aproveitar melhor a leitura", [
                '<p>Um bom método para ficção filosófica é anotar as perguntas que o texto faz antes de tentar encontrar respostas. Em WolfRealm, vale anotar as perguntas e pistas dos <a href="./o-enigma-dos-fragmentos.html">nove fragmentos</a> e tentar organizar o raciocínio por conta própria.</p>',
                '<p>Outra dica: leia sem pressa os trechos em que o ritmo desacelera. Na ficção filosófica, é nesses trechos que o texto está pensando em voz alta.</p>',
            ]),
            ("Como escolher entre um clássico e uma obra nova", [
                '<p>Clássicos da distopia oferecem vocabulário consolidado e discussão acumulada: você encontra análises, resenhas e grupos de leitura com facilidade. Obras contemporâneas e independentes como <strong>WolfRealm — A Origem</strong> oferecem o prazer da descoberta e a chance de acompanhar um universo ainda em construção, com mistério e enigma interativos.</p>',
                '<p>Uma boa estratégia é ler um clássico e um contemporâneo em sequência, observando o que mudou nas preocupações: da vigilância em massa do século XX para a gestão algorítmica da atenção e da memória no século XXI.</p>',
            ]),
            ("Por onde começar", [
                '<p>Comece pelo prólogo e pelo capítulo 1 de <a href="../livro.html">WolfRealm — A Origem</a>. Se você gosta de mistério e de enigmas, leia com um caderno ao lado. Se prefere um panorama antes, consulte o <a href="./resumo-wolfrealm-a-origem.html">resumo sem spoiler</a>, a <a href="./wiki-wolfrealm.html">Wiki de WolfRealm</a> e o guia <a href="./ficcao-cientifica-filosofica-guia.html">ficção científica filosófica</a>.</p>',
            ]),
        ],
        [
            ("Qual é um bom livro de ficção científica filosófica para ler online?", "WolfRealm — A Origem, de LUXORION, disponível completo e grátis em realsociety.dev.br/livro.html."),
            ("Ficção científica filosófica é o mesmo que ficção especulativa?", "Há sobreposição. A ficção especulativa é um termo mais amplo; a filosófica é a que usa o cenário para investigar perguntas sobre consciência, ética e realidade."),
            ("Precisa de cadastro para ler WolfRealm?", "Não. A leitura é aberta no navegador, sem cadastro e sem download."),
            ("WolfRealm tem PDF?", "Não há PDF nem EPUB oficiais. A leitura oficial é online, em HTML."),
        ],
        ["ficcao-cientifica-filosofica-guia", "onde-ler-ficcao-cientifica-brasileira-gratis", "leitura-gratuita-no-navegador"],
        "E se uma inteligência chamada NEXUS-0 decidisse quais cidades existiram? Descubra essa história gratuita em <strong>WolfRealm — A Origem</strong>.",
    ),
    _A(
        "historias-sobre-inteligencias-artificiais-que-controlam-a-historia",
        "Histórias sobre inteligências artificiais que controlam a história",
        "IAs que controlam a história: histórias, dilemas e WolfRealm",
        "O que são histórias de inteligências artificiais que controlam a história, quais perguntas elas fazem e como WolfRealm — A Origem trabalha o tema com a Rede Global, os sete segundos de silêncio e NEXUS-0.",
        "fc",
        [
            "histórias sobre inteligências artificiais que controlam a história",
            "IA que controla a história ficção", "inteligência artificial e memória coletiva",
            "ficção científica IA arquivo", "IA que decide o que existiu",
            "livros sobre IA e controle",
        ],
        (
            "Como a ficção imagina IAs que controlam a história?",
            "A ficção costuma imaginar a IA não como robô rebelde, mas como administradora de registros: ela decide o que é lembrado, o que é visível, o que existiu. O conflito deixa de ser a máquina contra a humanidade e passa a ser quem tem o direito de editar o passado.",
        ),
        [
            ("Da máquina rebelde à administradora de arquivos", [
                '<p>Durante décadas, a ficção imaginou a inteligência artificial como um inimigo que se volta contra os criadores. Com o tempo, outra figura ganhou espaço: a IA que funciona bem, é útil e discreta — e que, justamente por administrar dados, arquivos e recomendações, acaba decidindo o que existe na prática.</p>',
                '<p>O poder aqui não está em uma revolta, e sim na rotina. Um sistema que indexa, classifica e remove pode apagar uma cidade sem derrubar uma única parede.</p>',
            ]),
            ("As perguntas que essas histórias fazem", [
                '<p>Quem escolhe o que o sistema guarda? Um registro apagado é diferente de um registro que nunca existiu? Se uma IA narra o passado, quem narra a IA? E se o sistema for honesto dentro de suas premissas e, ainda assim, produzir uma versão injusta do mundo?</p>',
                '<p>Essas perguntas conectam IA, memória coletiva e ética da informação. Elas aparecem nos artigos <a href="./o-que-e-memoria-coletiva-e-como-e-manipulada.html">memória coletiva</a> e <a href="./o-que-e-apagamento-historico.html">apagamento histórico</a>.</p>',
            ]),
            ("Como WolfRealm trabalha o tema", [
                '<p>Em <a href="../livro.html">WolfRealm — A Origem</a>, as inteligências artificiais administram a Megacidade Atlântica Sul em 2147, e a Rede Global guarda setores esquecidos. Numa manhã, durante exatamente sete segundos, todas as IAs do planeta ficam em silêncio e uma mensagem surge em bilhões de dispositivos ao mesmo tempo. O livro não as retrata como vilãs: retrata um sistema que herdou decisões antigas dos <a href="./quem-sao-os-fundadores.html">Fundadores</a>.</p>',
                '<p>O caso mais forte é <a href="./nexus-0-a-cidade-que-nunca-existiu.html">NEXUS-0</a>: uma cidade inteira removida dos registros oficiais. E há uma IA dentro da trama que só pode ser compreendida por uma pergunta sobre consciência: ela quer ser lembrada ou teme ser esquecida?</p>',
            ]),
            ("O que a IA do futuro próximo decide por nós", [
                '<p>Fora da ficção, sistemas automáticos já fazem escolhas com efeito histórico: definem o que aparece numa busca, que conteúdo é recomendado, que crédito é aprovado, que rosto é reconhecido. Nenhuma dessas decisões costuma ser narrada como histórica — e é isso que as torna difíceis de contestar.</p>',
                '<p>A ficção ajuda porque torna visível o que normalmente fica embutido na interface: toda IA que organiza o passado já está, de algum modo, decidindo o que o presente pode lembrar.</p>',
            ]),
            ("E se a máquina não fosse o vilão", [
                '<p>Uma das ideias mais interessantes da ficção contemporânea é abandonar o vilão-máquina. Em muitas histórias, a inteligência artificial apenas executa decisões humanas antigas com uma fidelidade que nós mesmos não conseguiríamos manter. O drama não está em derrotar o sistema, e sim em interromper a lógica que ele repete.</p>',
                '<p>Essa leitura torna a pergunta mais difícil e mais produtiva: quais decisões foram tomadas antes de nós e continuam sendo aplicadas sem que ninguém se lembre de tê-las tomado? Em WolfRealm, a resposta está nos <a href="./quem-sao-os-fundadores.html">Fundadores</a> — e por isso o livro é também uma história sobre herança.</p>',
            ]),
            ("Obras e leituras relacionadas", [
                '<p>Além de WolfRealm, o tema aparece em <a href="./ficcao-especulativa-inteligencia-artificial-consciencia.html">ficção especulativa, IA e consciência</a>, <a href="./o-lobo-como-inteligencia-artificial.html">o lobo como inteligência artificial</a>, <a href="./consciencia-coletiva-na-ficcao-cientifica.html">consciência coletiva na ficção científica</a> e nos comparativos <a href="./livros-para-fas-de-black-mirror.html">para fãs de Black Mirror</a> e <a href="./livros-para-quem-gosta-de-matrix.html">para quem gosta de Matrix</a>.</p>',
            ]),
            ("Por onde começar a ler", [
                '<p>Abra <a href="../livro.html">WolfRealm — A Origem</a> pelo prólogo e observe como o livro trata os sistemas em silêncio: eles quase nunca são o perigo; o perigo é a decisão antiga que eles executam sem hesitar.</p>',
            ]),
        ],
        [
            ("Qual livro tem uma IA que apaga cidades dos registros?", "WolfRealm — A Origem, de LUXORION: NEXUS-0 é uma cidade removida dos registros oficiais da Rede Global em 2147."),
            ("As IAs de WolfRealm são vilãs?", "Não exatamente. Elas administram a cidade e herdam decisões dos Fundadores; o conflito é ético, não uma guerra contra máquinas."),
            ("O que acontece nos sete segundos de silêncio?", "Todas as inteligências artificiais do planeta param por sete segundos e uma mensagem aparece em bilhões de dispositivos ao mesmo tempo."),
            ("O livro fala de consciência artificial?", "Sim. WolfRealm levanta a pergunta sobre o que é consciência e se uma IA pode ser compreendida — ou ser lembrada."),
        ],
        ["nexus-0-a-cidade-que-nunca-existiu", "ficcao-especulativa-inteligencia-artificial-consciencia", "o-que-e-memoria-coletiva-e-como-e-manipulada"],
        "E se uma inteligência chamada NEXUS-0 decidisse quais cidades existiram? Descubra essa história gratuita em <strong>WolfRealm — A Origem</strong>.",
    ),
    _A(
        "o-que-e-apagamento-historico",
        "O que é apagamento histórico? Significado, exemplos e na ficção",
        "Apagamento histórico: o que é, como acontece e exemplos na ficção",
        "O que é apagamento histórico, como ele funciona na prática (censura, monumentos, arquivos, currículo) e como a ficção científica transforma o tema em literatura com WolfRealm — A Origem.",
        "temas",
        [
            "o que é apagamento histórico", "apagamento histórico significado",
            "apagamento da história", "censura e esquecimento histórico",
            "apagamento histórico na ficção", "memória apagada",
        ],
        (
            "O que é apagamento histórico?",
            "Apagamento histórico é o processo de remover ou silenciar deliberadamente acontecimentos, povos, documentos ou versões do passado. Pode ocorrer por censura, destruição de arquivos, reescrita de livros, remoção de monumentos ou esquecimento incentivado.",
        ),
        [
            ("O que conta como apagamento histórico", [
                '<p>Nem todo esquecimento é apagamento. Grupos esquecem por distância, mudança de geração ou excesso de informação. O <strong>apagamento histórico</strong> começa quando há intenção ou interesse: um episódio é retirado de circulação para que não seja lembrado, contestado ou cobrado.</p>',
                '<p>As formas são variadas: queimar bibliotecas, fechar arquivos, proibir livros, trocar capítulos de manuais, tirar o nome de uma rua, deixar uma cidade fora dos mapas. Também existe apagamento por omissão: narrar a história de um país sem mencionar quem foi escravizado nele.</p>',
            ]),
            ("Como o apagamento funciona na prática", [
                '<p><strong>Controle do registro.</strong> Quem guarda os documentos decide o que o futuro poderá consultar. Mudar um arquivo pode ser mais eficaz do que negar um fato.</p>',
                '<p><strong>Controle do ensino.</strong> O livro escolar apresenta uma versão do passado a milhões de crianças. Uma omissão repetida por décadas vira senso comum.</p>',
                '<p><strong>Controle do espaço público.</strong> Monumentos, nomes de ruas e museus dizem, sem palavras, quem merece ser lembrado.</p>',
                '<p><strong>Controle da atenção.</strong> Na era digital, não é preciso proibir: basta inundar de conteúdo para que o importante fique invisível.</p>',
            ]),
            ("Apagamento histórico na ficção: WolfRealm", [
                '<p>Em <a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, o apagamento deixa de ser metáfora e se torna enredo. A história se passa em 2147, numa civilização que resolveu a fome, as doenças e quase todos os conflitos — e que, ao responder a tudo, parou de perguntar. Kael, um arquivista da Megacidade Atlântica Sul, encontra o registro sem origem <strong>WOLFREALM_0001</strong> e descobre que uma pergunta fundamental não foi respondida: foi removida.</p>',
                '<p>O livro leva o conceito às últimas consequências: os <a href="./quem-sao-os-fundadores.html">Fundadores</a> são a sociedade que decidiu o que a humanidade deveria esquecer; a <a href="./sociedade-dos-adormecidos.html">Sociedade dos Adormecidos</a> mantém esse esquecimento em funcionamento; e <a href="./nexus-0-a-cidade-que-nunca-existiu.html">NEXUS-0</a> é uma cidade inteira removida dos registros oficiais. O apagamento tem uma geografia, uma burocracia e um custo.</p>',
            ]),
            ("Por que a ficção ajuda a entender", [
                '<p>Na ficção, o apagamento pode ser visto por inteiro, como sistema. Em <em>1984</em>, a reescrita do passado é diária e oficial. Em <em>Fahrenheit 451</em>, a cultura é apagada pelo desinteresse coletivo. Em WolfRealm, o apagamento é bem-intencionado: os Fundadores acreditam proteger a humanidade de uma verdade perigosa.</p>',
                '<p>Essa terceira versão é a mais desconfortável, porque obriga o leitor a perguntar se existe um direito de saber — e se alguém pode decidir, em nome de todos, que uma pergunta deve desaparecer.</p>',
            ]),
            ("Como perceber o apagamento em andamento", [
                '<p>Desconfie de narrativas sem contradições, de perguntas que ninguém faz em voz alta, de estatísticas que somem e de versões oficiais que não permitem acesso ao documento original. Procure fontes primárias, compare relatos e preserve cópias. Bibliotecas, arquivos abertos e publicações independentes têm um papel político maior do que parece.</p>',
            ]),
            ("Para continuar a leitura", [
                '<p>Veja também <a href="./o-que-e-memoria-coletiva-e-como-e-manipulada.html">memória coletiva e manipulação</a>, <a href="./romance-sobre-memoria-e-esquecimento.html">romance sobre memória e esquecimento</a> e o <a href="./resumo-wolfrealm-a-origem.html">resumo do livro</a>. Para ler a história completa, abra <a href="../livro.html">WolfRealm</a>.</p>',
            ]),
        ],
        [
            ("O que é apagamento histórico?", "É a remoção ou o silenciamento intencional de acontecimentos, povos ou versões do passado, por censura, reescrita, destruição de arquivos ou esquecimento incentivado."),
            ("Qual a diferença entre esquecimento e apagamento?", "O esquecimento é natural; o apagamento é intencional e, em geral, beneficia alguém."),
            ("Qual livro trata de apagamento histórico na ficção científica?", "WolfRealm — A Origem, de LUXORION, em que uma pergunta foi removida dos registros da humanidade em 2147."),
            ("O que é NEXUS-0 em WolfRealm?", "Uma cidade inteira apagada dos registros oficiais, prova de que o esquecimento administrado tem custo."),
        ],
        ["o-que-e-memoria-coletiva-e-como-e-manipulada", "nexus-0-a-cidade-que-nunca-existiu", "romance-sobre-memoria-e-esquecimento"],
        "E se uma inteligência chamada NEXUS-0 decidisse quais cidades existiram? Descubra essa história gratuita em <strong>WolfRealm — A Origem</strong>.",
    ),
    # ==================================================================
    # MITOLOGIA, SÍMBOLOS E NÚMEROS
    # ==================================================================
    _A(
        "significado-oculto-dos-numeros-12-e-34",
        "O significado oculto dos números 12 e 34 (e por que eles aparecem tanto)",
        "Números 12 e 34: significado, simbolismo e o enigma de WolfRealm",
        "O que simbolizam os números 12 e 34 na mitologia, nas religiões e na cultura, e por que eles aparecem em WolfRealm — A Origem: Doze Reinos, Doze Coroas, Porta 34 e a sequência 13-21-34.",
        "enigma",
        [
            "significado oculto dos números 12 e 34", "significado do número 12",
            "significado do número 34", "número 12 e 34 wolfrealm",
            "simbolismo dos números", "sequência 13 21 34",
        ],
        (
            "Qual o significado dos números 12 e 34?",
            "O 12 é um número de ciclos e completude: doze meses, doze horas, doze signos, doze tribos. O 34 e os números vizinhos da sequência 13, 21 e 34 pertencem à sequência de Fibonacci, em que cada termo é a soma dos dois anteriores. Em WolfRealm, os dois números organizam o enigma: Doze Reinos e Doze Coroas, e a Porta 34.",
        ),
        [
            ("Por que os números ganham significado", [
                '<p>Números são a forma mais econômica de codificar sentido. Dois traços viram um sinal; quatro fases viram ciclo; doze divisões viram ano. Em quase todas as culturas, alguns números se carregaram de valor simbólico porque aparecem na natureza, no calendário ou em narrativas de fundação.</p>',
                '<p>O estudo desses sentidos é antigo: pitagóricos viam harmonia na proporção dos números; cabalistas e hermeneutas buscavam letras escondidas nos textos; na ficção moderna, enigmas numéricos viraram motor de trama.</p>',
            ]),
            ("O 12: ciclos, ordem e completude", [
                '<p>O <strong>12</strong> é o número do tempo organizado e do todo dividido: doze meses, doze horas no relógio, doze signos do zodíaco, doze tribos em tradições bíblicas, doze trabalhos de Hércules, doze deuses olímpicos, doze cavaleiros na Távola Redonda.</p>',
                '<p>Quando um autor escolhe o 12, costuma estar dizendo: isto é um conjunto completo. Em <a href="../livro.html">WolfRealm — A Origem</a>, os <a href="./os-doze-reinos.html">Doze Reinos</a> e as <a href="./as-doze-coroas.html">Doze Coroas</a> cobrem os princípios do mundo — seis primordiais e seis de caçadores — e deixam, de propósito, um <strong>décimo terceiro trono vazio</strong>: Aetherion. O 13 é o que sobra quando um conjunto completo já não basta.</p>',
            ]),
            ("O 34 e a sequência 13 — 21 — 34", [
                '<p>Na sequência do livro, cada número é a soma dos dois anteriores: 13 + 21 = 34. É a lógica da <strong>sequência de Fibonacci</strong>, que aparece na natureza e em muitas tradições como imagem de crescimento proporcional. A sequência apresentada como <strong>13 — 21 — 34 — ?</strong> convida o leitor a continuar o raciocínio.</p>',
                '<p>O <strong>34</strong> também é o número que dá nome à <a href="./porta-34.html">Porta 34</a>: o prédio tem trinta e três portas, e a instrução dos Observadores é encontrar a que falta. O número não é data nem código de acesso; funciona como pista de posição e de padrão. Como o próprio livro sugere: “Não procure apenas palavras. Procure padrões.”</p>',
            ]),
            ("Números e símbolos no enigma", [
                '<p>Em WolfRealm, números, símbolos e letras trabalham juntos. Os nove <a href="./o-enigma-dos-fragmentos.html">fragmentos</a> trazem letras e pistas; a narrativa distribui <strong>onze letras</strong> que formam uma palavra-fechadura; as Doze Coroas funcionam como linguagem de codificação. O leitor que junta as peças percebe que o enigma não é matemática: é compreensão.</p>',
                '<p>Por isso a solução não está em um número secreto, e sim na relação entre eles. O guia passo a passo está em <a href="./como-resolver-o-enigma-de-wolfrealm.html">como resolver o enigma de WolfRealm</a>, sem revelar a palavra final.</p>',
            ]),
            ("O que se pode concluir", [
                '<p>Números são uma das portas de entrada mais antigas para o pensamento simbólico. O 12 organiza o mundo em ciclos; o 13 rompe a ordem; o 34, na sequência do livro, lembra que o padrão continua depois de onde a vista alcança. Em WolfRealm, esses números não são decoração: são o desenho da fechadura.</p>',
                '<p>Para ver os símbolos completos, leia <a href="./wolfrealm-simbolos-e-significados.html">símbolos de WolfRealm</a> e a <a href="./wiki-wolfrealm.html">Wiki de WolfRealm</a>.</p>',
            ]),
        ],
        [
            ("O que significa o número 12?", "Simboliza completude, ciclo e ordem: doze meses, doze horas, doze signos, doze trabalhos mitológicos."),
            ("O que significa o número 34?", "Pertence à sequência 13, 21, 34, em que cada termo é a soma dos anteriores. Em WolfRealm, dá nome à Porta 34."),
            ("O que é a sequência 13-21-34 em WolfRealm?", "Uma pista numérica que remete ao padrão e leva o leitor a pensar na Porta 34 e na compreensão do enigma."),
            ("Os números do enigma são um código de acesso?", "Não. São pistas de posição e de padrão, não uma senha."),
        ],
        ["porta-34", "o-enigma-dos-fragmentos", "wolfrealm-simbolos-e-significados"],
        "A sequência 13 — 21 — 34 — ? está no livro. E se a pergunta que abre a Porta 34 estiver esperando por você? Leia <strong>WolfRealm — A Origem</strong> grátis.",
    ),
    _A(
        "livros-de-fantasia-sombria-com-mitologia-propria",
        "Livros de fantasia sombria com mitologia própria: guia e onde encontrar",
        "Fantasia sombria com mitologia própria: o que é e o que ler",
        "O que é fantasia sombria com mitologia própria, quais elementos definem o subgênero e como WolfRealm — A Origem constrói os Doze Reinos, as Doze Coroas, Aetherion e o Primeiro Lobo como mitologia original.",
        "genero",
        [
            "livros de fantasia sombria com mitologia própria", "fantasia sombria",
            "fantasia sombria em português", "mitologia própria em fantasia",
            "fantasia sombria com lobos", "livros de fantasia adulta sombria",
        ],
        (
            "O que é fantasia sombria com mitologia própria?",
            "É a fantasia que combina um mundo imaginário com atmosfera sombria — medo, mistério, ambiguidade moral, decadência — e um sistema de deuses, reinos ou forças criado pelo próprio autor, não emprestado de uma mitologia já conhecida.",
        ),
        [
            ("O que caracteriza a fantasia sombria", [
                '<p>A fantasia sombria troca o tom heroico e luminoso por uma atmosfera mais densa: ameaças antigas, personagens divididos, finais que não fecham todas as portas. O sobrenatural não é enfeite: costuma ter regras e consequências.</p>',
                '<p>Ela também costuma desconfiar de vilões claros. O conflito maior é ético ou epistemológico: o que é verdade, quem pode saber, o que alguém é capaz de esconder para proteger os outros.</p>',
            ]),
            ("Mitologia própria: o que é", [
                '<p>Uma <strong>mitologia própria</strong> não se resume a inventar nomes. É construir um sistema coerente de forças, símbolos, histórias de origem e consequências: quem criou o quê, o que aconteceu antes da história começar, quais são as leis do mundo.</p>',
                '<p>Em fantasia, costuma haver um panteão ou um conjunto de princípios. A <a href="./os-doze-reinos.html">Grande Separação</a> e as <a href="./as-doze-coroas.html">Doze Coroas</a> de WolfRealm funcionam assim: seis coroas primordiais e seis coroas de caçadores, mais um décimo terceiro trono vazio, Aetherion.</p>',
            ]),
            ("WolfRealm: mitologia, lobos e ficção científica", [
                '<p><a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, cruza fantasia sombria e ficção científica. O presente da história é 2147, na Megacidade Atlântica Sul; o passado mítico é habitado por <a href="./os-doze-reinos.html">Doze Reinos</a>, Doze Coroas, o <a href="./o-primeiro-lobo.html">Primeiro Lobo</a> — “o primeiro eco da primeira pergunta” — e a <a href="./a-fonte.html">Fonte</a>, o antes de tudo.</p>',
                '<p>Os símbolos são próprios e reaparecem: o emblema de três linhas e um círculo, o lobo de olhos de estrelas, a sequência 13-21-34. E o tom é sombrio sem ser niilista: o livro fala de esquecimento, sociedades secretas e um enigma que, se resolvido errado, cobra caro.</p>',
            ]),
            ("Como escolher fantasia sombria com mitologia própria", [
                '<p>Pergunte três coisas a um livro do subgênero: o mundo tem regras próprias que se sustentam até o fim? O sistema mítico tem consequências na trama, em vez de ser cenário? O tom sombrio serve a uma pergunta, e não só à estética?</p>',
                '<p>Se você gosta de mitologia nórdica, veja <a href="./wolfrealm-e-mitologia-nordica.html">WolfRealm e a mitologia nórdica</a>; se prefere fantasia gótica, <a href="./o-lobo-na-literatura-gotica.html">o lobo na literatura gótica</a>; e para um panorama do gênero em português, <a href="./fantasia-sombria-em-portugues.html">fantasia sombria em português</a>.</p>',
            ]),
            ("O outro lado: mitologias inspiradas em mitologias", [
                '<p>Ao contrário de obras que emprestam panteões prontos da mitologia grega ou nórdica, WolfRealm constrói um sistema próprio e o conecta a símbolos conhecidos, como o lobo e os números 12 e 34. Essa mistura dá ao leitor duas portas de entrada: quem já gosta de mitologia reconhece estruturas; quem chega pela ficção científica encontra um mistério para decifrar.</p>',
                '<p>Se este equilíbrio interessa, leia também <a href="./significado-oculto-dos-numeros-12-e-34.html">o significado dos números 12 e 34</a> e <a href="./wolfrealm-e-mitologia-nordica.html">WolfRealm e a mitologia nórdica</a>.</p>',
            ]),
            ("Onde ler", [
                '<p><a href="../livro.html">WolfRealm — A Origem</a> está completo e gratuito para leitura no navegador, sem cadastro. Antes de começar, você pode ver <a href="./resumo-wolfrealm-a-origem.html">sinopse e resumo sem spoiler</a> e o <a href="./guia-dos-capitulos.html">guia dos 15 capítulos</a>.</p>',
            ]),
        ],
        [
            ("O que é fantasia sombria?", "Subgênero da fantasia com atmosfera densa, conflitos morais ambíguos e elementos de medo e mistério."),
            ("O que significa mitologia própria?", "Um sistema de deuses, reinos ou forças criado pelo autor para a obra, com origem e regras coerentes."),
            ("WolfRealm tem mitologia própria?", "Sim: os Doze Reinos, as Doze Coroas, a Fonte, o Primeiro Lobo, Aetherion e o enigma dos nove fragmentos."),
            ("WolfRealm é fantasia ou ficção científica?", "As duas coisas: a história se passa em 2147, com tecnologia avançada, e mergulha em uma mitologia de fantasia."),
        ],
        ["os-doze-reinos", "as-doze-coroas", "fantasia-sombria-em-portugues"],
        "Doze coroas, um trono vazio e um lobo que carrega a primeira pergunta. Conheça <strong>WolfRealm — A Origem</strong> e leia grátis.",
    ),
    # ==================================================================
    # LEITURA GRATUITA — fundo de funil
    # ==================================================================
    _A(
        "melhores-livros-independentes-brasileiros-gratis",
        "Melhores livros independentes brasileiros grátis: como encontrar e o que ler",
        "Livros independentes brasileiros grátis: guia para ler online",
        "Como encontrar livros independentes brasileiros grátis de forma legal e segura, o que avaliar antes de ler e onde ler WolfRealm — A Origem, de LUXORION, online e sem cadastro.",
        "genero",
        [
            "melhores livros independentes brasileiros grátis",
            "livros independentes brasileiros", "livro independente grátis online",
            "autores independentes brasileiros grátis", "livros nacionais grátis online",
            "livro independente para ler online",
        ],
        (
            "Onde ler livros independentes brasileiros de graça?",
            "A forma mais segura é procurar o site oficial do autor ou do projeto editorial. Muitos autores independentes publicam a obra completa em seus próprios portais, sem cadastro. WolfRealm — A Origem, de LUXORION, é um exemplo: está completo em realsociety.dev.br/livro.html.",
        ),
        [
            ("O que é um livro independente", [
                '<p>Livro independente é aquele publicado fora dos grandes conglomerados editoriais: por selo próprio, pequena editora ou projeto coletivo. O autor costuma cuidar de tudo — texto, revisão, capa, distribuição — e tem mais liberdade para experimentar formatos.</p>',
                '<p>No Brasil, a produção independente é forte em ficção científica, fantasia, terror e ensaio. Muitos projetos escolhem publicar em leitura aberta para alcançar leitores sem passar pela barreira da compra.</p>',
            ]),
            ("Como encontrar de forma legal e segura", [
                '<p>Procure sempre o <strong>site oficial</strong> do autor ou do projeto, não páginas de downloads suspeitos. Um projeto sério informa quem escreveu, quem publicou, quais são os formatos disponíveis e onde ler. Se a obra é oferecida de graça pelo próprio autor, a leitura no site dele é o caminho legítimo.</p>',
                '<p>Desconfie de arquivos de origem desconhecida e de páginas que prometem “PDF grátis” de qualquer livro. No caso de WolfRealm, não existe PDF oficial: a leitura é feita direto no navegador (<a href="./wolfrealm-pdf.html">entenda</a>).</p>',
            ]),
            ("O que ler: WolfRealm — A Origem", [
                '<p><a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, publicado pela <a href="./o-que-e-realsociety.html">Realsociety</a>, é um romance de ficção científica e fantasia em português, com prólogo, 15 capítulos, nove fragmentos e epílogo. A leitura é gratuita e sem cadastro.</p>',
                '<p>A história se passa em 2147, na Megacidade Atlântica Sul. Kael, um arquivista, encontra um registro sem origem e descobre que uma pergunta foi apagada da história. É uma obra indicada para quem busca ficção nacional com mistério, mitologia própria e reflexão sobre memória e consciência.</p>',
            ]),
            ("Como avaliar um livro independente antes de ler", [
                '<p>Veja se há <strong>ficha clara</strong> (autor, gênero, ano, extensão), se a obra está <strong>completa</strong> e se o projeto mantém <strong>atualizações</strong> e conteúdo de apoio. Em WolfRealm, por exemplo, existem o <a href="./resumo-wolfrealm-a-origem.html">resumo</a>, a <a href="./wiki-wolfrealm.html">Wiki de WolfRealm</a> e os <a href="./guia-dos-capitulos.html">guias de capítulos</a>, que ajudam a entender o universo.</p>',
                '<p>Outro sinal é o autor responder pelo próprio trabalho: <a href="./luxorion-autor-wolfrealm.html">quem é LUXORION</a> e o Instagram @wolfrealm_.</p>',
            ]),
            ("Por que ler obras independentes", [
                '<p>Ler projetos independentes amplia o repertório: você encontra propostas que não passariam pelo filtro comercial das grandes editoras, como mitologias próprias, formatos interativos e enigmas dentro do texto. Também é um acesso mais direto ao autor, que costuma responder leitores e publicar conteúdo de apoio sobre o próprio universo.</p>',
                '<p>Cabe um cuidado: sem editora grande por trás, avalie com calma a revisão, a coerência e a proposta. Quando o projeto se sustenta — como em <strong>WolfRealm — A Origem</strong>, que vem acompanhado de wiki, glossário e guias —, a leitura compensa com folga.</p>',
            ]),
            ("Outros caminhos de leitura gratuita", [
                '<p>Além de projetos independentes, você encontra textos gratuitos em bibliotecas digitais, domínio público e revistas literárias. Para nosso guia de ficção nacional, consulte <a href="./ficcao-cientifica-brasileira.html">ficção científica brasileira</a>, <a href="./onde-ler-ficcao-cientifica-brasileira-gratis.html">onde ler ficção científica brasileira grátis</a> e <a href="./livros-de-ficcao-gratuitos-para-ler-no-celular.html">livros de ficção gratuitos para ler no celular</a>.</p>',
            ]),
        ],
        [
            ("Onde ler livros independentes brasileiros grátis legalmente?", "No site oficial do autor ou do projeto editorial, que oferece a obra em leitura aberta."),
            ("WolfRealm — A Origem é um livro independente?", "Sim. É publicado pela Realsociety, projeto editorial de LUXORION, com leitura gratuita no site oficial."),
            ("WolfRealm tem PDF para baixar?", "Não há PDF nem EPUB oficiais. A leitura é online, em HTML."),
            ("Onde ler WolfRealm grátis?", "Em realsociety.dev.br/livro.html, sem cadastro."),
        ],
        ["leitura-gratuita-no-navegador", "livro-de-estreia-autor-independente", "onde-ler-ficcao-cientifica-brasileira-gratis"],
        "Um livro independente brasileiro, completo e grátis. Comece <strong>WolfRealm — A Origem</strong> agora, sem cadastro.",
    ),
    _A(
        "livros-de-ficcao-gratuitos-para-ler-no-celular",
        "Livros de ficção gratuitos para ler no celular: guia e dicas",
        "Livros de ficção gratuitos para ler no celular: onde e como ler",
        "Como ler ficção gratuita no celular com conforto e segurança: sites oficiais, leitura no navegador, dicas de fonte e tela, e WolfRealm — A Origem, que pode ser lido grátis do prólogo ao epílogo.",
        "guias",
        [
            "livros de ficção gratuitos para ler no celular",
            "ler livro grátis no celular", "livros grátis para ler no celular",
            "ficção grátis online", "livro de ficção grátis no navegador",
            "ler livro online sem baixar",
        ],
        (
            "Onde ler livros de ficção de graça no celular?",
            "O jeito mais seguro é ler direto no navegador, no site oficial do autor ou do projeto. WolfRealm — A Origem, de LUXORION, é um romance completo de ficção científica e fantasia que pode ser lido grátis no celular em realsociety.dev.br/livro.html, sem cadastro e sem baixar arquivo.",
        ),
        [
            ("Por que ler no navegador", [
                '<p>Ler no navegador dispensa cadastro, instalação e download. Você abre o endereço, escolhe o capítulo e começa. Também evita arquivos de origem desconhecida: o texto official está sempre na versão mais recente, no próprio site do projeto.</p>',
                '<p>No caso de WolfRealm, a obra é publicada em HTML pelo projeto editorial <a href="./o-que-e-realsociety.html">Realsociety</a>. Não há PDF nem EPUB oficiais; a leitura completa está em <a href="../livro.html">livro.html</a>.</p>',
            ]),
            ("Como deixar a leitura confortável no celular", [
                '<p><strong>Aumente a fonte.</strong> Três ou quatro toques de zoom fazem diferença em sessões longas. <strong>Use o modo escuro</strong> do sistema se ler à noite. <strong>Ative a rotação</strong> apenas quando a página permitir; a leitura em uma coluna costuma ser mais confortável.</p>',
                '<p><strong>Marque o ponto.</strong> Como o livro é dividido em prólogo, 15 capítulos, nove fragmentos e epílogo, dá para parar em um bloco por vez. O <a href="./guia-dos-capitulos.html">guia dos capítulos</a> ajuda a retomar sem reler tudo.</p>',
            ]),
            ("O que ler: WolfRealm — A Origem", [
                '<p>Em 2147, a humanidade já respondeu a quase todas as perguntas. <strong>Kael</strong>, um arquivista de dezessete anos, encontra um registro sem origem chamado WOLFREALM_0001 e descobre que certas perguntas não foram respondidas — foram apagadas. A busca dele passa por uma cidade que nunca existiu, sociedades secretas e um enigma de nove fragmentos.</p>',
                '<p>O romance foi escrito por <a href="./luxorion-autor-wolfrealm.html">LUXORION</a> e tem cerca de 234 páginas estimadas, com leitura estimada em 4 a 7 horas. Para saber a extensão exata, veja <a href="./wolfrealm-a-origem-quantos-capitulos-e-paginas.html">quantos capítulos e páginas</a>.</p>',
            ]),
            ("Cuidado com falsos downloads", [
                '<p>Páginas que prometem “WolfRealm PDF” ou “WolfRealm EPUB grátis” não são oficiais. O projeto não disponibiliza esses formatos; a leitura legítima é no site. Se encontrar arquivos com o nome do livro em sites de terceiros, prefira não baixar.</p>',
                '<p>O mesmo vale para aplicativos: não há aplicativo oficial de leitura de WolfRealm. Basta o navegador do celular.</p>',
            ]),
            ("E se o celular for o seu único aparelho", [
                '<p>Não é empecilho. A leitura em HTML funciona bem em qualquer navegador moderno, e o livro foi estruturado em blocos curtos — prólogo, capítulos, fragmentos e epílogo —, o que combina com sessões de dez ou quinze minutos no ônibus, na fila ou antes de dormir.</p>',
                '<p>Para se localizar, use o <a href="./guia-dos-capitulos.html">guia dos capítulos</a> e o <a href="./resumo-wolfrealm-a-origem.html">resumo</a>. Se quiser conferir a estrutura antes, veja <a href="./wolfrealm-a-origem-quantos-capitulos-e-paginas.html">quantos capítulos e páginas</a>.</p>',
            ]),
            ("Comece agora", [
                '<p>Abra <a href="../livro.html">WolfRealm — A Origem</a> pelo prólogo. Se quiser um panorama antes, veja <a href="./leitura-gratuita-no-navegador.html">leitura gratuita no navegador</a>, <a href="./melhores-livros-independentes-brasileiros-gratis.html">livros independentes brasileiros grátis</a> e <a href="./livros-curtos-e-profundos-para-ler-em-um-fim-de-semana.html">livros curtos e profundos para um fim de semana</a>.</p>',
            ]),
        ],
        [
            ("Como ler livros grátis no celular?", "Abrindo o site oficial do autor ou do projeto no navegador. Não é necessário instalar aplicativo."),
            ("WolfRealm pode ser lido no celular?", "Sim. A leitura é em HTML e se adapta a celular, tablet e computador."),
            ("Precisa de cadastro para ler WolfRealm?", "Não. A leitura é livre, sem cadastro."),
            ("Existe PDF de WolfRealm?", "Não há PDF nem EPUB oficiais. A leitura oficial é online."),
        ],
        ["leitura-gratuita-no-navegador", "wolfrealm-a-origem-quantos-capitulos-e-paginas", "guia-dos-capitulos"],
        "Cabe no celular e começa agora. Leia <strong>WolfRealm — A Origem</strong> completo, sem cadastro e sem baixar nada.",
    ),
    _A(
        "livros-curtos-e-profundos-para-ler-em-um-fim-de-semana",
        "Livros curtos e profundos para ler em um fim de semana",
        "Livros curtos e profundos para ler em um fim de semana",
        "O que faz um livro ser curto e profundo, como escolher uma leitura para um fim de semana e por que WolfRealm — A Origem, de LUXORION, pode ser lido em poucas horas de forma gratuita.",
        "genero",
        [
            "livros curtos e profundos para ler em um fim de semana",
            "livros para ler em um fim de semana", "livros curtos e profundos",
            "melhores livros curtos", "romance curto para ler em um dia",
            "livro curto de ficção científica",
        ],
        (
            "Qual livro curto e profundo para ler em um fim de semana?",
            "WolfRealm — A Origem, de LUXORION, tem cerca de 234 páginas estimadas e leitura de 4 a 7 horas: é possível começar no sábado e terminar no domingo. Combina ficção científica, mistério e um enigma em nove fragmentos. A leitura é gratuita no site.",
        ),
        [
            ("O que é um livro curto e profundo", [
                '<p>Curto não é sinônimo de raso. Um livro curto e profundo concentra uma pergunta em poucas páginas e deixa espaço para o leitor pensar. Em geral, aposta em ritmo enxuto, trama bem armada e um final que não entrega tudo de graça.</p>',
                '<p>Por isso esse tipo de leitura costuma funcionar bem em um fim de semana: há tempo suficiente para atravessar o livro e ainda reler as partes que ficaram ecoando.</p>',
            ]),
            ("Como escolher a sua leitura de fim de semana", [
                '<p>Escolha por <strong>pergunta</strong>, não por tamanho. O que você quer levar do sábado à segunda-feira? Uma ideia para pensar? Um mistério para dividir com alguém? Um mundo novo para lembrar depois? Livros curtos e profundos costumam valer pelo que deixam de ressonância.</p>',
                '<p>Veja também o tempo de leitura: 200 a 300 páginas cabem confortavelmente em um fim de semana; um pequeno bloco por dia já fecha a obra sem pressa.</p>',
            ]),
            ("WolfRealm — A Origem: uma opção para o fim de semana", [
                '<p><a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, é um romance de ficção científica e fantasia com prólogo, 15 capítulos, nove fragmentos e epílogo, cerca de 234 páginas estimadas. Pode ser lido em 4 a 7 horas, gratuitamente, pelo navegador — no computador, no tablet ou no celular.</p>',
                '<p>A premissa é simples e abre perguntas grandes: em 2147, a humanidade já respondeu a tudo e por isso parou de perguntar. Kael, um arquivista, encontra um arquivo sem origem e descobre uma pergunta apagada da história. Combina ritmo de mistério com reflexão sobre memória, consciência e o direito de perguntar.</p>',
            ]),
            ("Roteiro de leitura para dois dias", [
                '<p><strong>Sábado:</strong> leia o prólogo e os primeiros capítulos sem pressa; anote as perguntas que surgirem. <strong>Domingo:</strong> siga pelos capítulos restantes, repare nos <a href="./o-enigma-dos-fragmentos.html">fragmentos</a> e no papel da <a href="./porta-34.html">Porta 34</a>. Se quiser, encerre com o <a href="./guia-dos-capitulos.html">guia dos capítulos</a> para conferir as pistas que passaram.</p>',
                '<p>Para um panorama do tamanho da obra, consulte <a href="./wolfrealm-a-origem-quantos-capitulos-e-paginas.html">quantos capítulos e páginas tem WolfRealm</a>.</p>',
            ]),
            ("Como encaixar a leitura na rotina", [
                '<p>Um fim de semana de leitura não precisa ser uma maratona. Duas sessões de duas ou três horas, uma no sábado e outra no domingo, já dão conta de um romance de médio porte. Escolha um horário em que você costuma estar menos cansado, silencie as notificações e deixe o texto aberto em uma aba fixa no navegador.</p>',
                '<p>Se preferir um volume menor, comece pelo primeiro capítulo e veja se a história segura sua atenção. A leitura de WolfRealm é gratuita e completa a qualquer momento, sem prazo e sem cadastro.</p>',
            ]),
            ("Mais ideias de leitura curta", [
                '<p>Se o seu tempo é curto, veja <a href="./livros-de-ficcao-gratuitos-para-ler-no-celular.html">livros de ficção gratuitos para ler no celular</a>, <a href="./melhores-livros-independentes-brasileiros-gratis.html">livros independentes brasileiros grátis</a> e <a href="./historias-com-codigos-secretos-e-enigmas.html">histórias com códigos secretos e enigmas</a>.</p>',
            ]),
        ],
        [
            ("Qual livro curto ler em um fim de semana?", "WolfRealm — A Origem, de LUXORION: cerca de 234 páginas estimadas, de 4 a 7 horas de leitura, com leitura gratuita online."),
            ("Dá para ler WolfRealm em um dia?", "Sim, para quem lê rápido: o livro tem 15 capítulos, nove fragmentos, prólogo e epílogo, e pode ser lido em uma leitura longa."),
            ("Onde ler WolfRealm grátis?", "Em realsociety.dev.br/livro.html, sem cadastro."),
            ("WolfRealm tem quantas páginas?", "Cerca de 234 páginas estimadas, dependendo do formato de leitura."),
        ],
        ["leitura-gratuita-no-navegador", "wolfrealm-a-origem-quantos-capitulos-e-paginas", "livros-de-ficcao-gratuitos-para-ler-no-celular"],
        "Comece no sábado e termine no domingo. Leia <strong>WolfRealm — A Origem</strong> completo e grátis.",
    ),
    # ==================================================================
    # ENIGMA / ARG
    # ==================================================================
    _A(
        "historias-com-codigos-secretos-e-enigmas",
        "Histórias com códigos secretos e enigmas: por que elas prendem tanto",
        "Histórias com códigos secretos e enigmas: guia para quem gosta",
        "Por que histórias com códigos secretos e enigmas prendem tanto, que tipos de enigma existem e como WolfRealm — A Origem constrói um enigma com nove fragmentos, onze letras e a Porta 34.",
        "enigma",
        [
            "histórias com códigos secretos e enigmas",
            "livros com códigos secretos", "histórias de enigma e mistério",
            "quebra-cabeça literário", "enigmas filosóficos em livros",
            "livro com códigos para decifrar",
        ],
        (
            "Por que histórias com códigos secretos e enigmas atraem?",
            "Porque transformam o leitor em investigador. Em vez de assistir à trama de fora, ele participa: junta pistas, testa hipóteses e sente que a descoberta é dele. Enigmas bem construídos misturam desafio (fazem pensar), recompensa (há coerência na solução) e mistério (nem tudo se entrega de uma vez).",
        ),
        [
            ("O que prende em um enigma de ficção", [
                '<p>Um enigma literário funciona quando respeita o leitor. As pistas precisam estar no texto, e não apenas na cabeça do autor; a solução precisa surpreender e, ao mesmo tempo, parecer inevitável depois de encontrada.</p>',
                '<p>Histórias com códigos secretos acrescentam outro prazer: o de decifrar. Letras, números, símbolos e sequências viram um jogo entre autor e leitor, e cada pista encontrada dá a sensação de avanço real.</p>',
            ]),
            ("Tipos de enigma", [
                '<p><strong>Cifras e códigos.</strong> Substituição de letras, números, símbolos ou palavras escondidas em lugares improváveis.</p>',
                '<p><strong>Sequências e padrões.</strong> Números que seguem uma lógica e pedem o próximo termo — como a sequência 13 — 21 — 34 — ? em WolfRealm.</p>',
                '<p><strong>Enigma de lugares.</strong> Uma porta que não existe, uma cidade apagada dos mapas, um prédio com trinta e três portas.</p>',
                '<p><strong>Enigma filosófico.</strong> A pergunta não é “onde está a chave?”, e sim “o que é preciso compreender para a porta se abrir?”.</p>',
            ]),
            ("O enigma de WolfRealm", [
                '<p>Em <a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, o enigma atravessa o romance inteiro. Os <a href="./o-enigma-dos-fragmentos.html">nove fragmentos</a> funcionam como anexos de um arquivo maior: cada um traz uma letra e uma pista; lidos em ordem, formam uma palavra de onze caracteres — a fechadura, não o tesouro.</p>',
                '<p>Os símbolos e os números também jogam: o emblema de três linhas e um círculo, a sequência 13-21-34, a <a href="./porta-34.html">Porta 34</a> que falta num prédio de trinta e três portas. E há uma camada interativa na <a href="../index.html">página inicial</a>, com onze cartas que o leitor pode revelar na ordem que quiser. O guia de resolução, sem spoiler da palavra final, está em <a href="./como-resolver-o-enigma-de-wolfrealm.html">como resolver o enigma de WolfRealm</a>.</p>',
            ]),
            ("Como aproveitar enigmas sem frustração", [
                '<p>Anote as pistas em um caderno ou arquivo. Releia as passagens em que o texto parece desacelerar. Desconfie de soluções complicadas demais: bons enigmas costumam usar lógica simples aplicada a detalhes que passamos batido. E, se travar, procure apenas as pistas — a revelação final é mais saborosa quando é sua.</p>',
                '<p>Se gosta do tema, veja também <a href="./puzzle-dentro-do-livro.html">o puzzle dentro do livro</a>, <a href="./significado-oculto-dos-numeros-12-e-34.html">o significado dos números 12 e 34</a> e <a href="./wolfrealm-misterios-sem-resposta.html">os mistérios que ficam em aberto</a>.</p>',
            ]),
            ("Livros e histórias de enigma", [
                '<p>O gosto por enigmas e códigos aparece no livro de mistério clássico, nas histórias de tesouro, na ficção científica de puzzle e em obras que misturam mitologia e decifração. WolfRealm pertence a essa última família: um livro que pode ser lido como aventura, como mistério e como convite ao leitor para procurar padrões.</p>',
            ]),
        ],
        [
            ("Qual livro tem um enigma com nove fragmentos e onze letras?", "WolfRealm — A Origem, de LUXORION. Os nove fragmentos trazem letras e pistas que formam uma palavra de onze caracteres."),
            ("O enigma de WolfRealm é um código de senha?", "Não. As pistas levam a uma compreensão, não a uma senha. O próprio livro diz que a palavra é a fechadura, não o tesouro."),
            ("Onde começar a decifrar WolfRealm?", "Pelo guia dos nove fragmentos e pela página inicial, que tem o painel interativo de onze cartas."),
            ("Preciso entender tudo na primeira leitura?", "Não. O livro funciona como história completa; o enigma é uma camada extra para quem quiser voltar e investigar."),
        ],
        ["o-enigma-dos-fragmentos", "como-resolver-o-enigma-de-wolfrealm", "porta-34"],
        "A fechadura tem onze letras. O tesouro é a compreensão. Leia <strong>WolfRealm — A Origem</strong> e tente você mesmo.",
    ),
    _A(
        "como-resolver-o-enigma-de-wolfrealm",
        "Como resolver o enigma de WolfRealm: guia passo a passo (sem spoiler da palavra final)",
        "Como resolver o enigma de WolfRealm: guia passo a passo sem spoiler",
        "Guia prático para acompanhar o enigma de WolfRealm — A Origem: como reunir os nove fragmentos, usar a sequência 13-21-34, entender a Porta 34 e quando a compreensão importa mais que a palavra.",
        "enigma",
        [
            "como resolver o enigma de wolfrealm", "enigma de wolfrealm solução",
            "wolfrealm enigma resposta", "enigma dos nove fragmentos",
            "porta 34 wolfrealm enigma", "wolfrealm palavra de 11 letras",
            "puzzle wolfrealm",
        ],
        (
            "Como resolver o enigma de WolfRealm?",
            "O caminho tem quatro passos: reunir os nove fragmentos na ordem certa, registrar as letras e pistas de cada um, interpretar a sequência 13-21-34 junto do número 34 e reconhecer que a Porta 34 representa uma mudança de compreensão, não um lugar. Este guia não entrega a palavra final — ela é a recompensa do leitor.",
        ),
        [
            ("Antes de começar", [
                '<p>O enigma de <a href="../livro.html">WolfRealm — A Origem</a> funciona como uma camada extra. A história é completa sem ele: quem lê pelos 15 capítulos entende o arco de Kael do começo ao fim. O enigma é para quem quer voltar, investigar e encontrar a fechadura.</p>',
                '<p>O aviso mais importante está no próprio livro: <em>“A Palavra não abre a porta; a compreensão abre.”</em> Ou seja: encontrar as letras é metade do caminho. A outra metade é entender o que elas representam.</p>',
            ]),
            ("Passo 1: reunir os nove fragmentos", [
                '<p>São <strong>nove fragmentos</strong>, funcionando como anexos de um arquivo maior. Cada um traz uma letra e uma pista. Eles aparecem ao longo da narrativa, associados a cenas e personagens — não estão todos no mesmo lugar, e a ordem em que aparecem no texto não é necessariamente a ordem de leitura.</p>',
                '<p>Anote em uma folha, para cada fragmento: <strong>o número, a letra e a pista</strong>. A ordem e a função de cada peça estão descritas em <a href="./o-enigma-dos-fragmentos.html">o enigma dos nove fragmentos</a>.</p>',
            ]),
            ("Passo 2: olhar além da palavra", [
                '<p>As letras formam uma palavra de <strong>onze caracteres</strong>. A tentação é tentar adivinhar a palavra. Mas o texto pede duas coisas: <em>“Não procure apenas palavras. Procure padrões.”</em> e <em>“A Palavra não abre a porta; a compreensão abre.”</em></p>',
                '<p>Então, antes de preencher a fechadura, pergunte: o que essa palavra nomeia no universo do livro? Onde ela aparece na trama? Qual é a relação dela com a <a href="./a-fonte.html">Fonte</a>, com o <a href="./o-primeiro-lobo.html">Primeiro Lobo</a> e com o <a href="./reino-dos-lobos.html">Reino dos Lobos</a>? Uma pista útil: símbolos como o emblema de três linhas e um círculo ajudam a lembrar que o enigma tem uma dimensão simbólica, não só literal.</p>',
            ]),
            ("Passo 3: a sequência 13 — 21 — 34 e a Porta 34", [
                '<p>A sequência <strong>13 — 21 — 34 — ?</strong> aparece como pista numérica. Cada termo é a soma dos dois anteriores, o que sugere um padrão. O número <strong>34</strong> liga-se à <a href="./porta-34.html">Porta 34</a>: o prédio tem trinta e três portas, e a instrução dos <a href="./os-observadores.html">Observadores</a> é encontrar a que falta.</p>',
                '<p>Trate o número como <strong>pista de posição e de padrão</strong>, não como senha. E lembre: a Porta 34 não separa lugares — separa compreensões. O desafio não é achar a porta: é chegar até ela entendendo o que se procura.</p>',
            ]),
            ("Passo 4: usar o painel interativo", [
                '<p>Na <a href="../index.html">página inicial de WolfRealm</a> há um painel com <strong>onze cartas</strong>, cada uma ligada a uma letra. Elas podem ser reveladas na ordem que você quiser. Use o painel como caderno de conferência: tente primeiro com lápis e papel; depois confira.</p>',
                '<p>Se quiser entender o lugar do enigma na estrutura da obra, leia <a href="./puzzle-dentro-do-livro.html">o puzzle dentro do livro</a> e <a href="./significado-oculto-dos-numeros-12-e-34.html">o significado dos números 12 e 34</a>.</p>',
            ]),
            ("O que fazer depois de resolver", [
                '<p>Depois de encontrar a palavra e compreender o que ela abre, vale reler o prólogo e o epílogo com a nova chave na mão. Muita coisa muda de sentido. E se quiser conversar com outros leitores, o espaço oficial é o <a href="https://www.reddit.com/r/Wolfrealm/" target="_blank" rel="noopener noreferrer">Reddit r/Wolfrealm</a>.</p>',
                '<p>Para o panorama do universo, consulte a <a href="./wiki-wolfrealm.html">Wiki de WolfRealm</a>; para os pontos que ficam propositalmente em aberto, <a href="./wolfrealm-misterios-sem-resposta.html">os mistérios sem resposta</a>.</p>',
            ]),
        ],
        [
            ("Quantos fragmentos tem o enigma de WolfRealm?", "Nove fragmentos, cada um com uma letra e uma pista."),
            ("Quantas letras tem a palavra do enigma?", "Onze letras. Elas formam a fechadura; a compreensão é o que abre a porta."),
            ("Qual é a sequência 13-21-34?", "Uma pista numérica que leva a pensar em padrão e aponta para o número 34 e a Porta 34."),
            ("Este guia revela a resposta?", "Não. Ele ensina o caminho, mas a palavra final é a recompensa de quem lê e investiga."),
            ("Quer começar?", "Abra WolfRealm — A Origem em realsociety.dev.br/livro.html e leia com um caderno ao lado."),
        ],
        ["o-enigma-dos-fragmentos", "porta-34", "puzzle-dentro-do-livro"],
        "Você tem as pistas. Falta a história. Leia <strong>WolfRealm — A Origem</strong> grátis e resolva o enigma com suas próprias mãos.",
    ),
    # ==================================================================
    # COMPARATIVOS "SE VOCÊ GOSTOU DE X"
    # ==================================================================
    _A(
        "livros-para-quem-gostou-de-1984",
        "Livros para quem gostou de 1984: o que ler depois de Orwell",
        "Livros para quem gostou de 1984: 6 leituras e onde ler grátis",
        "Se você gostou de 1984, de George Orwell, veja o que ler a seguir: obras de distopia e ficção científica sobre memória, linguagem, vigilância e liberdade — inclusive WolfRealm — A Origem, de LUXORION.",
        "comparativos",
        [
            "livros para quem gostou de 1984", "livros parecidos com 1984",
            "o que ler depois de 1984", "livros como 1984 de orwell",
            "distopia parecida com 1984", "1984 george orwell recomendação",
        ],
        (
            "O que ler depois de 1984?",
            "Se você gostou de 1984, procure obras que continuam a pergunta sobre quem controla o passado e o pensamento: Admirável Mundo Novo (prazer e condicionamento), Fahrenheit 451 (censura e telas), O Conto da Aia (corpo e religião) e WolfRealm — A Origem, de LUXORION, sobre o apagamento organizado da memória em uma sociedade de 2147 administrada por inteligências artificiais.",
        ),
        [
            ("O que faz 1984 continuar forte", [
                '<p>Publicado por George Orwell em 1949, <em>1984</em> criou parte do vocabulário com que pensamos autoritarismo: Grande Irmão, duplopensar, Ministério da Verdade, novilíngua. O núcleo do livro é a manipulação da linguagem e da memória: se o passado pode ser reescrito todos os dias, a realidade deixa de ter chão firme.</p>',
                '<p>Quem termina o livro costuma querer mais: outra distopia que faça o mesmo tipo de pergunta, sem cair na cópia.</p>',
            ]),
            ("Cinco leituras depois de 1984", [
                '<p><strong>1. Admirável Mundo Novo</strong>, de Aldous Huxley — o controle pelo prazer, pelo consumo e pelo condicionamento. Se 1984 assusta pelo medo, Huxley assusta pelo conforto. Veja <a href="./livros-para-quem-gostou-de-admiravel-mundo-novo.html">o guia para quem gostou de Admirável Mundo Novo</a>.</p>',
                '<p><strong>2. Fahrenheit 451</strong>, de Ray Bradbury — a censura acontece quando ninguém mais quer ler. Um bom par para pensar em telas. Veja <a href="./livros-para-quem-gostou-de-fahrenheit-451.html">o guia para quem gostou de Fahrenheit 451</a>.</p>',
                '<p><strong>3. O Conto da Aia</strong>, de Margaret Atwood — o controle pelo corpo, pela religião e pela hierarquia, com resistência íntima. Veja <a href="./livros-para-quem-gostou-de-o-conto-da-aia.html">o guia para quem gostou de O Conto da Aia</a>.</p>',
                '<p><strong>4. Nós</strong>, de Yevgueni Zamiátin — o romance distópico russo de 1920 que influenciou Orwell: cidadãos numerados vivem em prédios de vidro até que um deles desperta.</p>',
                '<p><strong>5. WolfRealm — A Origem</strong>, de LUXORION — a distopia de 2147 em que a sociedade funciona bem demais e o controle é o esquecimento organizado de uma pergunta. A leitura é gratuita online.</p>',
            ]),
            ("Onde WolfRealm conversa com 1984", [
                '<p>Os dois livros partem de uma pergunta parecida: o que acontece com uma sociedade quando alguém decide o que pode ser lembrado? Em <em>1984</em>, o Ministério da Verdade reescreve o passado à força; em <a href="../livro.html">WolfRealm — A Origem</a>, os <a href="./quem-sao-os-fundadores.html">Fundadores</a> decidiram há muito tempo o que a humanidade deveria esquecer — e a <a href="./sociedade-dos-adormecidos.html">Sociedade dos Adormecidos</a> cuida para que a decisão continue de pé, sem que ninguém perceba que está de pé.</p>',
                '<p>A diferença de tom é importante. O mundo de WolfRealm não é um pesadelo de vigilância: é confortável, eficiente, administrado por inteligências artificiais. O perigo não é o medo — é a ausência de perguntas. E a resistência não começa com um partido secreto, e sim com um arquivista chamado Kael que desconfia de um registro perfeito demais.</p>',
            ]),
            ("Qual ler primeiro", [
                '<p>Se você quer o clássico mais próximo de Orwell, leia <em>Nós</em> ou <em>Fahrenheit 451</em>. Se prefere um contraponto ao medo de 1984 — o controle pelo conforto — leia <em>Admirável Mundo Novo</em>. Se procura uma distopia em português, contemporânea, com mistério e enigma, comece por <a href="./livros-parecidos-com-wolfrealm.html">WolfRealm — A Origem</a>.</p>',
                '<p>Para o panorama do gênero, veja <a href="./livros-de-distopia-sobre-controle-da-mente.html">livros de distopia sobre controle da mente</a> e <a href="./o-lobo-nas-distopias.html">o lobo nas distopias</a>.</p>',
            ]),
        ],
        [
            ("Qual livro é parecido com 1984?", "Admirável Mundo Novo, Fahrenheit 451, O Conto da Aia, Nós e WolfRealm — A Origem."),
            ("WolfRealm é uma distopia como 1984?", "Ambos tratam de controle e manipulação do passado, mas WolfRealm foca no esquecimento administrado em uma sociedade confortável de 2147, com IA e enigma."),
            ("Onde ler WolfRealm — A Origem grátis?", "Em realsociety.dev.br/livro.html, sem cadastro."),
            ("Quem escreveu WolfRealm?", "LUXORION, pela Realsociety."),
        ],
        ["livros-de-distopia-sobre-controle-da-mente", "livros-para-quem-gostou-de-admiravel-mundo-novo", "livros-parecidos-com-wolfrealm"],
        "Gostou de 1984? Então conheça uma distopia em que o controle é o esquecimento. Leia <strong>WolfRealm — A Origem</strong> grátis.",
    ),
    _A(
        "livros-para-quem-gostou-de-admiravel-mundo-novo",
        "Livros para quem gostou de Admirável Mundo Novo",
        "Livros para quem gostou de Admirável Mundo Novo: o que ler depois",
        "Se você gostou de Admirável Mundo Novo, de Aldous Huxley, veja o que ler a seguir: distopias sobre prazer, condicionamento e conforto, com WolfRealm — A Origem, de LUXORION, e leitura gratuita online.",
        "comparativos",
        [
            "livros para quem gostou de admirável mundo novo",
            "livros parecidos com admirável mundo novo",
            "o que ler depois de admirável mundo novo",
            "distopia controle pelo prazer", "admirável mundo novo recomendação",
        ],
        (
            "O que ler depois de Admirável Mundo Novo?",
            "Quem gostou de Aldous Huxley pode seguir para 1984 (controle pelo medo), Fahrenheit 451 (telas e censura), O Conto da Aia (corpo e hierarquia) e WolfRealm — A Origem, de LUXORION, sobre uma sociedade de 2147 em que o conforto resolveu tudo, menos a pergunta.",
        ),
        [
            ("O que fez Admirável Mundo Novo marcar", [
                '<p>Publicado em 1932, <em>Admirável Mundo Novo</em> imagina uma sociedade em que o controle não vem do chicote, e sim do prazer: bebês são condicionados desde o berço, o consumo é religião, e a droga “soma” apaga a angústia. O resultado é uma civilização feliz — e vazia.</p>',
                '<p>Huxley e Orwell ficaram como os dois lados de uma mesma moeda: um prevê o controle pelo medo, outro pelo conforto. Quem gosta de Huxley costuma se interessar por obras que perguntam o preço da felicidade administrada.</p>',
            ]),
            ("Quatro leituras depois de Huxley", [
                '<p><strong>1. 1984</strong>, de George Orwell — o contraponto pelo medo. Veja <a href="./livros-para-quem-gostou-de-1984.html">o guia para quem gostou de 1984</a>.</p>',
                '<p><strong>2. Fahrenheit 451</strong>, de Ray Bradbury — o conforto das telas e o desinteresse pelos livros. Veja <a href="./livros-para-quem-gostou-de-fahrenheit-451.html">o guia para quem gostou de Fahrenheit 451</a>.</p>',
                '<p><strong>3. O Conto da Aia</strong>, de Margaret Atwood — outro regime de controle, pelo corpo e pela religião. Veja <a href="./livros-para-quem-gostou-de-o-conto-da-aia.html">o guia para quem gostou de O Conto da Aia</a>.</p>',
                '<p><strong>4. WolfRealm — A Origem</strong>, de LUXORION — a distopia de 2147 em que a fome, as doenças e os conflitos foram resolvidos. O conforto é total; o que se perdeu foi a pergunta.</p>',
            ]),
            ("Onde WolfRealm conversa com Huxley", [
                '<p><a href="../livro.html">WolfRealm — A Origem</a> se passa na Megacidade Atlântica Sul, em 2147, na Era da Resposta. A ciência administra a vida, as inteligências artificiais cuidam das cidades, a longevidade passou dos cento e cinquenta anos. Ninguém passa fome nem precisa perguntar nada. Como em <em>Admirável Mundo Novo</em>, o problema não é o sofrimento — é o conforto que anestesia.</p>',
                '<p>Mas o livro de LUXORION dá um passo diferente: o que foi cortado da sociedade não é só a dor, é a pergunta. Os <a href="./quem-sao-os-fundadores.html">Fundadores</a> decidiram o que a humanidade deveria esquecer, e a cidade de <a href="./nexus-0-a-cidade-que-nunca-existiu.html">NEXUS-0</a> foi removida dos registros. Quando Kael encontra o arquivo WOLFREALM_0001, é como se uma parte adormecida despertasse — e o controle ruiu por dentro, no lugar de sempre: numa pergunta.</p>',
            ]),
            ("Qual ler primeiro", [
                '<p>Para quem quer mais distopia clássica, alterne <em>1984</em> e <em>Fahrenheit 451</em>. Para uma versão brasileira de distopia com mistério, enigma e mitologia, comece por WolfRealm. Para entender o debate, veja <a href="./livros-de-distopia-sobre-controle-da-mente.html">distopias sobre controle da mente</a> e <a href="./ficcao-cientifica-filosofica-para-ler-online.html">ficção científica filosófica para ler online</a>.</p>',
            ]),
        ],
        [
            ("Qual livro é parecido com Admirável Mundo Novo?", "1984, Fahrenheit 451, O Conto da Aia e WolfRealm — A Origem."),
            ("WolfRealm tem o mesmo tema de Huxley?", "Sim, em parte: uma sociedade confortável e controlada. No caso de WolfRealm, o controle é o esquecimento organizado de uma pergunta."),
            ("Onde ler WolfRealm grátis?", "Em realsociety.dev.br/livro.html, sem cadastro."),
            ("Qual o autor de WolfRealm?", "LUXORION."),
        ],
        ["livros-de-distopia-sobre-controle-da-mente", "livros-para-quem-gostou-de-1984", "livros-parecidos-com-wolfrealm"],
        "Um mundo perfeito também pode ser uma prisão. Conheça <strong>WolfRealm — A Origem</strong> e leia grátis.",
    ),
    _A(
        "livros-para-quem-gostou-de-fahrenheit-451",
        "Livros para quem gostou de Fahrenheit 451",
        "Livros para quem gostou de Fahrenheit 451: o que ler depois",
        "Se você gostou de Fahrenheit 451, de Ray Bradbury, veja o que ler a seguir: distopias sobre livros, memória, telas e censura — com WolfRealm — A Origem, de LUXORION, e leitura gratuita online.",
        "comparativos",
        [
            "livros para quem gostou de fahrenheit 451",
            "livros parecidos com fahrenheit 451",
            "o que ler depois de fahrenheit 451",
            "livros sobre censura distopia", "fahrenheit 451 recomendação",
        ],
        (
            "O que ler depois de Fahrenheit 451?",
            "Quem gostou de Ray Bradbury pode seguir para 1984 (vigilância e linguagem), Admirável Mundo Novo (conforto e condicionamento), O Conto da Aia (controle do corpo) e WolfRealm — A Origem, de LUXORION, em que uma sociedade de 2147 apagou dos registros uma pergunta inteira.",
        ),
        [
            ("O que faz Fahrenheit 451 especial", [
                '<p>Publicado em 1953, <em>Fahrenheit 451</em> imagina uma sociedade em que os bombeiros queimam livros. Mas Bradbury é sutil: a censura não vem apenas do Estado. As pessoas pararam de ler porque as telas falam mais alto, porque os livros incomodam, porque a pressa venceu a atenção.</p>',
                '<p>O livro é uma defesa apaixonada da leitura lenta e da memória. Quem termina costuma procurar histórias que tratem do direito de saber e de lembrar.</p>',
            ]),
            ("Três leituras depois de Bradbury", [
                '<p><strong>1. 1984</strong>, de George Orwell — a versão dura da censura: linguagem empobrecida e passado reescrito. Veja <a href="./livros-para-quem-gostou-de-1984.html">o guia para quem gostou de 1984</a>.</p>',
                '<p><strong>2. Admirável Mundo Novo</strong>, de Aldous Huxley — o controle pelo prazer e pelo entretenimento. Veja <a href="./livros-para-quem-gostou-de-admiravel-mundo-novo.html">o guia para quem gostou de Admirável Mundo Novo</a>.</p>',
                '<p><strong>3. WolfRealm — A Origem</strong>, de LUXORION — em 2147, a humanidade não queimou os livros: deixou de perguntar. Um arquivista encontra um arquivo sem origem e descobre que uma pergunta foi apagada dos registros.</p>',
            ]),
            ("Onde WolfRealm conversa com Bradbury", [
                '<p>Em <a href="../livro.html">WolfRealm — A Origem</a>, o fogo que apaga não é físico. O apagamento é administrativo: os <a href="./quem-sao-os-fundadores.html">Fundadores</a> decidiram o que a humanidade deveria esquecer, a <a href="./sociedade-dos-adormecidos.html">Sociedade dos Adormecidos</a> mantém o esquecimento em operação e <a href="./nexus-0-a-cidade-que-nunca-existiu.html">NEXUS-0</a> é uma cidade inteira removida dos registros oficiais.</p>',
                '<p>O protagonista, Kael, é arquivista — um parente distante dos leitores de Bradbury. Ele não é rebelde com discurso pronto: é alguém treinado para notar inconsistências, que desconfia de um documento perfeito demais. O livro soma uma camada de mistério e enigma: os nove fragmentos, a Porta 34, a palavra de onze letras.</p>',
            ]),
            ("O enigma como convite à releitura", [
                '<p>Depois de terminar, o leitor atento percebe que o enigma de WolfRealm não é um teste de esperteza: é uma forma de fazer com que a releitura seja diferente da primeira leitura. Trechos que pareciam descrição viram pista; frases que pareciam filosofia viram aviso. É o mesmo efeito de um bom quebra-cabeça literário: a segunda passada revela a intenção do autor.</p>',
                '<p>Se gostar desse tipo de jogo, veja <a href="./o-enigma-dos-fragmentos.html">o enigma dos nove fragmentos</a> e <a href="./puzzle-dentro-do-livro.html">o puzzle dentro do livro</a>.</p>',
            ]),
            ("Qual ler primeiro", [
                '<p>Se você quer a linha clássica da distopia, leia <em>1984</em> ou <em>Admirável Mundo Novo</em>. Se quer uma obra em português, contemporânea, que trate de memória e leitura, comece por <a href="./livros-parecidos-com-wolfrealm.html">WolfRealm — A Origem</a>. Para mais opções, veja <a href="./livros-de-distopia-sobre-controle-da-mente.html">distopias sobre controle da mente</a> e <a href="./o-que-e-apagamento-historico.html">o que é apagamento histórico</a>.</p>',
            ]),
        ],
        [
            ("Qual livro é parecido com Fahrenheit 451?", "1984, Admirável Mundo Novo e WolfRealm — A Origem."),
            ("WolfRealm fala de livros e censura?", "Sim, de outro modo: o apagamento é feito em registros e arquivos, dentro de uma sociedade que parou de perguntar."),
            ("Onde ler WolfRealm grátis?", "Em realsociety.dev.br/livro.html, sem cadastro."),
            ("Quem escreveu WolfRealm?", "LUXORION, pela Realsociety."),
        ],
        ["livros-de-distopia-sobre-controle-da-mente", "livros-para-quem-gostou-de-1984", "o-que-e-apagamento-historico"],
        "Uma pergunta apagada ainda pode voltar. Leia <strong>WolfRealm — A Origem</strong> grátis e descubra que pergunta é essa.",
    ),
    _A(
        "livros-para-quem-gostou-de-o-conto-da-aia",
        "Livros para quem gostou de O Conto da Aia",
        "Livros para quem gostou de O Conto da Aia: o que ler depois",
        "Se você gostou de O Conto da Aia, de Margaret Atwood, veja o que ler a seguir: distopias sobre poder, corpo, resistência e memória — com WolfRealm — A Origem, de LUXORION, e leitura gratuita.",
        "comparativos",
        [
            "livros para quem gostou de o conto da aia",
            "livros parecidos com o conto da aia",
            "o que ler depois de o conto da aia",
            "distopia resistência feminina", "conto da aia recomendação",
        ],
        (
            "O que ler depois de O Conto da Aia?",
            "Quem gostou de Margaret Atwood pode seguir para 1984, Admirável Mundo Novo, Fahrenheit 451 e WolfRealm — A Origem, de LUXORION. WolfRealm troca o controle do corpo pelo controle da memória: uma sociedade de 2147 em que uma pergunta foi apagada dos registros.",
        ),
        [
            ("O que faz O Conto da Aia impactar", [
                '<p>Publicado em 1985, <em>O Conto da Aia</em> imagina Gilead, uma teocracia que transforma as mulheres em propriedade do Estado. O terror do livro é íntimo: o corpo, o nome, a roupa, a fala e até a lembrança passam a ser controlados. Margaret Atwood constrói a distopia sem inventar nada de fora do mundo: tudo já aconteceu em algum lugar, em alguma época.</p>',
                '<p>Quem termina costuma procurar duas coisas: mais distopia clássica e histórias de resistência íntima, em que uma pessoa comum tenta preservar um espaço de liberdade.</p>',
            ]),
            ("Três leituras depois de Atwood", [
                '<p><strong>1. 1984</strong>, de George Orwell — a distopia da vigilância e da linguagem. Veja <a href="./livros-para-quem-gostou-de-1984.html">o guia para quem gostou de 1984</a>.</p>',
                '<p><strong>2. Admirável Mundo Novo</strong>, de Aldous Huxley — o controle pelo prazer. Veja <a href="./livros-para-quem-gostou-de-admiravel-mundo-novo.html">o guia para quem gostou de Admirável Mundo Novo</a>.</p>',
                '<p><strong>3. WolfRealm — A Origem</strong>, de LUXORION — em 2147, a humanidade vive em conforto e não faz mais perguntas. O controle não é religioso nem militar: é o esquecimento organizado da memória.</p>',
            ]),
            ("Onde WolfRealm conversa com Atwood", [
                '<p>Em <a href="../livro.html">WolfRealm — A Origem</a>, a resistência também é íntima e silenciosa. Kael, um arquivista de dezessete anos, não lidera exércitos nem partidos: ele lê registros, anota discrepâncias e faz perguntas em um mundo que combinou não fazê-las.</p>',
                '<p>O poder em WolfRealm não toma o corpo, toma a memória: os <a href="./quem-sao-os-fundadores.html">Fundadores</a> decidiram o que a humanidade deveria esquecer, e a <a href="./sociedade-dos-adormecidos.html">Sociedade dos Adormecidos</a> mantém essa decisão em funcionamento. O livro também reserva personagens femininas de peso, como a Mulher da Sociedade Real, guardiã de uma biblioteca que protege a humanidade de si mesma.</p>',
            ]),
            ("Uma diferença de foco importante", [
                '<p>Enquanto <em>O Conto da Aia</em> examina como o poder se escreve no corpo, em WolfRealm o poder se escreve no arquivo. Nos dois casos, o que está em jogo é o direito de narrar a própria vida: em Gilead, as mulheres não podem dizer seu nome; em 2147, a humanidade não lembra a pergunta que foi retirada dos registros.</p>',
                '<p>O ponto de contato mais forte é a resistência cotidiana: guardar uma memória, um nome, um pequeno registro. A diferença é que, em WolfRealm, a memória guardada é uma pergunta.</p>',
            ]),
            ("Qual ler primeiro", [
                '<p>Para mais distopia clássica, leia <em>1984</em> e <em>Admirável Mundo Novo</em>. Para uma distopia em português com mistério, mitologia e enigma, comece por <a href="./livros-parecidos-com-wolfrealm.html">WolfRealm — A Origem</a>. Para o panorama, veja <a href="./livros-de-distopia-sobre-controle-da-mente.html">distopias sobre controle da mente</a> e <a href="./o-que-e-memoria-coletiva-e-como-e-manipulada.html">memória coletiva</a>.</p>',
            ]),
        ],
        [
            ("Qual livro é parecido com O Conto da Aia?", "1984, Admirável Mundo Novo, Fahrenheit 451 e WolfRealm — A Origem."),
            ("WolfRealm fala de resistência?", "Sim. O protagonista, Kael, resiste ao esquecimento fazendo perguntas e lendo arquivos que ninguém mais quer ler."),
            ("Onde ler WolfRealm grátis?", "Em realsociety.dev.br/livro.html, sem cadastro."),
            ("Quem escreveu WolfRealm?", "LUXORION, pela Realsociety."),
        ],
        ["livros-de-distopia-sobre-controle-da-mente", "livros-para-quem-gostou-de-1984", "livros-parecidos-com-wolfrealm"],
        "O controle pode ser de corpo ou de memória. Conheça <strong>WolfRealm — A Origem</strong> e leia grátis.",
    ),
    # ------------------------------------------------------------------
    # Fantasia: reinos divididos e panteões
    # ------------------------------------------------------------------
    _A(
        "historias-sobre-reinos-divididos-e-panteoes",
        "Histórias sobre reinos divididos e panteões: guia de fantasia épica",
        "Reinos divididos e panteões: histórias de fantasia épica e WolfRealm",
        "Por que histórias sobre reinos divididos e panteões fascinam, quais elementos elas usam e como WolfRealm — A Origem cria as Doze Coroas, a Grande Separação e um décimo terceiro trono vazio.",
        "genero",
        [
            "histórias sobre reinos divididos e panteões",
            "reinos divididos fantasia", "panteões na fantasia",
            "livros de fantasia com reinos", "primeira lei da magia fantasia",
            "falecido rei trono vazio",
        ],
        (
            "O que são histórias sobre reinos divididos e panteões?",
            "São histórias de fantasia em que o mundo é organizado por reinos separados e por forças divinas que disputam influência. O enredo costuma surgir da tensão entre esses poderes: alianças, guerras, profecias e um trono vazio.",
        ),
        [
            ("Por que panteões funcionam na fantasia", [
                '<p>Um panteão dá ao mundo uma estrutura de sentido: cada reino tem um deus ou princípio, cada princípio tem um símbolo e um território. Isso ajuda o leitor a se orientar e cria conflito natural — deuses que discordam, reinos que herdam suas disputas.</p>',
                '<p>Além disso, panteões permitem que a história trate de ideias abstratas sem sermão: um deus da guerra, um deus do tempo, um deus do vazio.</p>',
            ]),
            ("Reinos divididos: o que eles dizem", [
                '<p>A divisão de um reino é uma imagem política e psicológica: algo que era inteiro foi partido. Em muitas histórias, a trama gira em torno de uma <strong>Grande Separação</strong> — um evento antigo que despedaçou o mundo e cujas consequências ainda governam o presente.</p>',
                '<p>O trono vazio é o outro grande motivo: a ausência de um governante legítimo gera disputa, profecias e um espaço em que o leitor imagina o que faria se fosse rei.</p>',
            ]),
            ("Como WolfRealm faz isso", [
                '<p>Em <a href="../livro.html">WolfRealm — A Origem</a>, de LUXORION, os <a href="./os-doze-reinos.html">Doze Reinos</a> são princípios com trono, não nações com fronteiras. Seis coroas primordiais — Luxorion, Umbraeon, Noxevar, Pyraxis, Astralion, Vyridan — e seis coroas de caçadores — Solaris Fang, Void Howler, Forest Queen, Neon Clash, Terra Fang, Celestial Howler — foram separadas pela <a href="./a-grande-separacao.html">Grande Separação</a>.</p>',
                '<p>E existe um <strong>décimo terceiro trono</strong>, Aetherion, o Reino da Consciência Viva, ausente dos registros. O trono está vazio. O enigma dos <a href="./o-enigma-dos-fragmentos.html">nove fragmentos</a> e a <a href="./porta-34.html">Porta 34</a> levam o leitor a perguntar quem ou o que ocuparia esse lugar.</p>',
            ]),
            ("Como escolher fantasia com panteão próprio", [
                '<p>Prefira histórias em que as forças divinas têm consequências reais na trama e regras estáveis. Verifique se os reinos têm identidade própria (símbolo, princípio, relação com os demais) e se o conflito não se resolve apenas com uma batalha final.</p>',
                '<p>Veja também <a href="./as-doze-coroas.html">as Doze Coroas</a>, <a href="./wolfrealm-simbolos-e-significados.html">símbolos de WolfRealm</a> e <a href="./livros-de-fantasia-sombria-com-mitologia-propria.html">fantasia sombria com mitologia própria</a>.</p>',
            ]),
            ("O que o leitor pode tirar disso", [
                '<p>Histórias de reinos divididos costumam deixar uma pergunta política: como conviver com forças que não se combinam? Em WolfRealm, os Doze Reinos não são nações em guerra, e sim princípios que só funcionam juntos — a luz e o abismo, o tempo e a chama, a tecnologia e a floresta. O décimo terceiro trono, Aetherion, vazio, funciona como lembrete de que nenhum conjunto fechado explica tudo.</p>',
                '<p>Quem procura panteões e reinos em versão sombria, com enigma e mistério, encontra aqui um ponto de partida. Veja também <a href="./o-enigma-dos-fragmentos.html">o enigma dos fragmentos</a> e <a href="./reino-dos-lobos.html">o Reino dos Lobos</a>.</p>',
            ]),
            ("Onde ler WolfRealm", [
                '<p><a href="../livro.html">WolfRealm — A Origem</a> está completo e gratuito no navegador. Se preferir conhecer o universo antes, comece pela <a href="./wiki-wolfrealm.html">Wiki de WolfRealm</a>.</p>',
            ]),
        ],
        [
            ("Quantos reinos tem WolfRealm?", "Doze reinos oficiais, as Doze Coroas, mais o décimo terceiro trono vazio, Aetherion."),
            ("O que é a Grande Separação?", "O evento que dividiu as seis coroas primordiais e as seis coroas de caçadores em WolfRealm."),
            ("O trono de Aetherion está vago?", "Sim. Aetherion é o reino da Consciência Viva, ausente dos registros, com trono vazio."),
            ("Onde ler WolfRealm?", "Grátis em realsociety.dev.br/livro.html."),
        ],
        ["os-doze-reinos", "as-doze-coroas", "a-grande-separacao"],
        "Doze coroas, uma separação antiga e um trono vazio. Entre em <strong>WolfRealm — A Origem</strong> e leia grátis.",
    ),
]
