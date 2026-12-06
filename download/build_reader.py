import fitz, re, html, json
from collections import Counter
from pathlib import Path

PDF = 'livro_final.pdf'
OUT = Path('/root/livro_site/site/livro.html')

# ---------- extract lines in reading order ----------
doc = fitz.open(PDF)
pages = {}
for i, page in enumerate(doc):
    lines = []
    for b in page.get_text('blocks', sort=True):
        raw = b[4]
        for line in raw.splitlines():
            line = line.strip()
            if line:
                lines.append(line)
    pages[i + 1] = lines

# ---------- cleaning ----------
def clean(s: str) -> str:
    # Sentinel outside the control-character range so it survives cleanup.
    s = s.replace('\u00a0', '\ue000')
    s = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f]', '', s)
    s = s.replace('§ ncia', 'ência')
    s = s.replace('voc§', 'você')
    s = s.replace('§', 'é')
    s = re.sub(r'¦\s*', 'ê', s)
    s = re.sub(r'ª\s*', 'í', s)
    s = re.sub(r'¤\s*', 'ç', s)
    s = re.sub(r'²\s*', 'õ', s)
    s = re.sub(r'¼\s*', 'ú', s)
    s = re.sub(r'\ue000\s*', 'ã', s)
    s = s.replace('\x9e', 'á').replace('\x9d', 'í')
    s = s.replace('9erdade', 'Verdade')
    s = s.replace('ȃ', '—')
    # A standalone ê is always the verb "é" in this text.
    s = re.sub(r'(?<!\w)ê(?!\w)', 'é', s)
    s = re.sub(r'\bs°\s+', 'só ', s)
    s = re.sub(r'°\s*', 'ó', s)
    s = s.replace("' everia", 'Deveria')
    s = re.sub(r'\s+([.,;:!?])', r'\1', s)
    # OCR substitutions for O at the start of words.
    s = re.sub(r'(?<![A-Za-zÀ-ÿ0-9])2(?=[A-Za-zÀ-ÿ])', 'O', s)
    s = re.sub(r'(?<![A-Za-zÀ-ÿ0-9])2\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ])', 'O ', s)
    s = s.replace('2 Projeto', 'O Projeto').replace('2 Livro', 'O Livro').replace('2 Chamado', 'O Chamado')
    s = s.replace(':olfRealm', 'WolfRealm').replace(': olfRealm', 'WolfRealm')
    s = re.sub(r'(?<![A-Za-zÀ-ÿ])olfRealm', 'WolfRealm', s)
    # Split camelCase joins, but protect the brand name.
    s = s.replace('WolfRealm', '\ue001')
    s = re.sub(r'([a-záéíóúâêôãõç])([A-ZÁÉÍÓÚÂÊÔÃÕÇ])', r'\1 \2', s)
    s = s.replace('\ue001', 'WolfRealm')
    s = s.replace('Wolf Realm', 'WolfRealm')
    s = re.sub(r'\s+', ' ', s).strip()
    return s

# ---------- split merged lowercase tokens with DP ----------
def build_vocab(texts):
    toks = re.findall(r"[A-Za-zÀ-ÿ]+", ' '.join(texts).lower())
    vocab = Counter(t for t in toks if 1 <= len(t) <= 18)
    common = '''a o e é de da do das dos que não em um uma para com por se no na nos nas
    ao aos à às como mais mas seu sua seus suas ele ela eles elas você eu nós
    era foi ser estar está estão tinha tinha havia tem têm pode podem como onde
    quando quem qual quais porque porém então também já ainda muito pouco todo toda
    todos todas isso isto aquilo esse essa este esta aquele aquela eu ele nós
    kael lobo reino palavra fragmento consciência unidade fonte porta mundo
    primeiro primeira grande grande cidade tempo vida luz escuridão'''.split()
    for w in common:
        vocab[w] += 50
    return vocab

