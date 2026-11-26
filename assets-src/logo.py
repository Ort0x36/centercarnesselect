"""Logo da Center Carnes Select redesenhado em vetor (SVG), a partir do logo do Instagram.
Escudo preto com contorno branco e filete dourado, 5 estrelas, "center carnes" manuscrito,
faixa dourada com "SELECT" em vermelho e dois cutelos cruzados com um boi.
Os textos viram caminhos (fontTools), então o SVG não depende de fonte instalada."""
import math, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

FONTS = pathlib.Path(__file__).resolve().parent / "fonts"
PRETO, BRANCO, OURO, OURO_E, VERMELHO = "#1b1a18", "#fbf8f1", "#e0b443", "#9c7420", "#dc2a2a"


def texto(fonte, s, tam, cx, base, esp=0.0, larg=None):
    """Caminho SVG do texto s centralizado em cx, linha de base em base."""
    f = TTFont(FONTS / fonte); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    nomes = [cmap[ord(c)] for c in s]
    avs = [gs[n].width for n in nomes]
    total = sum(avs) + esp * upm * (len(s) - 1)
    k = tam / upm
    kx = (larg / (total * k)) * k if larg else k
    x0 = cx - total * kx / 2
    pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
    x = 0.0
    for n, av in zip(nomes, avs):
        gs[n].draw(TransformPen(pen, (kx, 0, 0, -k, x0 + x * kx, base)))
        x += av + esp * upm
    return pen.getCommands()


def estrela(cx, cy, r):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + "Z"


ESCUDO = ("M130 8 H290 Q294 56 346 60 L356 60 V110 L346 214 C342 270 262 304 210 334 "
          "C158 304 78 270 74 214 L64 110 V60 L74 60 Q126 56 130 8Z")

# cutelo apontando para cima, com o cruzamento na origem
CUTELO = ("M-26 -80 H-1 Q4 -80 4 -75 V-42 Q4 -38 0 -38 H-26 Z"
          " M-4 -38 H4 V-30 H-4Z M-5 -30 H5 V12 Q5 18 0 18 Q-5 18 -5 12 Z")
FURO = "M-5 -72 a3.2 3.2 0 1 0 0.01 0Z"
BOI = ("M-22 -9 L14 -10 L19 -15 L22 -21 L23 -16 L27 -16 L33 -9 L32 -5 L27 -4 L21 2 L17 4 V17 H13 V7 L9 7 V17 H5 V6 "
       "L-12 6 V17 H-16 V7 L-18 7 V17 H-22 V2 Z M-22 -8 Q-28 -4 -27 9 L-24.5 9 Q-25 -3 -21 -6 Z")


def logo(com_texto=True, aria=True, gid="csOuro"):
    estrelas = "".join(f'<path d="{estrela(x, y, r)}"/>' for x, y, r in
                       ((166, 68, 4.2), (188, 63, 5.4), (210, 60, 7), (232, 63, 5.4), (254, 68, 4.2)))
    faixa_esq = "M86 140 L18 140 L40 177 L18 214 L104 214 Z"
    faixa_dir = "M334 140 L402 140 L380 177 L402 214 L316 214 Z"
    dobra_esq = "M86 186 L104 214 L104 186Z"
    dobra_dir = "M334 186 L316 214 L316 186Z"
    cut = (f'<g transform="translate(210 292) rotate(-28)"><path d="{CUTELO}"/><path d="{FURO}" fill="{PRETO}"/></g>'
           f'<g transform="translate(210 292) rotate(28) scale(-1 1)"><path d="{CUTELO}"/><path d="{FURO}" fill="{PRETO}"/></g>')
    txt = ""
    if com_texto:
        cc = texto("Courgette-Regular.ttf", "center carnes", 27, 210, 103, larg=150)
        sel = texto("AlfaSlabOne-Regular.ttf", "SELECT", 52, 210, 177, esp=0.02, larg=226)
        txt = (f'<path d="{cc}" fill="{BRANCO}"/>' if com_texto is True else "") + (
               f'<path d="{sel}" transform="translate(2.4 3)" fill="#3a0d0d"/>'
               f'<path d="{sel}" fill="{VERMELHO}" stroke="#7d1212" stroke-width="1.2" paint-order="stroke"/>')
    a = ' aria-hidden="true"' if aria else ""
    return (f'<svg viewBox="0 0 420 342"{a}>'
            f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1cd62"/>'
            f'<stop offset=".55" stop-color="{OURO}"/><stop offset="1" stop-color="{OURO_E}"/></linearGradient></defs>'
            # faixa de trás (pontas)
            f'<g stroke="{BRANCO}" stroke-width="9" stroke-linejoin="round" fill="none"><path d="{faixa_esq}"/><path d="{faixa_dir}"/></g>'
            f'<g fill="url(#{gid})" stroke="{PRETO}" stroke-width="4" stroke-linejoin="round"><path d="{faixa_esq}"/><path d="{faixa_dir}"/></g>'
            f'<g fill="#5b4210"><path d="{dobra_esq}"/><path d="{dobra_dir}"/></g>'
            # escudo
            f'<path d="{ESCUDO}" fill="{PRETO}" stroke="{BRANCO}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="{ESCUDO}" fill="none" stroke="{BRANCO}" stroke-width="2.4" transform="translate(210 172) scale(.88) translate(-210 -172)"/>'
            f'<path d="{ESCUDO}" fill="none" stroke="{OURO}" stroke-width="2.6" transform="translate(210 176) scale(.80) translate(-210 -176)"/>'
            f'<g fill="{OURO}">{estrelas}</g>'
            # faixa da frente
            f'<rect x="82" y="118" width="256" height="72" fill="url(#{gid})" stroke="{PRETO}" stroke-width="4"/>'
            f'<g fill="{BRANCO}">{cut}<path d="{BOI}" transform="translate(206 229) scale(.78)"/></g>'
            f'{txt}</svg>')


if __name__ == "__main__":
    (pathlib.Path(__file__).resolve().parent / "_logo-teste.svg").write_text(
        logo().replace("<svg ", '<svg xmlns="http://www.w3.org/2000/svg" ', 1), encoding="utf-8")
