#!/usr/bin/env python3
"""Genera los PDF de NEXO a partir de los .md (../md) y los escribe en ../pdf."""
import os, re, sys, html
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle,
                                Preformatted, KeepTogether, HRFlowable, Flowable)
from reportlab.platypus.tableofcontents import TableOfContents
import config as C
from brand_visuals import VIS, VisFlowable

HERE = os.path.dirname(os.path.abspath(__file__))
MD_DIR = os.path.join(HERE, "..", "md")
OUT_DIR = os.path.join(HERE, "..", "pdf")
FD = os.path.join(HERE, "fonts")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------- fuentes ----------
def reg(name, f): pdfmetrics.registerFont(TTFont(name, os.path.join(FD, f)))
reg("PJS", "PJS-Regular.ttf"); reg("PJS-B", "PJS-Bold.ttf"); reg("PJS-XB", "PJS-ExtraBold.ttf")
reg("Inter", "Inter-Regular.ttf"); reg("Inter-SB", "Inter-SemiBold.ttf"); reg("Inter-B", "Inter-Bold.ttf")
reg("Inter-I", "Inter-Italic.ttf"); reg("Inter-BI", "Inter-BoldItalic.ttf")
reg("Mono", "DejaVuSansMono.ttf"); reg("Mono-B", "DejaVuSansMono-Bold.ttf")
reg("DJ", "DejaVuSans.ttf"); reg("DJ-B", "DejaVuSans-Bold.ttf")
pdfmetrics.registerFontFamily("Inter", normal="Inter", bold="Inter-B", italic="Inter-I", boldItalic="Inter-BI")
pdfmetrics.registerFontFamily("Mono", normal="Mono", bold="Mono-B", italic="Mono", boldItalic="Mono-B")
pdfmetrics.registerFontFamily("DJ", normal="DJ", bold="DJ-B", italic="DJ", boldItalic="DJ-B")

# ---------- paleta ----------
INK = colors.HexColor("#0B1B3A"); BLUE = colors.HexColor("#2547E8"); BLUED = colors.HexColor("#1B35B8")
MINT = colors.HexColor("#12C28D"); MIST = colors.HexColor("#F5F7FB"); LINE = colors.HexColor("#E3E8F2")
SLATE = colors.HexColor("#5B6785"); WHITE = colors.white
BLUEL = colors.HexColor("#E8ECFF"); MINTBG = colors.HexColor("#E3F7F0"); MINTFG = colors.HexColor("#087A58")

PAGE_W, PAGE_H = A4
ML = MR = 20 * mm

# ---------- logo ----------
def draw_logo_icon(c, x, y, size, dark_bg=False):
    """Dibuja el ícono (x,y = esquina inferior izquierda)."""
    s = size / 64.0
    c.saveState()
    c.setFillColor(WHITE if dark_bg else INK)
    c.roundRect(x, y, size, size, 16 * s, stroke=0, fill=1)
    p = c.beginPath()
    def pt(px, py): return (x + px * s, y + (64 - py) * s)
    p.moveTo(*pt(19, 46)); p.lineTo(*pt(19, 18)); p.lineTo(*pt(45, 46)); p.lineTo(*pt(45, 18))
    c.setStrokeColor(INK if dark_bg else WHITE); c.setLineWidth(6 * s)
    c.setLineCap(1); c.setLineJoin(1)
    c.drawPath(p, stroke=1, fill=0)
    c.setFillColor(MINT); cx, cy = pt(45, 18); c.circle(cx, cy, 5.5 * s, stroke=0, fill=1)
    c.restoreState()

def draw_logo_h(c, x, y, h, dark_bg=False):
    draw_logo_icon(c, x, y, h, dark_bg)
    c.saveState(); c.setFillColor(WHITE if dark_bg else INK)
    c.setFont("PJS-XB", h * 0.60); c.drawString(x + h * 1.28, y + h * 0.22, "NEXO"); c.restoreState()