def segment_word(word, vocab):
    low = word.lower()
    if low in vocab or len(low) < 8:
        return word
    n = len(low)
    best = [(-1e18, None)] * (n + 1)
    best[0] = (0.0, None)
    for i in range(n):
        if best[i][0] < -1e17:
            continue
        for j in range(i + 1, n + 1):
            part = low[i:j]
            if len(part) > 18 or part not in vocab:
                continue
            # prefer fewer, longer known words, but allow single common letters
            score = best[i][0] + 2.0 * len(part) + (vocab[part] ** 0.35)
            if score > best[j][0]:
                best[j] = (score, (i, part))
    if best[n][1] is None:
        return word
    parts = []
    j = n
    while j > 0:
        i, part = best[j][1]
        parts.append(part)
        j = i
    parts.reverse()
    if len(parts) < 2:
        return word
    # map back to original substrings to preserve case
    out = []
    pos = 0
    for p in parts:
        out.append(word[pos:pos + len(p)])
        pos += len(p)
    return ' '.join(out)

def segment_text(text, vocab):
    def repl(m):
        w = m.group(0)
        return segment_word(w, vocab)
    return re.sub(r"[A-Za-zÀ-ÿ]{8,}", repl, text)

# Build vocabulary from cleaned lines
all_lines = []
for p in range(1, len(doc) + 1):
    for line in pages.get(p, []):
        c = clean(line)
        if c:
            all_lines.append(c)
vocab = build_vocab(all_lines)

# explicit fixes after segmentation for common merged phrases
FIXES = {
    'umadasmaiorescidadesdo': 'uma das maiores cidades do',
    'seguravaofragmentonegroentreosdedos': 'segurava o fragmento negro entre os dedos',
    'rodapédapáginahaviaumasequênciaestranha': 'rodapé da página havia uma sequência estranha',
    'encontrouumúltimosímbologravadonaportasecreta': 'encontrou um último símbolo gravado na porta secreta',
    'umaúltimavisãosurgiudiante': 'uma última visão surgiu diante',
    'doisdiasseguintespesquisandoobsessivamente': 'dois dias seguintes pesquisando obsessivamente',
    'florestacomeçouaseromper': 'floresta começou a se romper',
    'salacomeçouaseiluminar': 'sala começou a se iluminar',
    'domapacomeçouapulsarintensamente': 'o mapa começou a pulsar intensamente',
    'PrimeiroLoboapareceunovamente': 'Primeiro Lobo apareceu novamente',
    'Kaelnãoconseguiu': 'Kael não conseguiu',
    'Kaelvoltouasonhar': 'Kael voltou a sonhar',
    'paracasaimediatamente': 'para casa imediatamente',
    'permaneceuimóvel': 'permaneceu imóvel',
    'oceanoinfinitorugia': 'oceano infinito rugia',
    'minutosemsilêncio': 'minuto em silêncio',
    'finalmenteergueu': 'finalmente ergueu',
    'seporcompleto': 'se por completo',
    'começouadesaparecer': 'começou a desaparecer',
    'umnovofragmento': 'um novo fragmento',
    'mapadesapareceu': 'mapa desapareceu',
    'revelouumaúltimamensagem': 'revelou uma última mensagem',
    'pelosregistros': 'pelos registros',
    'selentamente': 'se lentamente',
    'dormirnaquela': 'dormir naquela',
    'decidiuprocurar': 'decidiu procurar',
    'percebeualgogravado': 'percebeu algo gravado',
    'voltouaoarquivoWOLFREALM': 'voltou ao arquivo WOLFREALM',
    'impossívelaconteceu': 'impossível aconteceu',
    'Naquelanoite': 'Naquela noite',
    'nãosonhou': 'não sonhou',
    'haviaumenormediagrama': 'havia um enorme diagrama',
    'dooutroladoosurpreendeu': 'do outro lado o surpreendeu',
    'algoextraordinárioaconteceu': 'algo extraordinário aconteceu',
    'dianteda': 'diante da',
    'abiblioteca': 'a biblioteca',
    'achuva': 'a chuva',
    'afloresta': 'a floresta',
}
def final_clean(line):
    c = clean(line)
    for k, v in FIXES.items():
        c = c.replace(k, v)
    c = segment_text(c, vocab)
    # repeat explicit fixes after segmentation
    for k, v in FIXES.items():
        c = c.replace(k, v)
    c = re.sub(r'\s+', ' ', c).strip()
    return c

