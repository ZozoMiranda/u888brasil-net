# U888 — guiau888.com e mundou888.com

Dois sites editoriais estáticos (Astro 5) no mesmo código. O domínio é escolhido por `SITE_ID`:

| Site | SITE_ID | Build | Saída |
|---|---|---|---|
| guiau888.com (Pilar A, vermelho) | `guia` | `npm run build:guia` | `dist/guia` |
| mundou888.com (Pilar B, verde) | `mundo` | `npm run build:mundo` | `dist/mundo` |

Cada repositório tem um `vercel.json` que fixa o comando e a pasta de saída do seu domínio.

## Instalação
```
npm ci
```

## Build
```
npm run build:guia    # dist/guia
npm run build:mundo   # dist/mundo
```
Após alterar dados de jogos: `node scripts/demo-encode.mjs` antes do build.

## Deploy
Vercel importa o repositório e usa o `vercel.json` (comando e pasta de saída). Cada push na `main` publica em produção.

Detalhes técnicos: `docs/interno.md`.

Personagens e jogos © Hacksaw Gaming. Arte de referência usada para fins editoriais e informativos. +18.