# ---------- estilos ----------
def make_styles(base):
    S = {}
    S["body"] = ParagraphStyle("body", fontName="Inter", fontSize=base, leading=base * 1.5, textColor=INK, spaceAfter=base * 0.55, alignment=TA_LEFT)
    S["h1"] = ParagraphStyle("h1", fontName="PJS-XB", fontSize=base * 2.0, leading=base * 2.4, textColor=INK, spaceBefore=base * 1.2, spaceAfter=base * 0.6)
    S["h2"] = ParagraphStyle("h2", fontName="PJS-B", fontSize=base * 1.5, leading=base * 1.9, textColor=INK, spaceBefore=base * 1.4, spaceAfter=base * 0.5, keepWithNext=1)
    S["h3"] = ParagraphStyle("h3", fontName="PJS-B", fontSize=base * 1.15, leading=base * 1.5, textColor=BLUE, spaceBefore=base * 1.0, spaceAfter=base * 0.35, keepWithNext=1)
    S["h4"] = ParagraphStyle("h4", fontName="Inter-B", fontSize=base * 1.0, leading=base * 1.4, textColor=INK, spaceBefore=base * 0.7, spaceAfter=base * 0.25, keepWithNext=1)
    S["li"] = ParagraphStyle("li", parent=S["body"], spaceAfter=base * 0.25, leftIndent=14, bulletIndent=3)
    S["cell"] = ParagraphStyle("cell", fontName="Inter", fontSize=base * 0.82, leading=base * 1.15, textColor=INK)
    S["cellh"] = ParagraphStyle("cellh", fontName="Inter-B", fontSize=base * 0.82, leading=base * 1.15, textColor=WHITE)
    S["quote"] = ParagraphStyle("quote", parent=S["body"], textColor=INK, spaceAfter=0)
    S["toc1"] = ParagraphStyle("toc1", fontName="Inter-B", fontSize=base, leading=base * 1.6, textColor=INK, leftIndent=0, spaceBefore=3)
    S["toc2"] = ParagraphStyle("toc2", fontName="Inter", fontSize=base * 0.92, leading=base * 1.45, textColor=SLATE, leftIndent=14)
    return S

# ---------- inline markdown ----------
def inline(text, mono_bg=True):
    codes = []
    def stash(m):
        codes.append(m.group(1)); return f"\x00{len(codes)-1}\x00"
    t = re.sub(r"`([^`]+)`", stash, text)
    t = html.escape(t, quote=False)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" color="#2547E8"><u>\1</u></a>', t)
    t = re.sub(r"~~(.+?)~~", r"<strike>\1</strike>", t)
    t = re.sub(r"\*\*\*(.+?)\*\*\*", r"<b><i>\1</i></b>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?![\*\w])", r"<i>\1</i>", t)
    def unstash(m):
        c = html.escape(codes[int(m.group(1))], quote=False)
        return f'<font name="Mono" size="8.3" color="#1B35B8" backColor="#EEF1FA">&nbsp;{c}&nbsp;</font>'
    t = re.sub(r"\x00(\d+)\x00", unstash, t)
    t = t.replace("\u2610", '<font name="DJ">\u2610</font>')
    return t

def sub_contact(text):
    return text.replace(C.DEFAULT_EMAIL, C.EMAIL).replace(C.DEFAULT_WHATSAPP, C.WHATSAPP)