# ---------- chapter structure ----------
CHAPTERS = [
    dict(id='prologo', kicker='Prólogo', title='O Chamado do Reino dos Lobos', start=3, end=8,
         epigraph='Se você está lendo estas palavras, significa que já atravessou a primeira porta.'),
    dict(id='cap-01', kicker='Capítulo I', title='O Último Dia da Humanidade', start=9, end=21,
         epigraph='A humanidade acreditava ter resolvido todos os seus problemas. Foi exatamente nesse momento que os verdadeiros problemas começaram.'),
    dict(id='cap-02', kicker='Capítulo II', title='O Despertar do Primeiro Lobo', start=22, end=36,
         epigraph='O primeiro fragmento não era um objeto. Era um chamado.'),
    dict(id='cap-03', kicker='Capítulo III', title='A Sociedade dos Adormecidos', start=38, end=47,
         epigraph='A pergunta correta não era o que o fragmento significava — mas por que ele escolheu você.', fragment=('C', 1)),
    dict(id='cap-04', kicker='Capítulo IV', title='A Cidade que Nunca Existiu', start=48, end=60,
         epigraph='Toda informação daquele século possuía rastreabilidade absoluta. Menos aquela cidade.', fragment=('O', 2)),
    dict(id='cap-05', kicker='Capítulo V', title='Os Observadores', start=61, end=73,
         epigraph='Nós não observamos você. Nós observamos através de você.', fragment=('N', 3)),
    dict(id='cap-06', kicker='Capítulo VI', title='O Mapa das Consciências', start=74, end=87,
         epigraph='Nada existe sozinho. Tudo existe porque está conectado.', fragment=('S', 4)),
    dict(id='cap-07', kicker='Capítulo VII', title='A Sociedade dos Fundadores', start=88, end=103,
         epigraph='A realidade não é uma coisa. É uma relação.'),
    dict(id='cap-08', kicker='Capítulo VIII', title='Os Guardiões da Estrutura', start=104, end=117,
         epigraph='O que acontece quando uma consciência pergunta quem a observa?', fragment=('I', 5),
         question='Se tudo está conectado, onde termina o indivíduo e começa o todo?'),
    dict(id='cap-09', kicker='Capítulo IX', title='A Sociedade Real', start=118, end=136,
         epigraph='Conhecimento sem maturidade destruiu civilizações inteiras.', fragment=('Ê', 6),
         question='Se compreender a realidade exige unidade, por que os seres humanos insistem em se enxergar separados?'),
    dict(id='cap-10', kicker='Capítulo X', title='O Livro da Unidade', start=137, end=154,
         epigraph='O verdadeiro teste não é encontrar a Palavra. É compreender seu significado.', fragment=('N', 7),
         question='Se a verdade muda quem a encontra, ainda somos a mesma pessoa depois de descobri-la?'),
    dict(id='cap-11', kicker='Capítulo XI', title='As Doze Coroas de WolfRealm', start=155, end=171,
         epigraph='Doze coroas. Doze forças. Uma separação.',
         question='Se uma lenda aparece em civilizações separadas por oceanos e séculos, ela nasceu da imaginação... ou da memória?'),
    dict(id='cap-12', kicker='Capítulo XII', title='A Oitava Letra e o Retorno dos Reis', start=172, end=186,
         epigraph='Quando a oitava letra despertar, os reis retornarão.', fragment=('C', 8),
         question='Se todas as coisas surgem da mesma Fonte, a separação é real... ou apenas uma ilusão?'),
    dict(id='cap-13', kicker='Capítulo XIII', title='A Fonte e o Primeiro Lobo', start=187, end=204,
         epigraph='Antes das estrelas, antes do tempo, a Fonte fez a primeira pergunta.',
         question='Se o universo está tentando compreender a si mesmo através de nós, qual é o papel de cada indivíduo nessa busca infinita?'),
    dict(id='cap-14', kicker='Capítulo XIV', title='Os Devoradores e a Última Letra', start=205, end=219,
         epigraph='O que nasce quando a consciência deixa de criar e passa apenas a consumir?', fragment=('I', 9),
         question='Se a verdade fosse revelada hoje, a humanidade estaria preparada para usá-la com sabedoria?'),
    dict(id='cap-15', kicker='Capítulo XV', title='A Última Letra e o Reino Esquecido', start=220, end=232,
         epigraph='A Última Porta não separa lugares. Ela separa compreensões.', fragment=('A', 10)),
    dict(id='epilogo', kicker='Epílogo', title='A Última Pergunta dos Fundadores', start=234, end=234,
         epigraph='Se a jornada para compreender o universo nunca termina... será que o prêmio sempre foi a própria busca?'),
]

