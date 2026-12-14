"""Gera en/index.html (a versão em inglês) a partir do index.html em português.

A página em inglês é a mesma página, com os textos da interface traduzidos; os dados dos discos
(títulos, faixas, intérpretes) ficam como estão. Rode de novo sempre que mudar o index.html:
    python3 scripts/ingles.py
Se um texto da lista abaixo não for mais encontrado no index.html, o script para e diz qual;
ajuste a lista (o texto em português e a tradução) e rode de novo.
"""
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://hrafael2023.github.io/music-football/"
LIT = "https://hrafael2023.github.io/music-literature/"

# (português, inglês): trocados em todas as ocorrências, nesta ordem
T = [
    # cabeçalho do documento
    ('<html lang="pt-BR">', '<html lang="en">'),
    ("<title>Discografia do Futebol Brasileiro</title>", "<title>Brazilian Football Discography</title>"),
    ('content="Um catálogo de discos ligados ao futebol brasileiro: gravações de jogadores, faixas compostas por eles e álbuns em que artistas celebram seus ídolos."',
     'content="A catalog of records connected to Brazilian football: recordings by players, songs they wrote, and albums in which artists celebrate their idols."'),
    ('<meta property="og:site_name" content="Discografia do Futebol Brasileiro">', '<meta property="og:site_name" content="Brazilian Football Discography">'),
    ('<meta property="og:title" content="Discografia do Futebol Brasileiro">', '<meta property="og:title" content="Brazilian Football Discography">'),
    (f'<meta property="og:url" content="{SITE}">', f'<meta property="og:url" content="{SITE}en/">'),
    (f'{SITE}og/site.jpg', f'{SITE}og/site-en.jpg'),
    ('<meta property="og:locale" content="pt_BR">', '<meta property="og:locale" content="en_US">\n<meta property="og:locale:alternate" content="pt_BR">'),
    # caminhos: a página fica em en/
    ('"covers/', '"../covers/'),
    ('src="detalhes.js', 'src="../detalhes.js'),
    # topo
    ('aria-label="Alternar modo claro e escuro" title="Modo claro/escuro (C)"', 'aria-label="Toggle light and dark mode" title="Light/dark mode (C)"'),
    ('tabindex="-1">Discografia do Futebol Brasileiro</a>', 'tabindex="-1">Brazilian Football Discography</a>'),
    ('<summary aria-label="Abrir menu">', '<summary aria-label="Open menu">'),
    ('<nav aria-label="Principal">', '<nav aria-label="Main">'),
    ('aria-current="page">Discografia do Futebol Brasileiro</a>', 'aria-current="page">Brazilian Football Discography</a>'),
    (f'<a href="{LIT}">Discografia da Literatura Brasileira</a>', f'<a href="{LIT}en/">Brazilian Literature Discography</a>'),
    ('aria-label="Idioma: Português">PT</button>', 'aria-label="Language: English">EN</button>'),
    ('role="group" aria-label="Idioma" hidden><a lang="pt" hreflang="pt-BR" href="./" aria-current="true">Português</a><a lang="en" hreflang="en" href="en/">English</a>',
     'role="group" aria-label="Language" hidden><a lang="pt" hreflang="pt-BR" href="../">Português</a><a lang="en" hreflang="en" href="./" aria-current="true">English</a>'),
    # abertura
    ('<p class="rotulo">Discos de 7” e 12”</p>', '<p class="rotulo">7” and 12” records</p>'),
    ("<h1>Discografia do<br>Futebol Brasileiro</h1>", "<h1>Brazilian Football<br>Discography</h1>"),
    ('<p class="sub">Um catálogo de discos ligados ao futebol brasileiro: gravações de jogadores, faixas compostas por eles e álbuns em que artistas celebram seus ídolos.</p>',
     '<p class="sub">A catalog of records connected to Brazilian football: recordings by players, songs they wrote, and albums in which artists celebrate their idols.</p>'),
    ('<span id="total-rot">discos</span>', '<span id="total-rot">records</span>'),
    ('n === 1 ? "disco" : "discos"', 'n === 1 ? "record" : "records"'),
    # busca e filtros
    ("Busque por jogador, título, faixa, intérprete, compositor ou código", "Search by player, title, track, performer, songwriter or catalog number"),
    ('aria-label="Buscar" autocomplete', 'aria-label="Search" autocomplete'),
    ('mq.matches ? "Buscar"', 'mq.matches ? "Search"'),
    ('<nav class="filtros" aria-label="Filtros">', '<nav class="filtros" aria-label="Filters">'),
    ('<span class="rot">Ano</span>', '<span class="rot">Year</span>'),
    ('<span class="rot">Formato</span>', '<span class="rot">Format</span>'),
    ('<span class="rot">Jogador</span>', '<span class="rot">Player</span>'),
    ('<span class="rot">Gravadora</span>', '<span class="rot">Label</span>'),
    ('<option value="all">Todos</option>', '<option value="all">All</option>'),
    ('<option value="all">Todas</option>', '<option value="all">All</option>'),
    ('<span class="rot">Ordenar</span>', '<span class="rot">Sort</span>'),
    ("hidden>Selecione</option>", "hidden>Select</option>"),
    (">Mais antigo</option>", ">Oldest</option>"),
    (">Mais recente</option>", ">Newest</option>"),
    (">Ordem alfabética</option>", ">Alphabetical</option>"),
    ('"Sem ano"', '"No year"'),
    ('"Sem gravadora"', '"No label"'),
    ("`Limpar ${nome.toLowerCase()}`", "`Clear ${nome.toLowerCase()}`"),
    ('placeholder="Filtrar…" aria-label="Filtrar ${nome.toLowerCase()}"', 'placeholder="Filter…" aria-label="Filter ${nome.toLowerCase()}"'),
    ('"Nenhum resultado"', '"No results"'),
    # seções e cartões
    ('aria-label="Discos dos jogadores"', 'aria-label="Records by players"'),
    ("<h2>Discos com música composta por jogadores</h2>", "<h2>Records with songs written by players</h2>"),
    ("<h2>Capas de discos que homenageiam grandes craques</h2>", "<h2>Record covers honoring great players</h2>"),
    ("Nenhum disco com essa busca e esses filtros.", "No records match this search and these filters."),
    ('title="Histórico de versões"', 'title="Version history"'),
    ('aria-label="Abrir a ficha de ${esc(d.titulo)}, ${esc(d.nome)}"', 'aria-label="Open the details of ${esc(d.titulo)}, ${esc(d.nome)}"'),
    ('"ano desconhecido"', '"year unknown"'),
    ('+ ${d.lista.length - k} jogador${d.lista.length - k > 1 ? "es" : ""}', '+ ${d.lista.length - k} player${d.lista.length - k > 1 ? "s" : ""}'),
    ('aria-label="Mostrar menos"', 'aria-label="Show less"'),
    # ficha
    ('title="Compartilhar"', 'title="Share"'),
    ("<span>Compartilhar</span>", "<span>Share</span>"),
    (">Copiar link</button>", ">Copy link</button>"),
    ('<a data-rede="email">E-mail</a>', '<a data-rede="email">Email</a>'),
    ('"Link copiado"', '"Link copied"'),
    ('aria-label="Fechar">', 'aria-label="Close">'),
    ('aria-label="Ver a capa"', 'aria-label="Show the front cover"'),
    ('aria-label="Ver a contracapa"', 'aria-label="Show the back cover"'),
    ('aria-label="Ver a revista"', 'aria-label="Show the magazine"'),
    ('aria-label="Ver a capa em tela cheia" title="Tela cheia"', 'aria-label="View the cover full screen" title="Full screen"'),
    ('aria-label="Disco anterior"><span aria-hidden="true">←</span> Anterior', 'aria-label="Previous record"><span aria-hidden="true">←</span> Previous'),
    ('aria-label="Próximo disco">Próximo <span', 'aria-label="Next record">Next <span'),
    ('aria-label="Capa em tela cheia"', 'aria-label="Cover in full screen"'),
    ('aria-label="Fechar tela cheia"', 'aria-label="Close full screen"'),
    ('`${parseInt(f)} polegadas`', '`${parseInt(f)} inches`'),
    ('<h3>Faixas</h3><p class="sem">Faixas não informadas.</p>', '<h3>Tracks</h3><p class="sem">Tracks not listed.</p>'),
    ('`<h3>${l ? "Lado " + l : "Faixas"}</h3>', '`<h3>${l ? "Side " + l : "Tracks"}</h3>'),
    ('virado ? "Mostrar a capa" : "Mostrar a contracapa"', 'virado ? "Show the front cover" : "Show the back cover"'),
    ("`Capa de ${d.titulo}`", "`Front cover of ${d.titulo}`"),
    ("`Contracapa de ${d.titulo}`", "`Back cover of ${d.titulo}`"),
    ("`Capa da revista de ${d.titulo}`", "`Magazine cover of ${d.titulo}`"),
    ('[d.lista.length > 1 ? "Jogadores" : "Jogador", d.nome]', '[d.lista.length > 1 ? "Players" : "Player", d.nome]'),
    ('? "Intérpretes" : "Intérprete"', '? "Performers" : "Performer"'),
    ('["Gravadora", d.grav], ["Código", d.cod], ["Ano", d.ano || "Desconhecido"]', '["Label", d.grav], ["Catalog no.", d.cod], ["Year", d.ano || "Unknown"]'),
    ('["Formato", pol(d.fmt)], ["Rotação", x.rpm', '["Format", pol(d.fmt)], ["Speed", x.rpm'),
    ('k === "Código"', 'k === "Catalog no."'),
    ("`${pos + 1} de ${o.length}`", "`${pos + 1} of ${o.length}`"),
    ('`${anexo ? "Capa da revista" : verso ? "Contracapa" : "Capa"} de ${fichaAtual.titulo}`',
     '`${anexo ? "Magazine cover" : verso ? "Back cover" : "Front cover"} of ${fichaAtual.titulo}`'),
    ("— ${fichaAtual.nome} · Discografia do Futebol Brasileiro`", "— ${fichaAtual.nome} · Brazilian Football Discography`"),
]

src = (RAIZ / "index.html").read_text(encoding="utf-8")
faltam = [pt for pt, _ in T if pt not in src]
if faltam:
    raise SystemExit("Não achei no index.html (ajuste a lista em scripts/ingles.py):\n  " + "\n  ".join(faltam))
for pt, en in T:
    src = src.replace(pt, en)
(RAIZ / "en").mkdir(exist_ok=True)
(RAIZ / "en" / "index.html").write_text(src, encoding="utf-8")
print(f"en/index.html: {len(T)} textos traduzidos")