# ---------- markdown -> bloques ----------
def parse_md(text):
    lines = text.replace("\r\n", "\n").split("\n")
    i = 0; blocks = []
    def is_table_sep(s): return bool(re.match(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$", s))
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            lang = ln.strip()[3:].strip(); i += 1; buf = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            i += 1; blocks.append(("code", lang, "\n".join(buf))); continue
        mi = re.match(r"^!\[(.*?)\]\((.*?)\)\s*$", ln.strip())
        if mi: blocks.append(("img", mi.group(1), mi.group(2))); i += 1; continue
        if re.match(r"^\s*-{3,}\s*$", ln): blocks.append(("hr",)); i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", ln)
        if m: blocks.append(("h", len(m.group(1)), m.group(2).strip())); i += 1; continue
        if "|" in ln and i + 1 < len(lines) and is_table_sep(lines[i + 1]):
            hdr = split_row(ln); aligns = [("c" if r.strip().startswith(":") and r.strip().endswith(":") else "r" if r.strip().endswith(":") else "l") for r in split_row(lines[i + 1])]
            i += 2; rows = []
            while i < len(lines) and "|" in lines[i] and lines[i].strip():
                rows.append(split_row(lines[i])); i += 1
            blocks.append(("table", hdr, aligns, rows)); continue
        if ln.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(re.sub(r"^>\s?", "", lines[i])); i += 1
            blocks.append(("quote", " ".join(b.strip() for b in buf if b.strip()))); continue
        m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", ln)
        if m:
            items = []
            while i < len(lines):
                m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)$", lines[i])
                if m:
                    items.append([len(m.group(1)) // 2, m.group(2), m.group(3)]); i += 1
                elif lines[i].strip() and lines[i].startswith("  ") and items:
                    items[-1][2] += " " + lines[i].strip(); i += 1
                else: break
            blocks.append(("list", items)); continue
        if not ln.strip(): i += 1; continue
        buf = [ln]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,4}\s|```|\s*([-*]|\d+\.)\s|>|\s*-{3,}\s*$)", lines[i]) and not ("|" in lines[i] and i + 1 < len(lines) and is_table_sep(lines[i + 1])):
            buf.append(lines[i]); i += 1
        blocks.append(("p", " ".join(b.strip() for b in buf)))
    return blocks

def split_row(s):
    s = s.strip()
    if s.startswith("|"): s = s[1:]
    if s.endswith("|"): s = s[:-1]
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", s)]

# ---------- flowables ----------
class Bar(Flowable):
    def __init__(self, w=36, h=3, color=MINT): super().__init__(); self.w, self.h, self.color = w, h, color; self.width, self.height = w, h + 4
    def draw(self):
        self.canv.setFillColor(self.color); self.canv.roundRect(0, 2, self.w, self.h, 1.5, stroke=0, fill=1)
    keepWithNext = 1

def wrap_code(code, limit):
    out = []
    for ln in code.split("\n"):
        ln = ln.replace("\t", "    ")
        if len(ln) <= limit: out.append(ln); continue
        indent = len(ln) - len(ln.lstrip()); pad = " " * (indent + 2)
        first = True
        while len(ln) > limit:
            cut = ln.rfind(" ", indent + 10, limit)
            if cut == -1: cut = limit
            out.append(ln[:cut]); ln = pad + ln[cut:].lstrip(); first = False
        out.append(ln)
    return "\n".join(out)

def build_story(blocks, S, base, cfg_style, width):
    story = []; heads = []
    avail = width
    seen_title = False
    for b in blocks:
        k = b[0]
        if k == "h":
            lvl, txt = b[1], b[2]
            if lvl == 1 and not seen_title:
                seen_title = True; heads.append(("title", txt)); continue
            style = S["h%d" % lvl]
            if lvl == 1:
                if cfg_style == "doc" and len(story) > 0: story.append(PageBreak())
                p = Paragraph(inline(txt), style); p._toc = (0, txt); story.append(p)
                story.append(Bar(48, 3)); story.append(Spacer(1, 4))
            elif lvl == 2:
                p = Paragraph(inline(txt), style); p._toc = (1, txt); story.append(p)
                story.append(Bar(28, 2.4, MINT))
            else:
                story.append(Paragraph(inline(txt), style))
        elif k == "p":
            story.append(Paragraph(inline(sub_contact(b[1])), S["body"]))
        elif k == "img":
            stem = os.path.splitext(os.path.basename(b[2]))[0]
            if stem in VIS: story.append(VisFlowable(stem, avail, re.sub(r"[*`]", "", b[1])))
        elif k == "hr":
            story.append(Spacer(1, base * 0.4)); story.append(HRFlowable(width="100%", thickness=0.6, color=LINE, spaceBefore=2, spaceAfter=base * 0.6))
        elif k == "list":
            for lvl, mark, txt in b[1]:
                chk = re.match(r"^\[( |x|X)\]\s+(.*)$", txt)
                bullet = "\u2022" if mark in ("-", "*") else mark
                if lvl: bullet = "\u2013" if mark in ("-", "*") else mark
                fontn = None
                if chk:
                    bullet = "\u2610" if chk.group(1) == " " else "\u2611"; txt = chk.group(2); fontn = "DJ"
                st = ParagraphStyle("li%d" % lvl, parent=S["li"], leftIndent=14 + lvl * 14, bulletIndent=3 + lvl * 14,
                                    bulletFontName=fontn or ("Inter-B" if mark not in ("-", "*") else "Inter"), bulletColor=BLUE if not chk else INK)
                story.append(Paragraph(inline(sub_contact(txt)), st, bulletText=bullet))
            story.append(Spacer(1, base * 0.3))
        elif k == "quote":
            para = Paragraph(inline(sub_contact(b[1])), S["quote"])
            t = Table([[para]], colWidths=[avail])
            t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), MINTBG), ("LINEBEFORE", (0, 0), (0, -1), 3, MINT),
                                   ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                                   ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
            story.append(t); story.append(Spacer(1, base * 0.7))
        elif k == "code":
            lang, code = b[1], b[2]
            size = 7.0; limit = int((avail - 16) / (size * 0.602))
            title = None
            if lang == "mermaid": title = "Diagrama (código Mermaid; se renderiza en la versión Markdown)"
            txt = wrap_code(code, limit)
            pre = Preformatted(txt, ParagraphStyle("code", fontName="Mono", fontSize=size, leading=size * 1.38, textColor=INK,
                                                   backColor=MIST, borderColor=LINE, borderWidth=0.6, borderPadding=(6, 6, 6, 6), leftIndent=6, rightIndent=6, spaceBefore=6, spaceAfter=10))
            if title:
                story.append(Paragraph(f'<font color="#5B6785" size="{base*0.8}">{title}</font>', S["body"]))
            story.append(Spacer(1, 3)); story.append(pre)
        elif k == "table":
            story.append(make_table(b[1], b[2], b[3], S, avail)); story.append(Spacer(1, base * 0.8))
    return story, heads