HEADING_SKIP = re.compile(r'^(Capítulo\s+[IVXLCDM]+|Prólogo|Epílogo|Fim do Capítulo|Fim da Primeira Parte|Fim da Parte|Registro do Enigma|Solução do Enigma|Pergunta do Capítulo|Última Pergunta)', re.I)

def is_heading(line):
    if len(line) < 3 or len(line) > 75:
        return False
    if line.startswith('—') or re.search(r'[.!?…:;,"”’)]$', line):
        return False
    if HEADING_SKIP.match(line):
        return False
    if re.fullmatch(r'[A-ZÀ-Ý](\s*[—\-·]?\s*[A-ZÀ-Ý])+', line):
        return False
    if re.fullmatch(r'[\d\s—\-–]+', line):
        return False
    if len(line) <= 2:
        return False
    if line.isupper():
        return True
    words = line.split()
    if len(words) < 2 or len(words) > 8:
        return False
    small = {'de','da','do','das','dos','e','a','o','as','os','em','para','com','por','que','um','uma','ao','à'}
    cap = sum(1 for w in words if (w[:1].isupper() or w.lower() in small))
    return cap >= len(words) - 1

def is_letter_sequence(line):
    return bool(re.fullmatch(r'(?:[A-ZÀ-Ý]\s*[—\-·]?\s*)+', line))

def merge_lines(lines):
    out = []
    buf = []
    def flush():
        nonlocal buf
        if buf:
            text = ' '.join(buf).strip()
            if text:
                out.append(('p', text))
            buf = []
    for line in lines:
        if not line:
            continue
        if is_letter_sequence(line) or re.fullmatch(r'[\d\s—\-–?]+', line):
            flush()
            out.append(('p', line))
            continue
        if is_heading(line):
            flush()
            out.append(('h3', line))
            continue
        if not buf:
            buf = [line]
        else:
            prev = buf[-1]
            # Join wrapped lines and lowercase continuations; keep short dialogue/sentences separate.
            join = False
            if not re.search(r'[.!?…:;,”"’)]$', prev):
                join = True
            if re.match(r'^[a-záéíóúâêôãõç]', line):
                join = True
            if len(prev) <= 2:
                join = False
            if prev.startswith('—') and re.search(r'[.!?…]$', prev):
                join = False
            if join:
                buf.append(line)
            else:
                flush()
                buf = [line]
    flush()
    return out

def page_lines(p):
    out = []
    registry = False
    pergunta = False
    for raw in pages.get(p, []):
        c = final_clean(raw)
        if not c:
            continue
        if re.fullmatch(r'\d{1,3}', c):
            continue
        if c.startswith('Registro do Enigma'):
            registry = True
            continue
        if registry:
            continue
        if c.startswith('Pergunta do Capítulo'):
            pergunta = True
            continue
        if pergunta:
            continue
        if c.startswith('Solução do Enigma'):
            continue
        if c.startswith('Fim do Capítulo') or c.startswith('Fim da Primeira Parte') or c.startswith('Fim da Parte'):
            continue
        if re.match(r'^Capítulo\s+[IVXLCDM]+\s*—', c):
            continue
        if HEADING_SKIP.match(c) and '—' in c:
            continue
        out.append(c)
    return out

