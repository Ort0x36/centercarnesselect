# Center Carnes Select · landing (prévia)

Não edite `index.html` direto: ele é gerado.

- `python3 assets-src/build.py`: gera `index.html`, `favicon.svg`, `logo.svg`, `robots.txt` e `sitemap.xml`.
  - O logo (escudo com faixa dourada, "SELECT" e cutelos com o boi) é redesenhado em vetor em `assets-src/logo.py`. Os textos do logo viram caminhos a partir das fontes em `assets-src/fonts/` (Alfa Slab One e Courgette, licença OFL).
  - Em `build.py`: `SITE` (domínio real da Vercel), `OG_VER`, `PREVIEW`.
- `python3 assets-src/make_og.py`: gera `og-image.jpg` (prévia do link no WhatsApp).
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html`. Vazio na prévia. A bio do Instagram leva para wa.me/5511988891439 (o mesmo número das legendas "faça sua encomenda"); confirmar com a loja antes de ligar.
- A lista de cortes do Balcão (`CAT`) é a lista comum de açougue; ajustar com a loja.
- Fotos (`img/`): posts do Instagram @center_carnes_select (costela temperada 06/04/2026, picanhas 13/04/2026, pão de queijo 12/03/2026). Uso só na prévia.