def make_table(hdr, aligns, rows, S, avail):
    n = len(hdr)
    rows = [(r + [""] * n)[:n] for r in rows]
    def cellp(t, st, al):
        t = sub_contact(t).replace("\u2713", "Sí")
        return Paragraph(inline(t), ParagraphStyle("c", parent=st, alignment={"c": TA_CENTER, "l": TA_LEFT, "r": TA_LEFT}[al]))
    data = [[cellp(h, S["cellh"], aligns[j] if j < len(aligns) else "l") for j, h in enumerate(hdr)]]
    for r in rows: data.append([cellp(c, S["cell"], aligns[j] if j < len(aligns) else "l") for j, c in enumerate(r)])
    weights = []
    for j in range(n):
        lens = [len(re.sub(r"[*`]", "", hdr[j]))] + [len(re.sub(r"[*`]", "", r[j])) for r in rows]
        mx = max(lens); avg = sum(lens) / len(lens)
        weights.append(max(5.0, min(0.5 * avg + 0.5 * min(mx, 70), 60)))
    tw = sum(weights); widths = [avail * w / tw for w in weights]
    def longest_word(j):
        ws = re.findall(r"\S+", re.sub(r"[*`]", "", " ".join([hdr[j]] + [r[j] for r in rows])))
        return max([len(w) for w in ws] + [3]) * 6.4 + 12
    widths = [max(w, min(longest_word(j), avail * 0.4)) for j, w in enumerate(widths)]; sc = avail / sum(widths); widths = [w * sc for w in widths]
    t = Table(data, colWidths=widths, repeatRows=1)
    ts = [("BACKGROUND", (0, 0), (-1, 0), INK), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
          ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
          ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE), ("BOX", (0, 0), (-1, -1), 0.6, LINE)]
    for r in range(1, len(data)):
        if r % 2 == 0: ts.append(("BACKGROUND", (0, r), (-1, r), MIST))
    t.setStyle(TableStyle(ts))
    return t