def chapter_body(ch):
    lines = []
    for p in range(ch['start'], ch['end'] + 1):
        lines.extend(page_lines(p))
    # drop repeated title lines and front matter noise
    cleaned = []
    for line in lines:
        if line == ch['title'] or line == f"{ch['kicker']} — {ch['title']}":
            continue
        if line.startswith('Capítulo ') and '—' in line:
            continue
        if line in ('WolfRealm Universo. Todos os direitos reservados.',):
            continue
        cleaned.append(line)
    return merge_lines(cleaned)

def p_html(text, cls=None):
    attr = f' class="{cls}"' if cls else ''
    return f'<p{attr}>{html.escape(text)}</p>'

def body_html(ch):
    chunks = []
    for kind, text in chapter_body(ch):
        if kind == 'h3':
            chunks.append(f'<h3 class="chapter-sub">{html.escape(text)}</h3>')
        else:
            cls = 'dialogue' if text.startswith('—') else None
            chunks.append(p_html(text, cls))
    if ch.get('fragment'):
        letter, num = ch['fragment']
        chunks.append(f'''<div class="fragment-card" data-reveal>
  <div class="fragment-glyph" aria-hidden="true">{html.escape(letter)}</div>
  <div>
    <span class="mono">Fragmento {num:02d} · Letra revelada</span>
    <p>A superfície do fragmento se reorganiza. Uma nova letra se grava na pedra: <code>{html.escape(letter)}</code>.</p>
  </div>
</div>''')
    if ch.get('question'):
        chunks.append(f'<blockquote class="chapter-question"><span class="mono">Pergunta do capítulo</span><br>{html.escape(ch["question"])}</blockquote>')
    return '\n'.join(chunks)

def toc_html():
    links = []
    for ch in CHAPTERS:
        label = ch['kicker']
        links.append(f'<li><a href="#{ch["id"]}"><span>{html.escape(label)}</span>{html.escape(ch["title"])}</a></li>')
    return '\n'.join(links)

def chapters_html():
    out = []
    for idx, ch in enumerate(CHAPTERS):
        prev_ch = CHAPTERS[idx - 1] if idx > 0 else None
        next_ch = CHAPTERS[idx + 1] if idx + 1 < len(CHAPTERS) else None
        nav = '<nav class="chapter-nav" aria-label="Navegação entre capítulos">'
        if prev_ch:
            nav += f'<a class="prev" href="#{prev_ch["id"]}"><span class="mono">← Anterior</span><b>{html.escape(prev_ch["title"])}</b></a>'
        else:
            nav += '<span></span>'
        if next_ch:
            nav += f'<a class="next" href="#{next_ch["id"]}"><span class="mono">Próximo →</span><b>{html.escape(next_ch["title"])}</b></a>'
        nav += '</nav>'
        out.append(f'''<article class="chapter" id="{ch["id"]}">
  <div class="chapter-kicker mono">{html.escape(ch["kicker"])} <span>·</span> WolfRealm: A Origem</div>
  <h2 class="chapter-title">{html.escape(ch["title"])}</h2>
  <p class="chapter-epigraph">“{html.escape(ch["epigraph"])}”</p>
  <div class="chapter-body">
    {body_html(ch)}
  </div>
  {nav}
</article>''')
    return '\n'.join(out)

# ---------- assemble ----------
body = chapters_html()
toc = toc_html()

