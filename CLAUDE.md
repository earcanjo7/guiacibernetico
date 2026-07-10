# Instruções para o Claude — Guia Cibernético

Este diretório é o projeto principal do Guia Cibernético. Cada subpasta representa uma peça, campanha ou tema (pesquisa, post de blog, artigo, carrossel, roteiros de vídeo, identidade visual etc.).

## Git

A raiz do repositório é:

`/home/earcanjo7/Guia Cibernético`

Nunca rode `git init` dentro de uma subpasta — o repositório é único, na raiz. Se encontrar um `.git` dentro de uma subpasta, avise o usuário antes de mexer nele (pode ser lixo de um `git init` acidental, ou um repositório real com histórico — não presuma).

Regras gerais:

1. Não faça commit automaticamente ao final de uma tarefa. Só versione quando o usuário pedir explicitamente (ex.: "versione o projeto", "commita isso", "sobe pro Git").
2. **O usuário escolhe o que entra no Git.** Nunca rode `git add .` ou `git add -A` sem antes mostrar `git status` e confirmar com o usuário quais arquivos/pastas devem ser adicionados — especialmente para uma pasta de projeto nova, que pode ter rascunhos, versões descartadas (`descontinuado/`, `descarte/`) ou arquivos grandes que o usuário não quer versionar.
3. Nunca apague nem reverta alterações do usuário sem confirmação explícita.
4. Nunca use `git reset --hard`, `git checkout -- .`, `git clean -f`, `rm -rf` ou qualquer comando destrutivo sem confirmação explícita.
5. Commits com mensagens curtas e descritivas, em português, focadas no "porquê" quando fizer sentido.
6. Só faça `git push` depois de confirmação explícita — e nunca `--force` sem confirmação.
7. Nunca use `--no-verify` para pular hooks.

## Fluxo padrão: "versione o projeto" ou "versione essa pasta"

Quando o usuário pedir para versionar (o projeto todo ou uma pasta específica nova):

1. Verifique se a raiz já é um repositório Git (`git status` a partir da raiz).
2. Se não for, rode `git init` na raiz — nunca dentro de uma subpasta.
3. Confira se o `.gitignore` da raiz cobre o que precisa (ex.: `__pycache__/`, `*.pyc`, arquivos temporários). Atualize se faltar algo novo (ex.: um novo tipo de arquivo gerado por script).
4. Rode `git status` e mostre um resumo dos arquivos novos/alterados, organizados por pasta.
5. Pergunte ao usuário quais arquivos/pastas ele quer incluir neste commit — não assuma que é tudo. Preste atenção especial a: PDFs e imagens grandes, pastas `descontinuado/`, `descarte/`, versões `-ver2`/`-ver3` que podem ser rascunho, e arquivos de configuração local (`.claude/settings.local.json`).
6. Faça `git add` só dos arquivos aprovados.
7. Faça commit com mensagem descritiva.
8. Se não houver remoto configurado, pergunte a URL do repositório remoto antes de configurar `origin`.
9. Faça `git push` somente com confirmação explícita.

## Organização

- Cada pasta é autocontida: pesquisa (`pesquisa*.md`), post de blog (`post-blog*.md`), artigo aprofundado (`artigo*.md`), carrossel (`carrossel*.md` + `gerar_carrossel.py` + `gc_common.py` + `slide*.png`), roteiros de vídeo (`roteiro-youtube*.md`, `roteiro-tiktok*.md`, `roteiro-instagram*.md`).
- Preserve essa estrutura ao criar novos projetos — siga o padrão descrito em `Estrutura - Guia Cibernético`.
- `gc_common.py` e `logo_rgba.png` se repetem em várias pastas (uma cópia por projeto, não um pacote compartilhado). Ao versionar, isso é esperado — não tente "deduplicar" sem o usuário pedir.