# ---------- piezas visuales del manual de marca ----------
class LogoShowcase(Flowable):
    def __init__(self, w): super().__init__(); self.width = w; self.height = 120
    def draw(self):
        c = self.canv; w = self.width
        c.setFillColor(MIST); c.setStrokeColor(LINE); c.roundRect(0, 0, w * 0.5 - 4, 112, 10, stroke=1, fill=1)
        draw_logo_h(c, 22, 40, 34)
        c.setFont("Inter", 7.5); c.setFillColor(SLATE); c.drawString(22, 14, "Principal (fondos claros)")
        c.setFillColor(INK); c.roundRect(w * 0.5 + 4, 0, w * 0.5 - 4, 112, 10, stroke=0, fill=1)
        draw_logo_h(c, w * 0.5 + 26, 40, 34, dark_bg=True)
        c.setFont("Inter", 7.5); c.setFillColor(colors.HexColor("#B8C4E0")); c.drawString(w * 0.5 + 26, 14, "Versión oscura (fondos Tinta / Azul)")

class Swatches(Flowable):
    def __init__(self, w): super().__init__(); self.width = w; self.height = 3 * 62 + 8
    def draw(self):
        c = self.canv; w = self.width
        groups = [
            [("Tinta", "#0B1B3A", WHITE), ("Azul Nexo", "#2547E8", WHITE), ("Azul Profundo", "#1B35B8", WHITE), ("Menta", "#12C28D", INK)],
            [("Blanco", "#FFFFFF", INK), ("Niebla", "#F5F7FB", INK), ("Borde", "#E3E8F2", INK), ("Pizarra", "#5B6785", WHITE)],
            [("Éxito", "#E3F7F0", MINTFG), ("Atención", "#FFF4DB", colors.HexColor("#8A5300")), ("Error", "#FDECEC", colors.HexColor("#B3262E")), ("Información", "#E8ECFF", BLUE)],
        ]
        gap = 8; sw = (w - 3 * gap) / 4
        for r, g in enumerate(groups):
            y = self.height - (r + 1) * 62 + 2
            for i, (n, hx, fg) in enumerate(g):
                x = i * (sw + gap)
                c.setFillColor(colors.HexColor(hx)); c.setStrokeColor(LINE); c.roundRect(x, y, sw, 54, 8, stroke=1, fill=1)
                c.setFillColor(fg); c.setFont("Inter-B", 8.5); c.drawString(x + 8, y + 32, n)
                c.setFont("Mono", 7.5); c.drawString(x + 8, y + 18, hx)

class TypeSpecimen(Flowable):
    def __init__(self, w): super().__init__(); self.width = w; self.height = 96
    def draw(self):
        c = self.canv; w = self.width
        c.setFillColor(MIST); c.setStrokeColor(LINE); c.roundRect(0, 0, w, 90, 10, stroke=1, fill=1)
        c.setFillColor(INK); c.setFont("PJS-XB", 30); c.drawString(16, 52, "Aa")
        c.setFont("PJS-XB", 12.5); c.drawString(66, 60, "Plus Jakarta Sans")
        c.setFont("Inter", 8); c.setFillColor(SLATE); c.drawString(66, 46, "ExtraBold · títulos y marca")
        c.setFillColor(INK); c.setFont("Inter", 30); c.drawString(w * 0.55, 52, "Aa")
        c.setFont("Inter-B", 12); c.drawString(w * 0.55 + 54, 60, "Inter")
        c.setFont("Inter", 8); c.setFillColor(SLATE); c.drawString(w * 0.55 + 54, 46, "Regular a Bold · texto e interfaz")
        c.setFillColor(INK); c.setFont("Inter", 10); c.drawString(16, 18, "Horarios, asistencia y solicitudes del equipo: 09:02 · 14:30 · 22:00")