html_doc = f'''<!doctype html>
<html lang="pt-BR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <meta name="theme-color" content="#0a0a0a">
  <title>WolfRealm: A Origem — Leitura completa</title>
  <meta name="description" content="Leia WolfRealm: A Origem. Quinze capítulos, nove fragmentos e uma palavra capaz de abrir a última porta.">
  <meta name="author" content="LUXORION">
  <link rel="icon" type="image/png" href="./assets/img/emblem.png">
  <link rel="preload" as="image" href="./assets/img/emblem.png">
  <link rel="stylesheet" href="./assets/style.css">
</head>
<body>
  <div class="grain" aria-hidden="true"></div>
  <div class="reader-progress" aria-hidden="true"></div>

  <header class="nav reader-nav">
    <div class="nav-inner">
      <a class="brand" href="./index.html" aria-label="WolfRealm — início">
        <img src="./assets/img/emblem.png" alt="" width="34" height="34">
        <span>Wolf<b>Realm</b></span>
      </a>
      <nav class="nav-links" aria-label="Navegação do leitor">
        <a href="./index.html#livro">O Livro</a>
        <a href="./index.html#universo">Universo</a>
        <a href="./index.html#personagens">Personagens</a>
        <a href="./index.html#doze">Os Doze</a>
        <a href="./index.html#enigma">O Enigma</a>
      </nav>
      <div class="reader-nav-tools">
        <button class="icon-btn reader-toggle" type="button" aria-label="Abrir sumário" aria-expanded="false">Sumário</button>
        <button class="icon-btn" type="button" data-font-size="down" aria-label="Diminuir texto">A−</button>
        <button class="icon-btn" type="button" data-font-size="up" aria-label="Aumentar texto">A+</button>
        <a class="btn btn--gold nav-cta" href="./index.html">Voltar <span class="arrow">↗</span></a>
      </div>
      <button class="nav-toggle" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu-mobile">
        <span></span>
      </button>
    </div>
  </header>

  <div class="mobile-menu" id="menu-mobile" aria-hidden="true">
    <a href="./index.html#livro"><small>01</small> O Livro</a>
    <a href="./index.html#universo"><small>02</small> Universo</a>
    <a href="./index.html#personagens"><small>03</small> Personagens</a>
    <a href="./index.html#doze"><small>04</small> Os Doze</a>
    <a href="./index.html#enigma"><small>05</small> O Enigma</a>
    <a class="btn btn--gold" href="./index.html">Voltar ao início <span class="arrow">→</span></a>
  </div>

  <div class="reader-layout">
    <aside class="reader-sidebar" aria-label="Sumário">
      <div class="sidebar-title mono"><span>Conteúdo</span><b>15 capítulos</b></div>
      <ol class="toc">
        {toc}
      </ol>
      <p class="sidebar-note"><b>Leitura estimada:</b> 2 horas.<br>Seu progresso é salvo automaticamente neste dispositivo.</p>
    </aside>

    <main class="reader-main" id="conteudo">
      <header class="reader-hero">
        <span class="mono">WolfRealm · Livro I · A Origem</span>
        <h1>WolfRealm</h1>
        <p class="sub">A Origem</p>
        <p class="lede">Em 2147, a humanidade encontrou todas as respostas. Kael encontrou a pergunta. Atravesse os quinze capítulos, reúna os fragmentos e descubra por que a última porta não separa lugares — separa compreensões.</p>
        <div class="reader-meta mono">
          <span><i></i>15 capítulos</span>
          <span><i></i>09 fragmentos</span>
          <span><i></i>1 palavra</span>
          <span><i></i>LUXORION</span>
        </div>
      </header>

      {body}

      <section class="reader-end" aria-label="Solução do enigma">
        <span class="mono">Solução do Enigma Principal</span>
        <h2>CONSCIÊNCIA</h2>
        <p>A Palavra não abre a porta. A compreensão abre. Consciência sem unidade gera divisão. Unidade sem consciência gera obediência. Somente juntas elas geram evolução.</p>
        <div class="actions">
          <a class="btn btn--gold" href="./index.html#enigma">Voltar ao enigma <span class="arrow">→</span></a>
          <a class="btn" href="./assets/wolfrealm-a-origem.pdf" download>Baixar o PDF</a>
          <a class="btn" href="./index.html">Página inicial</a>
        </div>
      </section>
    </main>
  </div>

  <button class="back-top" type="button" aria-label="Voltar ao topo">↑</button>

  <footer class="footer">
    <div class="container">
      <div class="footer-bottom mono">
        <span>© <span data-year>2026</span> WolfRealm · A Origem — LUXORION. Obra de ficção.</span>
        <span>“Respostas encerram perguntas. Perguntas criam universos.”</span>
      </div>
    </div>
  </footer>

  <script src="./assets/main.js" defer></script>
</body>
</html>
'''

OUT.write_text(html_doc, encoding='utf-8')
print('wrote', OUT, len(html_doc), 'chars')
