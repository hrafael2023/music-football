# Instruções para este repositório

## Português e inglês, sempre juntos

O site tem duas versões: `index.html` (português) e `en/index.html` (inglês). **Todo ajuste vale para as duas.**

- Mude só o `index.html`. O `en/index.html` é gerado a partir dele por `python3 scripts/ingles.py`; nunca edite o `en/index.html` à mão.
- Texto novo ou alterado na interface (botões, rótulos, mensagens, aria-label, title, textos em JS): acrescente o par
  (português, inglês) na lista `T` de `scripts/ingles.py`. Se um texto da lista sumir do `index.html`, o script para e diz qual.
- Dados dos discos (títulos, faixas, nomes) ficam em português nas duas versões.
- O commit roda isso sozinho (`.githooks/pre-commit`): gera o `en/index.html` e as páginas/imagens de compartilhamento (`scripts/paginas.py`) quando o `index.html` muda.
  Num clone novo, ative uma vez: `git config core.hooksPath .githooks`.
- Antes de publicar, confira a página em português e a em inglês (`/en/`).
