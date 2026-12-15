"""Generate the manga-style SVG images used by the profile README.

The style mirrors https://aminebayar.dev: near-black panels, manga red, Bangers titles,
monospace tags. GitHub strips CSS and web fonts from READMEs, so every styled part is an
SVG with a subset of Bangers embedded in it.

Usage:
    python tools/build_assets.py --font path/to/Bangers-Regular.ttf --avatar path/to/avatar.png
"""

from __future__ import annotations

import argparse
import base64
import io
import math
from pathlib import Path
from xml.sax.saxutils import escape

from fontTools import subset
from fontTools.ttLib import TTFont
from PIL import Image

OUT = Path(__file__).resolve().parent.parent / "assets"

BG = "#0b0d12"
SURFACE = "#12151c"
FG = "#e9ebf0"
MUTED = "#9aa1b0"
LINE = "#262b36"
RED = "#ef3b2d"
YELLOW = "#ffd400"
BORDER = "#c9ccd4"
SANS = "Inter, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', Consolas, 'Courier New', monospace"
MANGA = "Bangers, Impact, sans-serif"


class Manga:
    """Measures and embeds the Bangers font."""

    def __init__(self, path: Path) -> None:
        self.path = path
        self.font = TTFont(path)
        self.upm = self.font["head"].unitsPerEm
        self.cmap = self.font.getBestCmap()
        self.hmtx = self.font["hmtx"]

    def width(self, text: str, size: float) -> float:
        total = 0
        for ch in text:
            glyph = self.cmap.get(ord(ch))
            total += self.hmtx[glyph][0] if glyph else self.upm * 0.5
        return total * size / self.upm

    def face(self, text: str) -> str:
        options = subset.Options()
        options.layout_features = ["kern"]
        sub = subset.Subsetter(options)
        font = TTFont(self.path)
        sub.populate(text="".join(sorted(set(text + " "))))
        sub.subset(font)
        buf = io.BytesIO()
        font.save(buf)
        data = base64.b64encode(buf.getvalue()).decode()
        return f"@font-face{{font-family:Bangers;src:url(data:font/ttf;base64,{data}) format('truetype');}}"


class Svg:
    def __init__(self, manga: Manga, w: int, h: int, title: str) -> None:
        self.m, self.w, self.h, self.title = manga, w, h, title
        self.parts: list[str] = []
        self.manga_text = ""
        self.defs: list[str] = []

    def add(self, s: str) -> None:
        self.parts.append(s)

    def text(self, x, y, s, size, fill=FG, family=SANS, weight=400, anchor="start", extra=""):
        if family == MANGA:
            self.manga_text += s
        self.add(
            f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>'
        )

    def spans(self, x, y, size, pieces, family=SANS, weight=400):
        """One line with several colored pieces: pieces = [(text, color), ...]."""
        inner = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in pieces)
        if family == MANGA:
            self.manga_text += "".join(t for t, _ in pieces)
        self.add(
            f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}">{inner}</text>'
        )

    def save(self, name: str) -> None:
        style = self.m.face(self.manga_text) if self.manga_text else ""
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
            f'width="{self.w}" height="{self.h}" viewBox="0 0 {self.w} {self.h}" role="img">'
            f"<title>{escape(self.title)}</title><defs><style>{style}</style>{''.join(self.defs)}</defs>"
            + "".join(self.parts)
            + "</svg>"
        )
        OUT.mkdir(exist_ok=True)
        (OUT / name).write_text(svg, encoding="utf-8")
        print(f"{name}: {len(svg) / 1024:.0f} KB")


# ---------- shared pieces ----------

def dots(svg: Svg, pid: str) -> str:
    svg.defs.append(
        f'<pattern id="{pid}" width="14" height="14" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1" fill="#ffffff" fill-opacity="0.07"/></pattern>'
    )
    return f"url(#{pid})"


