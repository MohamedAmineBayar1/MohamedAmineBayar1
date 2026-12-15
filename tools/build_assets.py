"""Generate the banner and footer SVGs used by the profile README.

The style mirrors https://aminebayar.dev: near-black panels, manga red, Bangers titles,
monospace tags. GitHub strips CSS and web fonts from READMEs, so every styled part is an
SVG with a subset of Bangers embedded in it.

Usage:
    python tools/build_assets.py --font path/to/Bangers-Regular.ttf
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


# ---------- banner ----------

def banner(m: Manga) -> None:
    W, H = 840, 210
    s = Svg(m, W, H, "Mohamed Amine Bayar, AI Engineer: LLM agents, retrieval and evaluation.")
    panel(s, 2, 2, W - 12, H - 12, fill=SURFACE)
    s.add(f'<rect x="3" y="3" width="{W - 14}" height="{H - 14}" fill="{dots(s, "d")}"/>')
    s.defs.append(f'<clipPath id="c"><rect x="3" y="3" width="{W - 14}" height="{H - 14}"/></clipPath>')
    speed_lines(s, W * 0.82, H * 0.5, 900, n=72, opacity=0.05, clip="c")

    first, last, size = "MOHAMED AMINE ", "BAYAR", 70
    w1, w2 = m.width(first, size), m.width(last, size)
    x0 = (W - 10 - (w1 + w2)) / 2
    s.add(f'<text x="{x0 + w1 + 4}" y="104" font-family="{MANGA}" font-size="{size}" fill="#000" fill-opacity="0.55">{last}</text>')
    s.text(x0, 100, first, size, FG, MANGA)
    s.text(x0 + w1, 100, last, size, RED, MANGA)

    tag = "AI ENGINEER · LLM AGENTS · RETRIEVAL · EVALUATION"
    tw = m.width(tag, 22) + 28
    tx = (W - 10 - tw) / 2
    s.add(f'<g transform="rotate(-1.5 {W / 2} 140)"><rect x="{tx:.0f}" y="122" width="{tw:.0f}" height="36" fill="{FG}" stroke="#000" stroke-width="2"/>')
    s.text(tx + 14, 148, tag, 22, "#111", MANGA)
    s.add("</g>")

    sx, sy = W - 112, 22
    s.add(f'<g transform="rotate(-8 {sx + 37} {sy + 15})">'
          f'<rect x="{sx}" y="{sy}" width="74" height="30" fill="{YELLOW}" stroke="#111" stroke-width="2"/>')
    s.text(sx + 37, sy + 22, "VOL. 01", 18, "#111", MANGA, anchor="middle")
    s.add("</g>")
    s.add(f'<rect x="{W / 2 - 70}" y="176" width="130" height="4" fill="{RED}"/>')
    s.save("banner.svg")


def footer(m: Manga) -> None:
    W, H = 840, 40
    s = Svg(m, W, H, "")
    s.add(f'<rect x="0" y="0" width="{W}" height="{H}" fill="{SURFACE}"/>')
    s.add(f'<rect x="0" y="0" width="{W}" height="4" fill="{RED}"/>')
    s.text(W / 2, 28, "TO BE CONTINUED…", 18, FG, MANGA, anchor="middle")
    s.save("footer.svg")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--font", type=Path, required=True)
    m = Manga(ap.parse_args().font)
    banner(m)
    footer(m)


if __name__ == "__main__":
    main()
