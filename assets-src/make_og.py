"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Regras: nome/logo grande e legível, frase que diz o que é, uma foto real ou o logo grande,
1 ou 2 selos verdadeiros (nota do Google, bairro). JPEG abaixo de 300 KB."""
import pathlib, sys
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; IMG = (HERE.parent / "img").as_uri()
sys.path.insert(0, str(HERE))
from logo import logo  # noqa: E402
FONTE = (HERE / "fonts" / "AlfaSlabOne-Regular.ttf").as_uri()
STAR = '<svg viewBox="0 0 24 24" width="26" height="26" fill="#e0b443"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/></svg>'
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&display=swap" rel="stylesheet">
<style>@font-face{{font-family:Alfa;src:url({FONTE})}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:radial-gradient(ellipse 50% 70% at 24% 50%,rgba(224,180,67,.2),transparent 70%),#141311;color:#fbf8f1;font-family:Archivo,sans-serif;display:flex;align-items:center;gap:34px;padding:0 64px 0 40px;position:relative}}
.logo{{width:470px;flex:none}} .logo svg{{width:100%;height:auto;filter:drop-shadow(0 18px 30px rgba(0,0,0,.6))}}
.fita{{display:inline-block;background:linear-gradient(#f1cd62,#e0b443 55%,#b8902f);color:#1b1a18;font:800 19px/1 Archivo;letter-spacing:.14em;text-transform:uppercase;padding:12px 32px;clip-path:polygon(0 0,100% 0,calc(100% - 15px) 50%,100% 100%,0 100%,15px 50%)}}
h1{{font:400 70px/1 Alfa,serif;margin:22px 0 18px}}
p{{font:500 36px/1.25 Archivo;color:#ece6d8}} p b{{color:#e0b443;font-weight:800}}
.selos{{display:flex;gap:16px;margin-top:30px}}
.selo{{display:flex;align-items:center;gap:10px;border:2px solid #4a463b;border-radius:999px;padding:11px 22px;font:700 24px Archivo}}
.base{{position:absolute;left:0;right:0;bottom:0;height:12px;background:linear-gradient(90deg,#9c7420,#e0b443,#f1cd62,#e0b443,#9c7420)}}
</style></head><body>
<div class="logo">{logo(gid="og")}</div>
<div><span class="fita">Açougue · Jardim Canhema, Diadema</span>
<h1>Center Carnes Select</h1>
<p>Receba seu pedido <b>porcionado</b> como você quiser.</p>
<div class="selos"><span class="selo">{STAR}4,8 no Google</span><span class="selo">7 anos de Select</span></div></div>
<div class="base"></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(500)
    pg.screenshot(path=str(HERE.parent / "og-image.jpg"), type="jpeg", quality=86); b.close()
kb = (HERE.parent / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