def speed_lines(svg: Svg, cx, cy, r, n=48, opacity=0.06, clip=None):
    lines = []
    for i in range(n):
        a = 2 * math.pi * i / n
        lines.append(f"M{cx:.1f} {cy:.1f}L{cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f}")
    clip_attr = f' clip-path="url(#{clip})"' if clip else ""
    svg.add(f'<path d="{"".join(lines)}" stroke="#ffffff" stroke-opacity="{opacity}" stroke-width="2"{clip_attr}/>')


def panel(svg: Svg, x, y, w, h, fill=SURFACE, shadow=6):
    svg.add(f'<rect x="{x + shadow}" y="{y + shadow}" width="{w}" height="{h}" fill="#5b6170"/>')
    svg.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{BORDER}" stroke-width="2"/>')


def chip(svg: Svg, x, y, label, size=11):
    w = len(label) * size * 0.6 + 14
    svg.add(f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{size + 11}" fill="none" stroke="{BORDER}" stroke-width="1.2"/>')
    svg.text(x + 7, y + size + 4.5, label, size, FG, MONO, 500)
    return w


def chips(svg: Svg, x, y, labels, max_x, size=11, gap=7):
    cx, cy = x, y
    for label in labels:
        w = len(label) * size * 0.6 + 14
        if cx + w > max_x:
            cx, cy = x, cy + size + 18
        chip(svg, cx, cy, label, size)
        cx += w + gap
    return cy + size + 11


# ---------- hero ----------

def hero(m: Manga, avatar: Path) -> None:
    W, H = 840, 430
    s = Svg(m, W, H, "Mohamed Amine Bayar, AI Engineer at ESPRIT. Looking for a 6-month PFE internship from February 2027.")
    s.add(f'<rect width="{W}" height="{H}" fill="{BG}"/>')
    px, py, pw, ph = 8, 8, W - 22, H - 22
    panel(s, px, py, pw, ph, fill=SURFACE)
    s.add(f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{dots(s, "d")}"/>')
    split = 440

    # right side: speed lines, red sun, avatar
    s.defs.append(f'<clipPath id="r"><rect x="{split}" y="{py + 1}" width="{px + pw - split - 1}" height="{ph - 2}"/></clipPath>')
    cx, cy = split + (px + pw - split) / 2, 190
    speed_lines(s, cx, cy, 520, n=64, opacity=0.08, clip="r")
    s.add(f'<circle cx="{cx}" cy="{cy}" r="150" fill="{RED}" clip-path="url(#r)"/>')
    im = Image.open(avatar).convert("RGBA")
    im = im.crop(im.getbbox())
    tw = 330
    im = im.resize((tw, round(im.height * tw / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im = im.quantize(colors=200, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG)
    im.save(buf, "PNG", optimize=True)
    b64 = base64.b64encode(buf.getvalue()).decode()
    s.add(
        f'<image x="{cx - tw / 2}" y="{py + 34}" width="{tw}" height="{im.height}" clip-path="url(#r)" '
        f'xlink:href="data:image/png;base64,{b64}" href="data:image/png;base64,{b64}"/>'
    )
    s.add(f'<line x1="{split}" y1="{py}" x2="{split}" y2="{py + ph}" stroke="{BORDER}" stroke-width="2"/>')
    # VOL. 01 sticker
    sx, sy = px + pw - 92, py + 26
    s.add(f'<g transform="rotate(-8 {sx + 36} {sy + 17})">'
          f'<rect x="{sx + 3}" y="{sy + 3}" width="74" height="34" fill="#000" fill-opacity="0.5"/>'
          f'<rect x="{sx}" y="{sy}" width="74" height="34" fill="{YELLOW}" stroke="#111" stroke-width="2"/>')
    s.text(sx + 37, sy + 25, "VOL. 01", 20, "#111", MANGA, anchor="middle")
    s.add("</g>")

    # left side: name, tag, speech bubble, links
    lx = 44
    s.text(lx, 118, "MOHAMED", 66, FG, MANGA)
    s.text(lx, 176, "AMINE", 66, FG, MANGA)
    s.add(f'<text x="{lx + 4}" y="{246}" font-family="{MANGA}" font-size="84" fill="#000" fill-opacity="0.55">BAYAR</text>')
    s.text(lx, 242, "BAYAR", 84, RED, MANGA)
    s.manga_text += "BAYAR"

    tag = "AI ENGINEER · ESPRIT"
    tw2 = m.width(tag, 22) + 26
    s.add(f'<g transform="rotate(-2 {lx} 280)"><rect x="{lx}" y="262" width="{tw2:.0f}" height="36" fill="{FG}" stroke="#000" stroke-width="2"/>')
    s.text(lx + 13, 288, tag, 22, "#111", MANGA)
    s.add("</g>")

    bx, by, bw, bh = lx, 316, 360, 64
    s.add(f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="26" fill="{BG}" stroke="{FG}" stroke-width="2.5"/>')
    s.add(f'<path d="M{bx + 34} {by + bh - 1.5} L{bx + 30} {by + bh + 16} L{bx + 52} {by + bh - 1.5} Z" fill="{BG}" stroke="{FG}" stroke-width="2.5" stroke-linejoin="round"/>')
    s.add(f'<rect x="{bx + 33}" y="{by + bh - 4}" width="18" height="5" fill="{BG}"/>')
    s.spans(bx + 22, by + 27, 15.5, [("Looking for a 6-month PFE internship!", FG)], SANS, 600)
    s.spans(bx + 22, by + 48, 15.5, [("from February 2027", RED)], SANS, 700)

    s.text(lx + 72, 404, "NABEUL, TUNISIA  ·  AMINEBAYAR.DEV", 12, MUTED, MONO, 500)
    s.save("hero.svg")


# ---------- chapter header ----------

INK = "#0e1014"
LIGHT_MUTED = "#5b6170"


def chapter(m: Manga, num: str, title: str, name: str, light: bool = False) -> None:
    W, H = 840, 76
    text_c = INK if light else FG
    s = Svg(m, W, H, f"Chapter {num}: {title}")
    label = f"CHAPTER {num}"
    lw = len(label) * 12 * 0.6 + 20
    s.add(f'<rect x="2" y="38" width="{lw:.0f}" height="24" fill="{text_c}"/>')
    s.text(12, 55, label, 12, FG if light else "#111", MONO, 700)
    tx = lw + 16
    s.text(tx, 62, title.upper(), 52, text_c, MANGA)
    lx = tx + m.width(title.upper(), 52) + 18
    s.add(f'<rect x="{lx:.0f}" y="54" width="{W - lx - 2:.0f}" height="5" fill="{RED}"/>')
    s.save(name)


# ---------- project cards ----------

def card(m: Manga, name, ep, year, title_lines, tagline, stats, tags, footer, w=840, h=330, badge=None):
    s = Svg(m, w, h, f"{ep}: {' '.join(title_lines)}. {tagline}")
    panel(s, 2, 2, w - 12, h - 12)
    s.defs.append(f'<clipPath id="c"><rect x="3" y="3" width="{w - 14}" height="{h - 14}"/></clipPath>')
    speed_lines(s, w * 0.62, h * 0.35, w * 1.2, n=56, opacity=0.035, clip="c")
    x = 30
    ew = len(ep) * 11 * 0.6 + 14
    s.add(f'<rect x="{x}" y="26" width="{ew:.0f}" height="20" fill="{RED}"/>')
    s.text(x + 7, 40, ep, 11, FG, MONO, 700)
    s.text(x + ew + 10, 40, year, 11, MUTED, MONO, 500)
    if badge:
        bw = len(badge) * 10 * 0.6 + 16
        s.add(f'<rect x="{w - 40 - bw:.0f}" y="24" width="{bw:.0f}" height="22" fill="{YELLOW}" stroke="#111" stroke-width="1.5"/>')
        s.text(w - 40 - bw + 8, 39, badge, 10, "#111", MONO, 700)
    y = 92
    size = 52 if w > 600 else 42
    for line in title_lines:
        s.text(x, y, line.upper(), size, FG, MANGA)
        y += size * 0.95
    y += 4
    s.text(x, y, tagline, 16, "#c4c8d2", SANS, 500)
    y += 44
    sx = x
    for value, label in stats:
        s.text(sx, y, value, 34, RED, MANGA)
        s.text(sx, y + 18, label, 11.5, MUTED, SANS, 500)
        sx += max(m.width(value, 34), len(label) * 11.5 * 0.5) + 34
    y += 42
    chips(s, x, y, tags, w - 40)
    s.text(w - 40, h - 30, footer, 12, FG, MONO, 700, anchor="end")
    s.save(name)


# ---------- journey ----------

def journey(m: Manga, light: bool = False) -> None:
    text_c, muted, body_c = (INK, LIGHT_MUTED, "#3a3f4b") if light else (FG, MUTED, "#c4c8d2")
    items = [
        ("AI ENGINEERING INTERN", "ESPRIT · Jun – Aug 2026", "LangGraph agents that re-route ER patients in real time: −20% simulated wait."),
        ("AI IMMERSION INTERN", "ESPRIT · Jul – Aug 2025", "CNN defect detection at 92% accuracy, explained with SHAP and Grad-CAM; RAG over Eurocode."),
        ("ODOO DEVELOPER INTERN", "WeDo Consult · Feb – Jul 2023", "Maintenance management system in Odoo ERP, used by 30 people."),
        ("TRAINING ARC", "ESPRIT · AI Engineering · 2024 – now", "Machine learning, deep learning, NLP, computer vision, MLOps."),
    ]
    W, row = 840, 86
    H = 24 + row * len(items)
    s = Svg(m, W, H, "Journey: AI Engineering Intern at ESPRIT (2026), AI Immersion Intern at ESPRIT (2025), Odoo Developer Intern at WeDo Consult (2023), AI Engineering degree at ESPRIT.")
    lx = 22
    s.add(f'<rect x="{lx - 1.5}" y="20" width="3" height="{H - 50}" fill="{"#c9ccd4" if light else LINE}"/>')
    for i, (role, meta, line) in enumerate(items):
        y = 24 + i * row
        s.add(f'<rect x="{lx - 8}" y="{y + 6}" width="16" height="16" fill="{RED if i < 3 else YELLOW}" stroke="{INK if light else FG}" stroke-width="2" transform="rotate(45 {lx} {y + 14})"/>')
        s.text(lx + 26, y + 26, role, 30, text_c, MANGA)
        rw = m.width(role, 30)
        s.text(lx + 26 + rw + 14, y + 24, meta, 12, muted, MONO, 500)
        s.text(lx + 26, y + 52, line, 15, body_c, SANS, 400)
    s.save("journey-light.svg" if light else "journey.svg")


# ---------- abilities ----------

def abilities(m: Manga) -> None:
    groups = [
        ("AI & LLM SYSTEMS", ["LangGraph", "LangChain", "RAG", "FAISS", "pgvector", "BM25", "TensorFlow / Keras", "Scikit-learn", "SHAP", "Grad-CAM"]),
        ("MLOPS & DEPLOYMENT", ["Docker", "MLflow", "Airflow", "Kubernetes", "GitHub Actions", "CI/CD"]),
        ("LANGUAGES", ["Python", "TypeScript", "Java", "SQL", "PHP", "JavaScript"]),
        ("DATA & APPS", ["FastAPI", "Streamlit", "Next.js", "React", "Spring Boot", "Angular", "Pandas"]),
        ("DATABASES", ["PostgreSQL", "MySQL", "SQLite", "MongoDB"]),
        ("WAYS OF WORKING", ["Eval-first", "Agile (Scrum)", "Git", "REST APIs", "OOP"]),
    ]
    W, colw, gap = 840, 409, 10
    s = Svg(m, W, 10, "Abilities: AI and LLM systems, MLOps, languages, data and apps, databases, ways of working.")
    ys = [2, 2]
    for i, (title, tags) in enumerate(groups):
        col = i % 2
        x, y = col * (colw + gap) + 2, ys[col]
        start = len(s.parts)
        s.text(x + 20, y + 40, title, 26, FG, MANGA)
        s.add(f'<rect x="{x + 20}" y="{y + 48}" width="36" height="4" fill="{RED}"/>')
        bottom = chips(s, x + 20, y + 64, tags, x + colw - 20)
        h = bottom - y + 20
        s.parts.insert(start, f'<rect x="{x + 5}" y="{y + 5}" width="{colw - 6}" height="{h}" fill="#5b6170"/>'
                              f'<rect x="{x}" y="{y}" width="{colw - 6}" height="{h}" fill="{SURFACE}" stroke="{BORDER}" stroke-width="2"/>')
        ys[col] = y + h + 16
    s.h = max(ys) - 6
    s.save("abilities.svg")


# ---------- final chapter ----------

def final(m: Manga) -> None:
    W, H = 840, 210
    s = Svg(m, W, H, "Final chapter: Let's build something together! Open to a 6-month end-of-studies internship from February 2027.")
    panel(s, 2, 2, W - 12, H - 12, fill=SURFACE)
    s.add(f'<rect x="3" y="3" width="{W - 14}" height="{H - 14}" fill="{dots(s, "f")}"/>')
    s.defs.append(f'<clipPath id="c"><rect x="3" y="3" width="{W - 14}" height="{H - 14}"/></clipPath>')
    speed_lines(s, W / 2, H / 2, 700, n=72, opacity=0.05, clip="c")
    line1, line2 = "LET'S BUILD SOMETHING ", "TOGETHER!"
    w1, w2 = m.width(line1, 58), m.width(line2, 58)
    x0 = (W - 10 - (w1 + w2)) / 2
    s.text(x0, 100, line1, 58, FG, MANGA)
    s.text(x0 + w1, 100, line2, 58, RED, MANGA)
    s.text((W - 10) / 2, 140, "Open to a 6-month end-of-studies internship · from February 2027", 16, "#c4c8d2", SANS, 500, anchor="middle")
    s.save("final.svg")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--font", type=Path, required=True)
    ap.add_argument("--avatar", type=Path, required=True)
    a = ap.parse_args()
    m = Manga(a.font)
    hero(m, a.avatar)
    chapter(m, "01", "Side quests", "ch-side-quests.svg")
    chapter(m, "02", "Journey", "ch-journey.svg")
    chapter(m, "03", "Abilities", "ch-abilities.svg")
    chapter(m, "04", "Final chapter", "ch-final.svg")
    for num, title, nm in [("01", "Side quests", "ch-side-quests"), ("02", "Journey", "ch-journey"),
                           ("03", "Abilities", "ch-abilities"), ("04", "Final chapter", "ch-final")]:
        chapter(m, num, title, f"{nm}-light.svg", light=True)
    card(m, "ep07-clinical-trial-matcher.svg", "EP.07", "2026", ["Clinical Trial Matcher"],
         "Matches patients to clinical trials, with proof.",
         [("100%", "evidence quotes verified verbatim"), ("0.553", "nDCG@10 after re-ranking"), ("8,930", "trials in the eval corpus")],
         ["Python", "LangGraph", "FastAPI", "Streamlit", "Postgres + pgvector", "BM25"], "VIEW ON GITHUB →")
    card(m, "ep08-footage-finder.svg", "EP.08", "2026", ["Footage", "Finder"],
         "From script to stock-footage video.", [("SCRIPT → MP4", "end to end, on your machine")],
         ["Python", "FastAPI", "LLMs", "FFmpeg"], "VIEW ON GITHUB →", w=414, h=360)
    card(m, "ep09-episodle.svg", "EP.09", "2026", ["Episodle"],
         "Guess the TV show from 6 screenshots.", [("~250", "curated TV shows")],
         ["Next.js", "React", "TypeScript", "Tailwind CSS", "Cloudflare"], "PLAY IT →", w=414, h=360, badge="JUST FOR FUN")
    journey(m)
    journey(m, light=True)
    abilities(m)
    final(m)


if __name__ == "__main__":
    main()