# ---------- documento ----------
class Doc(SimpleDocTemplate):
    def __init__(self, *a, **k):
        self.toc = k.pop("toc", None)
        super().__init__(*a, **k)
        self._key = 0
        self._last = -1
    def beforeDocument(self):
        self._last = -1; self._key = 0
    def afterFlowable(self, fl):
        if isinstance(fl, Paragraph) and hasattr(fl, "_toc"):
            lvl, txt = fl._toc
            key = "h%d" % self._key; self._key += 1
            ol = min(lvl, self._last + 1); self._last = ol
            self.canv.bookmarkPage(key); self.canv.addOutlineEntry(re.sub(r"[*`]", "", txt), key, level=ol, closed=(ol > 0))
            if self.toc is not None: self.notify("TOCEntry", (lvl, re.sub(r"[*`]", "", txt), self.page, key))

def build_one(fname, title, subtitle, style, want_toc, audience):
    src = open(os.path.join(MD_DIR, fname), encoding="utf-8").read()
    blocks = parse_md(src)
    base = 9.6 if style == "doc" else 9.4
    S = make_styles(base)
    width = PAGE_W - ML - MR
    story, heads = build_story(blocks, S, base, style, width)
    out = os.path.join(OUT_DIR, fname.replace(".md", ".pdf"))
    short_title = title
    ver = C.VERSIONS.get(fname, C.VERSION)

    def cover(c, d):
        c.saveState(); c.setFillColor(INK); c.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
        c.setFillColor(MINT); c.rect(0, PAGE_H - 6 * mm, PAGE_W, 6 * mm, stroke=0, fill=1)
        draw_logo_h(c, ML, PAGE_H - 52 * mm, 16 * mm, dark_bg=True)
        # decoracion: nodos conectados
        c.setStrokeColor(colors.HexColor("#1D3566")); c.setLineWidth(1.2)
        pts = [(PAGE_W - 40 * mm, 90 * mm), (PAGE_W - 75 * mm, 62 * mm), (PAGE_W - 30 * mm, 40 * mm), (PAGE_W - 62 * mm, 22 * mm)]
        for a, b2 in [(0, 1), (1, 2), (1, 3), (2, 3)]: c.line(*pts[a], *pts[b2])
        for j, (px, py) in enumerate(pts):
            c.setFillColor(MINT if j == 0 else colors.HexColor("#1D3566")); c.circle(px, py, 4.5 if j == 0 else 3.6, stroke=0, fill=1)
        ty = PAGE_H / 2 + 10 * mm
        c.setFillColor(WHITE)
        words = title.split(); lines = []; cur = ""
        for w in words:
            t = (cur + " " + w).strip()
            if pdfmetrics.stringWidth(t, "PJS-XB", 34) > PAGE_W - ML - MR - 20 * mm and cur: lines.append(cur); cur = w
            else: cur = t
        lines.append(cur)
        for ln in lines:
            c.setFont("PJS-XB", 34); c.drawString(ML, ty, ln); ty -= 40
        c.setFillColor(MINT); c.roundRect(ML, ty + 14, 18 * mm, 1.6 * mm, 0.8 * mm, stroke=0, fill=1)
        c.setFillColor(colors.HexColor("#B8C4E0")); c.setFont("Inter", 13); c.drawString(ML, ty - 14, subtitle)
        c.setFont("Inter", 9.5); c.setFillColor(colors.HexColor("#8FA0C8"))
        meta = f"Versión {ver}  ·  {C.DATE_TEXT}"
        if audience: meta += f"  ·  Para: {audience}"
        c.drawString(ML, 24 * mm, meta)
        c.drawString(ML, 18 * mm, "NEXO · Todo tu equipo, en un solo lugar")
        c.restoreState()

    def later(c, d):
        c.saveState()
        c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(ML, PAGE_H - 14 * mm, PAGE_W - MR, PAGE_H - 14 * mm)
        draw_logo_icon(c, ML, PAGE_H - 12.2 * mm, 5.2 * mm)
        c.setFont("PJS-XB", 8.5); c.setFillColor(INK); c.drawString(ML + 7.2 * mm, PAGE_H - 10.4 * mm, "NEXO")
        c.setFont("Inter", 8); c.setFillColor(SLATE); c.drawRightString(PAGE_W - MR, PAGE_H - 10.4 * mm, short_title)
        c.line(ML, 14 * mm, PAGE_W - MR, 14 * mm)
        c.setFont("Inter", 7.5); c.drawString(ML, 9.5 * mm, f"v{ver} · {C.DATE_TEXT}")
        c.drawRightString(PAGE_W - MR, 9.5 * mm, f"Página {d.page}")
        c.restoreState()

    def brochure_first(c, d):
        c.saveState(); c.setFillColor(INK); c.rect(0, PAGE_H - 36 * mm, PAGE_W, 36 * mm, stroke=0, fill=1)
        c.setFillColor(MINT); c.rect(0, PAGE_H - 36 * mm, PAGE_W, 1.6 * mm, stroke=0, fill=1)
        draw_logo_h(c, ML, PAGE_H - 25 * mm, 13 * mm, dark_bg=True)
        c.setFont("Inter", 9); c.setFillColor(colors.HexColor("#B8C4E0"))
        c.drawRightString(PAGE_W - MR, PAGE_H - 21 * mm, "Horarios · Asistencia · Solicitudes")
        c.restoreState()
    def brochure_later(c, d):
        c.saveState(); c.setFillColor(INK); c.rect(0, PAGE_H - 14 * mm, PAGE_W, 14 * mm, stroke=0, fill=1)
        draw_logo_h(c, ML, PAGE_H - 11 * mm, 7.5 * mm, dark_bg=True); c.restoreState()

    if style == "brochure":
        doc = Doc(out, pagesize=A4, leftMargin=ML, rightMargin=MR, topMargin=44 * mm, bottomMargin=14 * mm,
                  title="NEXO — Folleto", author="NEXO")
        # H1 grande de folleto
        if story and isinstance(story[0], Paragraph): pass
        # primer titulo: se usa como H1 visible
        story = [Paragraph(inline(heads[0][1] if heads else title), ParagraphStyle("bh", fontName="PJS-XB", fontSize=26, leading=30, textColor=INK, spaceAfter=6)), Bar(48, 3), Spacer(1, 4)] + story
        doc.build(story, onFirstPage=brochure_first, onLaterPages=brochure_later)
        return out
    toc = None; front = []
    if want_toc:
        toc = TableOfContents(); toc.levelStyles = [S["toc1"], S["toc2"]]
        toc.dotsMinLevel = 0
    doc = Doc(out, pagesize=A4, leftMargin=ML, rightMargin=MR, topMargin=22 * mm, bottomMargin=20 * mm,
              title=f"NEXO — {title}", author="NEXO", toc=toc)
    front = [PageBreak()]
    if toc is not None:
        front += [Paragraph("Contenido", S["h1"]), Bar(48, 3), Spacer(1, 6), toc, PageBreak()]
    full = front + story
    if toc is not None: doc.multiBuild(full, onFirstPage=cover, onLaterPages=later)
    else: doc.build(full, onFirstPage=cover, onLaterPages=later)
    return out

if __name__ == "__main__":
    only = sys.argv[1:]
    for (f, t, st, sty, toc, aud) in C.DOCS:
        if only and not any(o in f for o in only): continue
        p = build_one(f, t, st, sty, toc, aud); print("OK", os.path.basename(p), round(os.path.getsize(p) / 1024), "KB")
