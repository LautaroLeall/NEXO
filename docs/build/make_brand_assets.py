#!/usr/bin/env python3
"""Genera los activos de marca: logos SVG (texto en vectores), PNG, favicon, redes y ejemplos del manual."""
import os, subprocess, tempfile, shutil
from reportlab.pdfgen import canvas
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import brand_visuals as bv

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "..", "branding")
SVG = os.path.join(OUT, "svg"); PNG = os.path.join(OUT, "png"); EX = os.path.join(OUT, "examples"); SOC = os.path.join(OUT, "social")
for d in (SVG, PNG, EX, SOC): os.makedirs(d, exist_ok=True)

INK, BLUE, MINT, WHITE = "#0B1B3A", "#2547E8", "#12C28D", "#FFFFFF"

# ---------- texto "NEXO" a trazos ----------
def word_path(text, size, x, y, letter=1.5):
    f = TTFont(os.path.join(HERE, "fonts", "PJS-ExtraBold.ttf")); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    sc = size / upm; cur = x; parts = []
    for ch in text:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs)
        tp = TransformPen(pen, (sc, 0, 0, -sc, cur, y)); gs[g].draw(tp); parts.append(pen.getCommands())
        cur += gs[g].width * sc + letter
    return " ".join(parts), cur - letter

def icon_inner(bg, fg, dot, plate=True):
    s = f'<rect width="64" height="64" rx="16" fill="{bg}"/>' if plate else ""
    return s + f'<path d="M19 46V18l26 28V18" fill="none" stroke="{fg}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="45" cy="18" r="5.5" fill="{dot}"/>'

def svg_icon(name, bg=INK, fg=WHITE, dot=MINT, plate=True, size=64, pad=0):
    vb = f"{-pad} {-pad} {64+2*pad} {64+2*pad}"
    open(os.path.join(SVG, name), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{size}" height="{size}" role="img" aria-label="NEXO">{icon_inner(bg,fg,dot,plate)}</svg>\n')

def svg_horizontal(name, bg=INK, fg=WHITE, dot=MINT, word=INK, plate=True):
    d, end = word_path("NEXO", 38, 82, 46)
    w = round(end + 2)
    open(os.path.join(SVG, name), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} 64" width="{w}" height="64" role="img" aria-label="NEXO">{icon_inner(bg,fg,dot,plate)}<path d="{d}" fill="{word}"/></svg>\n')
    return w

def make_logos():
    svg_icon("nexo-icono.svg"); svg_icon("nexo-icono-blanco.svg", WHITE, INK, MINT)
    svg_icon("nexo-icono-monocromo-tinta.svg", INK, WHITE, WHITE); svg_icon("nexo-icono-monocromo-blanco.svg", WHITE, INK, INK)
    svg_icon("nexo-icono-sin-placa.svg", INK, INK, MINT, plate=False)
    svg_icon("nexo-icono-maskable.svg", INK, WHITE, MINT, plate=True)
    # maskable: placa a sangre completa y N al 60 %
    open(os.path.join(SVG, "nexo-icono-maskable.svg"), "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="512" height="512"><rect width="64" height="64" fill="{INK}"/><g transform="translate(12.8 12.8) scale(.6)"><path d="M19 46V18l26 28V18" fill="none" stroke="{WHITE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="45" cy="18" r="5.5" fill="{MINT}"/></g></svg>\n')
    svg_horizontal("nexo-logo.svg"); svg_horizontal("nexo-logo-oscuro.svg", WHITE, INK, MINT, WHITE)
    svg_horizontal("nexo-logo-monocromo-tinta.svg", INK, WHITE, WHITE, INK); svg_horizontal("nexo-logo-monocromo-blanco.svg", WHITE, INK, INK, WHITE)

def to_png():
    import cairosvg
    for n, sizes in {"nexo-icono": (16, 32, 48, 64, 128, 180, 192, 256, 512, 1024), "nexo-icono-blanco": (512,), "nexo-icono-maskable": (192, 512)}.items():
        for s in sizes: cairosvg.svg2png(url=os.path.join(SVG, n + ".svg"), write_to=os.path.join(PNG, f"{n}-{s}.png"), output_width=s, output_height=s)
    for n in ("nexo-logo", "nexo-logo-oscuro"):
        for wpx in (480, 960, 1920): cairosvg.svg2png(url=os.path.join(SVG, n + ".svg"), write_to=os.path.join(PNG, f"{n}-{wpx}w.png"), output_width=wpx)
    from PIL import Image
    im = Image.open(os.path.join(PNG, "nexo-icono-256.png")); im.save(os.path.join(OUT, "favicon.ico"), sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    shutil.copy(os.path.join(PNG, "nexo-icono-180.png"), os.path.join(PNG, "apple-touch-icon.png"))

def render(name, out_png, px_w):
    w, h, fn = bv.VIS[name]; tmp = tempfile.mkdtemp(); pdf = os.path.join(tmp, "v.pdf")
    c = canvas.Canvas(pdf, pagesize=(w, h)); c.saveState(); fn(c, w, h); c.restoreState(); c.showPage(); c.save()
    dpi = px_w * 72.0 / w
    subprocess.run(["pdftoppm", "-png", "-r", f"{dpi:.2f}", "-singlefile", pdf, out_png[:-4]], check=True)
    shutil.rmtree(tmp)

def make_examples():
    for name, (w, h, fn) in bv.VIS.items():
        if name in ("27-ig-1", "28-ig-2", "29-ig-3", "30-linkedin", "31-avatar", "32-og"): continue
        render(name, os.path.join(EX, name + ".png"), 1500)
    for name, px, fname in [("27-ig-1", 1080, "instagram-post-1.png"), ("28-ig-2", 1080, "instagram-post-2.png"), ("29-ig-3", 1080, "instagram-post-3.png"),
                            ("30-linkedin", 1584, "linkedin-banner.png"), ("31-avatar", 400, "avatar-redes.png"), ("32-og", 1200, "og-image-1200x630.png")]:
        render(name, os.path.join(SOC, fname), px)
    for name in ("27-ig-1", "28-ig-2", "29-ig-3", "30-linkedin", "31-avatar", "32-og"):
        render(name, os.path.join(EX, name + ".png"), 1100)

def signature():
    open(os.path.join(OUT, "firma-mail.html"), "w", encoding="utf-8").write("""<!-- Firma de mail NEXO. Reemplazá los datos y pegala en tu cliente de correo. -->
<table cellpadding="0" cellspacing="0" style="font-family:Inter,Arial,sans-serif;font-size:13px;color:#0B1B3A;border-left:3px solid #12C28D;padding-left:12px">
  <tr><td style="padding-right:12px"><img src="https://TU-DOMINIO/nexo-icono-64.png" width="40" height="40" alt="NEXO" style="display:block;border-radius:10px"></td>
  <td><div style="font-family:'Plus Jakarta Sans',Arial,sans-serif;font-weight:700;font-size:15px">Nombre Apellido</div>
  <div style="color:#5B6785">Rol · NEXO</div>
  <div style="color:#2547E8;font-weight:600;margin-top:2px">Todo tu equipo, en un solo lugar.</div>
  <div style="margin-top:2px">WhatsApp +54 9 000 000 0000 · <a href="mailto:nombre@dominio.com" style="color:#0B1B3A">nombre@dominio.com</a></div></td></tr>
</table>
""")

if __name__ == "__main__":
    make_logos(); to_png(); make_examples(); signature(); print("activos generados en", os.path.abspath(OUT))
