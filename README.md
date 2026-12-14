# Discografia do Futebol Brasileiro

Discos de 7" e 12" lançados por jogadores de futebol brasileiros — recriação do antigo Google Sites
(sites.google.com/view/musicaefutebol), com o visual baseado no design system do [brstamps.org](https://brstamps.org/).

- `index.html` — página única, sem dependências. Os discos ficam na lista `DISCOS` dentro do script.
- `covers/` — capas dos discos.
- `detalhes.js` — intérprete, rotação e faixas de cada disco (com os compositores), do Discogs, pela chave `dg`.
  Ao mudar esse arquivo, troque o `?v=` do `<script src="detalhes.js?v=…">` no `index.html` pela nova versão.
- `disco/<código>/` — uma página por disco, só para compartilhar (prévia com a capa); leva à ficha na home.
- `og/` — imagens de compartilhamento (1200×630): `og/<código>.jpg` para cada disco (capa, jogador, título, gravadora · código · ano · formato) e `og/site.jpg` para a home.
  Páginas e imagens são geradas por `python3 scripts/paginas.py` (precisa do Pillow) — rode de novo ao incluir ou mudar discos.
- `en/` — a versão em inglês (menu PT/EN no topo, como no brstamps): `en/index.html` é gerado a partir do `index.html` por
  `python3 scripts/ingles.py` (rode de novo a cada mudança no `index.html`; os textos traduzidos ficam no próprio script) e
  `en/disco/<código>/` sai do `paginas.py`, com a prévia em inglês.

Um clique no disco abre a ficha num box (como na Discografia da Literatura): jogador, intérprete, gravadora,
código, ano, formato, rotação e faixas por lado, com os compositores; a faixa composta pelo jogador fica em negrito.
Navegação Anterior/Próximo (setas do teclado e deslizar no celular) pelas três seções, tela cheia e compartilhar.
Cada disco tem link próprio: `#<código>` (ex.: `#401-6147`). Para a contracapa, ponha a imagem em `covers/`
e acrescente `verso:"NN-b.jpg"` na linha do disco: aparecem as miniaturas e a capa vira no clique.

Busca por texto acima dos filtros (jogador, título, faixas, intérpretes, compositores, gravadora e código; sem acentos; trechos entre aspas como palavras inteiras), na URL como `?q=`.

Filtros por ano, formato (Todos, 7", 12"), jogador e gravadora; a seleção fica na URL (ex.: `?ano=1984&formato=12&jogador=Junior&gravadora=Odeon`).

Gravadora (`grav`), código do disco (`cod`) e número do lançamento no Discogs (`dg`) vêm do [Discogs](https://www.discogs.com); o `dg` fica no dado para consulta, sem link no site. A ordem também: `?ordem=antigo`, `?ordem=recente` ou `?ordem=alfa`. Sem `ordem`, vale a ordem padrão: a da lista `DISCOS`, sorteada uma vez e fixa; discos novos entram no fim da sua seção.

Para adicionar um disco: coloque a capa em `covers/` e acrescente uma linha em `DISCOS`. O formato (`fmt`) pode ser `7"`, `10"` ou `12"`; a capa é desenhada em escala (12" = 100%, 10" = 90,5%, 7" = 76,3%) e o formato aparece sozinho no filtro.
- `.githooks/pre-commit`: a cada commit que muda o `index.html`, gera de novo o `en/` e as páginas/imagens de compartilhamento (ative num clone novo com `git config core.hooksPath .githooks`). As regras para quem edita estão no `CLAUDE.md`.

## Versões

A versão aparece no rodapé (`v2.50 · data`). A cada mudança publicada, atualize o número e a data no `<footer>` do `index.html`.

| Versão | Data | Mudança |
|---|---|---|
| v2.50 | 14/12/2026 | Título com gradiente cobrindo a última letra (o “o” final não fica mais cortado). Versão em inglês automática: o commit gera o en/ a partir do português |
| v2.49 | 14/12/2026 | Versão em inglês (en/) e menu PT/EN no topo, como no brstamps; ao trocar de idioma, a busca, os filtros e o disco aberto continuam. Páginas de compartilhamento em inglês (en/disco/) e imagem OG da home em inglês |
| v2.48 | 13/12/2026 | Imagens de compartilhamento (OG, 1200×630) para cada disco e para a home; a home ganhou as tags og:/twitter:. Corrigido “None” no título das páginas dos discos coletivos |
| v2.47 | 13/12/2026 | Vida e Glória de Pelé: selo do disco na horizontal e capa da revista Manchete como terceira imagem da ficha (campo `revista:"NN-c.jpg"`, com miniatura própria e tela cheia) |
| v2.46 | 13/12/2026 | Canção de Natal: o LP O Mundo de Pelé (MIS 018) foi trocado pelo compacto que tem a faixa, encartado na revista Manchete (Vida e Glória de Pelé, Documento Histórico, 1971). Sem capa: fotos do disco recortadas em círculo sobre fundo branco |
| v2.45 | 13/12/2026 | O Mundo É Verde Amarelo: negrito na faixa A1, a que os jogadores cantam (campo `jog` no detalhes.js marca as faixas dos jogadores) |
| v2.44 | 13/12/2026 | Discos coletivos: O Mundo É Verde Amarelo (Seleção de 1986, 23 jogadores) e SOS Vidas (Carlos Alberto Torres, Leão e Rivelino). Campo `jogadores:[...]`: cada jogador entra no filtro; no cartão, até 2 linhas de nomes e um botão “+ N jogadores” |
| v2.43 | 13/12/2026 | Contracapas recortadas rente à capa (sem fundo, mesa ou parede) e endireitadas: 22 imagens ajustadas |
| v2.42 | 13/12/2026 | Contracapas de 40 discos, do Discogs (recortadas e endireitadas quando a foto estava torta ou com fundo) |
| v2.41 | 13/12/2026 | O index pede `detalhes.js?v=<versão>`: faixas novas aparecem na hora, sem esperar o cache do navegador |
| v2.40 | 13/12/2026 | Novo disco: Junior, "Uma Vez Flamengo, Sempre Flamengo" (Epic 184.393, 1996) |
| v2.39 | 13/12/2026 | Capa de 7" com 200px no computador (76,3% do 12"), 10" proporcional (90,5%); 12" igual |
| v2.38 | 13/12/2026 | Capas de 7" maiores (80% do 12", antes 70%) e de 10" proporcionais (92%, antes 88%); 12" igual |
| v2.37 | 13/12/2026 | Ficha: ao abrir, o foco fica na própria caixa e não marca mais o botão Compartilhar ao navegar com as setas |
| v2.36 | 13/12/2026 | Novo disco: Figueroa, "Marcha del Mundial" (EMI Chile 32C 006-440360, 1982), com contracapa |
| v2.35 | 13/12/2026 | Novo disco: Figueroa, "Patrão da Área" (Isaec CS-IGP-001), com contracapa |
| v2.34 | 13/12/2026 | Busca por texto acima dos filtros, como na Discografia da Literatura (jogador, título, faixas, intérpretes, compositores, gravadora e código); dados do disco do Figueroa (Independente RA-001, faixas) |
| v2.33 | 13/12/2026 | Ficha de cada disco num box, como na Discografia da Literatura: dados, intérprete, rotação e faixas por lado com compositores (do Discogs), Anterior/Próximo, tela cheia, compartilhar e link próprio (#código e disco/código/) |
| v2.32 | 13/12/2026 | Três discos novos: Juary (Sarà Così) e Mazzola (José Altafini): Juventus Mia Senhora e La Rosa |
| v2.31 | 13/12/2026 | Ordem padrão fixa, sorteada uma vez (como na Discografia da Literatura); Ordenar abre com "Selecione" |
| v2.30 | 13/12/2026 | Oito discos: Pelé (Perdão, Não Tem; O Mundo de Pelé), Garrincha (Pé Redondo) e homenagens a Zico (3), Romário e Sócrates |
| v2.29 | 11/12/2026 | Cinco discos com músicas compostas por Pelé (Sérgio Mendes, Moacyr Franco, Jair Rodrigues, Wilson Simonal) |
| v2.28 | 10/12/2026 | Dois discos novos nas homenagens: "Roberto Dinamite, A Emoção do Gol!" (RCA, 1984) e "As Favoritas de Zico" (RCA Victor) |
| v2.27 | 10/12/2026 | Novo disco com música composta por jogador: Roberto Dinamite, "Vem Amor" no LP Na Empolgação dos Blocos de Embalo (RCA Camden, 1980) |
| v2.26 | 10/12/2026 | Novo disco nas homenagens: Garrincha, "Glevis Miranda - Obrigado Mané" (O Discolino, 1983) |
| v2.25 | 10/12/2026 | Novo disco: Tite, "O Crack-Cantor" (Discos Desportivos DD-8, 1963) |
| v2.24 | 10/12/2026 | Extras divididos em "Discos com música composta por jogadores" e "Capas de discos que homenageiam grandes craques" |
| v2.23 | 10/12/2026 | Extras: "Músicas compostas por jogadores e capas que homenageiam grandes craques." |
| v2.22 | 10/12/2026 | Novo subtítulo: "Um catálogo de discos ligados ao futebol brasileiro…" |
| v2.21 | 10/12/2026 | Novo nome: Discografia do Futebol Brasileiro (título, aba e menu) |
| v2.20 | 10/12/2026 | Novo disco: Sócrates, "Peguei um Ita no Norte" (RCA 102.0368, 1982) |
| v2.19 | 08/12/2026 | Computador também com menu hamburger à esquerda e título no topo ao rolar (como no celular); o menu comporta mais itens |
| v2.18 | 08/12/2026 | Filtros contextuais (como no brstamps): cada filtro só oferece o que existe com os outros filtros, com a contagem refeita |
| v2.17 | 08/12/2026 | Cabeçalho igual ao da Discografia: menu hamburger e título no topo no celular; filtros sem fixar no celular |
| v2.16 | 07/12/2026 | Menu: o site irmão passa a se chamar "Discografia da Literatura Brasileira" |
| v2.16 | 07/12/2026 | Menu: "Música & Futebol Brasileiro" e "Discografia da Literatura Brasileira" |
| v2.15 | 07/12/2026 | Título "Música & Futebol Brasileiro" |
| v2.14 | 07/12/2026 | Código do disco sem link |
| v2.13 | 07/12/2026 | Gravadora e código de cada disco (com link para o Discogs) e filtro Gravadora |
| v2.12 | 07/12/2026 | Rodapé só com a versão e a data |
| v2.11 | 07/12/2026 | O número de discos no alto à direita acompanha os filtros |
| v2.10 | 07/12/2026 | Escala das capas: 7" a 70% e 10" a 88% do tamanho do 12" |
| v2.9 | 07/12/2026 | Capas em escala pelo formato: 12" no tamanho cheio, 10" a 10/12 e 7" a 7/12 |
| v2.8 | 07/12/2026 | Menu: "Música & Literatura" passa a ter link para o novo site |
| v2.7 | 07/12/2026 | "26 discos no arquivo" vira "26 discos" |
| v2.6 | 07/12/2026 | Sai o título "Discos dos jogadores" e a descrição acima da grade principal |
| v2.5 | 07/12/2026 | Ordenar abaixo dos filtros, como no brstamps |
| v2.4 | 07/12/2026 | Menu no topo (Música & Futebol · Música & Literatura, ainda sem link) no lugar do logo |
| v2.3 | 07/12/2026 | Ordenar (mais antigo, mais recente, alfabética) e jogadores em ordem alfabética no filtro |
| v2.2 | 07/12/2026 | Filtro Ano (primeiro da linha); sai o "Resultado" da linha de filtros |
| v2.1 | 07/12/2026 | Filtros com o combo do brstamps: painel com lista, busca "Filtrar…" e × para limpar |
| v2.0 | 07/12/2026 | Novo visual com o design system do brstamps.org (DM Sans, grade com fios, título em gradiente) |
| v1.6 | 30/11/2026 | Pelé: "Wilson Miranda - Obrigado Pelé" (artista - título) |
| v1.5 | 30/11/2026 | Textos dos discos extras: jogador em destaque, artista e título abaixo |
| v1.4 | 30/11/2026 | Versão no rodapé |
| v1.3 | 30/11/2026 | Formato (7”/12”) de volta na legenda |
| v1.2 | 30/11/2026 | Filtros em combos, grade de 3 colunas, sem selo sobre a capa |
| v1.1 | 30/11/2026 | "Ciao Amigo" associado ao Dirceu |
| v1.0 | 29/11/2026 | Primeira versão, recriando o Google Sites |
