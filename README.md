# U888 — guiau888.com e mundou888.com

Dois sites editoriais estáticos (Astro 5) no mesmo código. O domínio é escolhido por `SITE_ID`:

| Site | SITE_ID | Build | Saída |
|---|---|---|---|
| guiau888.com (Pilar A, vermelho) | `guia` | `npm run build:guia` | `dist/guia` |
| mundou888.com (Pilar B, verde) | `mundo` | `npm run build:mundo` | `dist/mundo` |

Cada repositório tem um `vercel.json` que fixa o comando e a pasta de saída do seu domínio.

## Rotas
- **guiau888.com**: `/`, `/jogos/` + 8 análises de jogabilidade, `/cadastro/`, `/deposito/`, `/saque-pix/`, `/bonus/`, `/jogo-responsavel/`, `/sobre/`, `/metodologia/`, `/termos/`, `/privacidade/`.
- **mundou888.com**: `/`, `/slots/` + 8 análises de direção de arte, `/design/` + 10 comparativos, páginas institucionais. Links de conta apontam para o Guia.
- Cada artigo da planilha foi dividido: jogabilidade no Guia, arte/som/símbolos no Mundo. Sem texto duplicado entre domínios.

## Conteúdo
- `src/data/jogos.json`: ficha dos 8 jogos (gameId, version, RTP etc.). Campo ausente aparece como "Não publicado".
- `src/data/editorial.json`: blocos editoriais A (Guia), B (Mundo), V (leitura visual) e F (ficha visual).
- `src/data/artigos/*.json`: gerado por `python3 -I scripts/build_content.py artigos.json` a partir do export dos Google Docs.
- `src/data/paginas.js`: páginas de apoio e institucionais.

## Demos (seção 6 do documento)
- Fonte principal: `static-live.hacksawgaming.com/<gameId>/<version>/index.html` com `mode=2&token=demo&partner=demo`, `language=pt`, `currency=BRL`, `channel` por viewport e `env=rgs-demo`. A URL mínima do documento (só `mode/token/partner`) **trava no carregamento**; a completa foi testada em 13/12/2026.
- Fallback: demoslotsfun.com (PT; Drop'em só existe na versão EN). Timeout de 8s por etapa.
- Zero iframe no HTML inicial; `<dialog>` com foco devolvido e iframe removido ao fechar; sandbox sem `allow-popups`.
- Versões mudam sem aviso: conferir `https://static-live.hacksawgaming.com/<gameId>/version.json` e atualizar `jogos.json`.

## Pós-build (`scripts/postbuild.mjs`)
- Conta palavras do `<main>`; abaixo de 700 recebe `noindex, follow` e sai do sitemap.
- Gera `sitemap.xml`, `sitemap-index.xml`, `robots.txt`, `manifest.webmanifest` e `dist/report-<id>.json`.
- Auditoria: 1 H1, sem iframe, img com width/height/alt, links comerciais com `rel="sponsored nofollow noopener"`, JSON-LD válido, title ≤ 60, description ≤ 155, sem exclamação.

## Estado em 13/12/2026
- guia: 20 páginas, 15 indexáveis. mundo: 27 páginas, 22 indexáveis.
- Em `noindex` até chegar o texto do cliente: `/sobre/`, `/metodologia/`, `/termos/`, `/privacidade/`.

## Pendências
1. Link de afiliado final com sub-ID (`src/lib/sites.mjs`, constante `AFF`).
2. Texto jurídico de termos e privacidade.
3. Teste das demos em 4G.
4. Logo em SVG (hoje PNG/WebP derivado do arquivo enviado; variante escura só troca o preto por branco).

Personagens e jogos © Hacksaw Gaming. Arte de referência usada para fins editoriais e informativos. +18.
