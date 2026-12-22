# EscalaCLT

Gerador gratuito de escala de trabalho — https://escalaclt.com.br

- `site/` — o site publicado (HTML estático). Um envio para `main` que mude esta pasta publica no Cloudflare Pages (projeto `escalaclt`), se a chave `CLOUDFLARE_API_TOKEN` estiver nos secrets do repositório.
- `src/` — fontes: `build_site.py` gera o site a partir de `escala-de-folgas.html`, `guides.py` e `new_look.py`.
