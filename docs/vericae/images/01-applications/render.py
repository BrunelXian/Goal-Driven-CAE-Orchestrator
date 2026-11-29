"""Rebuild Figure 01 with Python 3.9+ and Pillow (WOFF2-enabled FreeType).

    python render.py --lang en --theme light

Translations live in locales/<lang>.json. Locale files may override fonts, type
sizes and layout, and use explicit newlines for preferred line breaks. Add
theme palettes in figure.json. Only the requested variant is written.
"""

import argparse
import base64
from functools import lru_cache
import json
from pathlib import Path
from random import Random
import re
import xml.etree.ElementTree as ET

from PIL import ImageFont
from sketches import SKETCHES

ROOT = Path(__file__).resolve().parent


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def node(parent, tag, **attrs):
    return ET.SubElement(parent, tag, {k.replace("_", "-"): str(v) for k, v in attrs.items()})


def tint(paper, color, amount):
    def channel(i):
        a, b = int(paper[i : i + 2], 16), int(color[i : i + 2], 16)
        return round((1 - amount) * a + amount * b)

    return "#" + "".join(f"{channel(i):02x}" for i in (1, 3, 5))


class Drawing:
    def __init__(self, config, copy, lang, theme):
        self.copy = copy
        self.lay = {**config["layout"], **copy.get("layout", {})}
        self.sizes = {**config["type"], **copy.get("type", {})}
        self.fonts = {**config["fonts"], **copy.get("fonts", {})}
        self.colors = config["themes"][theme]
        self.cards = config["cards"]
        self.column = (
            self.lay["width"]
            - 2 * self.lay["margin"]
            - (self.lay["columns"] - 1) * self.lay["columnGap"]
        ) / self.lay["columns"]
        self.inner = self.column - 2 * self.lay["padding"]
        self.rng = Random(self.lay["seed"])
        self.root = ET.Element(
            "svg",
            {
                "xmlns": "http://www.w3.org/2000/svg",
                "lang": lang,
                "role": "img",
                "aria-labelledby": "title desc",
            },
        )
        node(self.root, "title", id="title").text = copy["title"]
        node(self.root, "desc", id="desc").text = "\n".join(
            " ".join(
                (v["name"], v["question"], v["body"], copy["exampleLabel"], v["example"], v["alt"])
            )
            for v in (copy["cards"][c["id"]] for c in self.cards)
        )
        self.definitions()

    def definitions(self):
        defs = node(self.root, "defs")
        styles, licenses = [], []
        for font in self.fonts.values():
            licenses.append((ROOT / "fonts" / font["license"]).read_text(encoding="utf-8"))
            for weight, face in [(400, "regular"), (700, "bold")]:
                data = base64.b64encode((ROOT / "fonts" / font[face]).read_bytes()).decode("ascii")
                styles.append(
                    f"@font-face{{font-family:'{font['family']}';font-weight:{weight};"
                    f"src:url(data:font/woff2;base64,{data}) format('woff2')}}"
                )
        node(defs, "style").text = "\n".join(styles)
        node(self.root, "metadata").text = "\n\n".join(dict.fromkeys(licenses))
        for color in ["ink", "muted"] + [c["color"] + "Ink" for c in self.cards]:
            m = node(
                defs,
                "marker",
                id="arrow-" + color,
                viewBox="0 0 10 10",
                refX=8,
                refY=5,
                markerWidth=9,
                markerHeight=9,
                markerUnits="userSpaceOnUse",
                orient="auto",
            )
            self.path(m, "M2 1.5 L8 5 L2 8.5", stroke=color, weight=1.7)

    def group(self, parent, transform):
        return node(parent, "g", transform=transform)

    def path(self, parent, d, fill="none", stroke="ink", weight=2, dash=None, end=None):
        attrs = {
            "fill": self.colors.get(fill, fill),
            "stroke": self.colors.get(stroke, stroke),
            "stroke_width": weight,
            "stroke_linecap": "round",
            "stroke_linejoin": "round",
        }
        if dash:
            attrs["stroke_dasharray"] = dash
        if end:
            attrs["marker_end"] = end
        return node(parent, "path", d=d, **attrs)

    def dot(self, parent, x, y, r, fill, stroke, weight):
        return node(
            parent,
            "circle",
            cx=x,
            cy=y,
            r=r,
            fill=self.colors[fill],
            stroke=self.colors[stroke],
            stroke_width=weight,
        )

    def text(
        self, parent, x, y, value, size, family="display", weight=400, color="ink", anchor="start"
    ):
        font = self.fonts[family]
        t = node(
            parent,
            "text",
            x=x,
            y=y,
            font_family=font["family"] + ", " + font["fallback"],
            font_weight=weight,
            font_size=size,
            text_anchor=anchor,
            fill=self.colors[color],
        )
        t.text = value
        return t

    def label(self, g, x, y, value, anchor="start", color="muted", size=None):
        return self.text(
            g, x, y, value, size or self.sizes["annotation"], anchor=anchor, color=color, weight=700
        )

    @lru_cache(maxsize=None)
    def font(self, family, size, weight):
        return ImageFont.truetype(
            str(ROOT / "fonts" / self.fonts[family]["bold" if weight == 700 else "regular"]),
            round(size * 4),
        )

    def measure(self, value, size, family="body", weight=400):
        return self.font(family, size, weight).getlength(value) / 4

    def wrap(self, value, width, size):
        lines = []
        for paragraph in value.splitlines():
            # Split at spaces and between CJK ideographs/kana, preserving the
            # original spacing. Locale editors can also supply explicit breaks.
            tokens = re.findall(
                r"[\u3040-\u30ff\u3400-\u9fff]|[^\s\u3040-\u30ff\u3400-\u9fff]+|\s+", paragraph
            )
            line = ""
            for token in tokens:
                if line.strip() and not token.isspace() and self.measure(line + token, size) > width:
                    lines.append(line.rstrip())
                    line = ""
                line += token
            if line.strip():
                lines.append(line.strip())
        return lines

    def fit(self, value, max_size, width, family="display", weight=700):
        return min(
            max_size, round(max_size * width / max(1, self.measure(value, max_size, family, weight)), 2)
        )

    def frame(self, g, height, card):
        w, h, r = self.column, height, self.lay["radius"]
        bend = self.lay["edgeBend"]
        top_bend = card.get("topEdgeBend", bend)
        corner_offsets = card.get("cornerOffsets", {})

        # Offset the cubic control points perpendicular to each edge.
        def offset(limit=bend):
            return round(self.rng.uniform(-limit, limit), 2)

        # A short horizontal return joins the offset corner to the vertical edge.
        right_join = f"{w} {r}"
        if "topRight" in corner_offsets:
            right_join = f"{w + corner_offsets['topRight']} {r} H{w}"
        left_join = f"0 {h - r}"
        if "bottomLeft" in corner_offsets:
            left_join = f"{corner_offsets['bottomLeft']} {h - r} H0"

        d = (
            f"M{r} 0 C{w * 0.32} {offset(top_bend)} {w * 0.68} {offset(top_bend)} {w - r} 0 Q{w} 0 {right_join} "
            f"C{w + offset()} {h * 0.35} {w + offset()} {h * 0.68} {w} {h - r} Q{w} {h} {w - r} {h} "
            f"C{w * 0.68} {h + offset()} {w * 0.31} {h + offset()} {r} {h} Q0 {h} {left_join} "
            f"C{offset()} {h * 0.66} {offset()} {h * 0.33} 0 {r} Q0 0 {r} 0Z"
        )
        self.path(g, d, fill=tint(self.colors["paper"], self.colors[card["color"]], 0.29), weight=2.4)

    def card(self, index, card, lines, body_size, height, body_y, rule_y):
        layout, sizes = self.lay, self.sizes
        col, row = index % layout["columns"], index // layout["columns"]
        x = layout["margin"] + col * (self.column + layout["columnGap"])
        y = layout["gridTop"] + row * (height + layout["rowGap"])
        g = self.group(self.root, f"translate({x:g} {y:g})")
        g.set("id", card["id"])
        data, color, p = self.copy["cards"][card["id"]], card["color"], layout["padding"]
        self.frame(g, height, card)
        self.text(
            g,
            p,
            layout["headingBaseline"],
            f"{index + 1:02}",
            sizes["number"],
            weight=700,
            color=color + "Ink",
        )
        lead = layout["headingIndent"]
        size = self.fit(data["name"], sizes["heading"], self.inner - lead)
        self.text(g, p + lead, layout["headingBaseline"], data["name"], size, weight=700)
        q = data["question"]
        size = self.fit(q, sizes["question"], self.inner)
        length = self.measure(q, size, "display", 700)
        baseline = layout["questionBaseline"]
        self.path(
            g,
            f"M{p + 1} {baseline + 4} q{length * 0.47:.1f} 1.2 {length:.1f} -0.4",
            stroke=color,
            weight=8,
        )
        self.text(g, p, baseline, q, size, weight=700)
        scale = min(self.inner / 500, layout["artHeight"] / 132, layout["artWidth"] / 500)
        drawing = self.group(
            g, f"translate({(self.column - 500 * scale) / 2:g} {layout['artTop']:g}) scale({scale:g})"
        )
        SKETCHES[card["id"]](self, drawing, data["labels"], color)
        for i, line in enumerate(lines):
            self.text(
                g, p, body_y + i * layout["bodyLeading"], line, body_size, "body", color="muted"
            )
        self.path(
            g,
            f"M{p} {rule_y} Q{self.column / 2} {rule_y - 1} {self.column - p} {rule_y}",
            stroke="rule",
            weight=1.2,
        )
        caption = self.copy["exampleLabel"] + " " + data["example"]
        size = self.fit(caption, sizes["example"], self.inner, "body", 700)
        label = self.text(g, p, rule_y + layout["exampleGap"], None, size, "body")
        node(label, "tspan", font_weight=700, fill=self.colors[color + "Ink"]).text = (
            self.copy["exampleLabel"] + " "
        )
        node(label, "tspan").text = data["example"]

    def render(self):
        layout, sizes = self.lay, self.sizes
        bodies = []
        for card in self.cards:
            data = self.copy["cards"][card["id"]]
            size = data.get("bodySize", sizes["body"])
            bodies.append((self.wrap(data["body"], self.inner - 3, size), size))
        body_y = layout["artTop"] + layout["artHeight"] + layout["bodyGap"]
        line_count = max(len(lines) for lines, size in bodies)
        rule_y = body_y + (line_count - 1) * layout["bodyLeading"] + layout["ruleGap"]
        height = rule_y + layout["exampleGap"] + layout["bottom"]
        rows = (len(self.cards) + layout["columns"] - 1) // layout["columns"]
        canvas_h = layout["gridTop"] + rows * height + (rows - 1) * layout["rowGap"] + layout["margin"]
        self.root.attrib.update(
            width=str(layout["width"]),
            height=str(canvas_h),
            viewBox=f"0 0 {layout['width']} {canvas_h}",
        )
        node(self.root, "rect", width="100%", height="100%", fill=self.colors["paper"])
        for i, (card, (lines, size)) in enumerate(zip(self.cards, bodies)):
            self.card(i, card, lines, size, height, body_y, rule_y)
        return ET.tostring(self.root, encoding="unicode") + "\n"


def main():
    config = read_json(ROOT / "figure.json")
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--lang", default="en", choices=sorted(f.stem for f in (ROOT / "locales").glob("*.json"))
    )
    p.add_argument("--theme", default="light", choices=sorted(config["themes"]))
    p.add_argument("--output", type=Path)
    args = p.parse_args()
    copy = read_json(ROOT / "locales" / (args.lang + ".json"))
    svg = Drawing(config, copy, args.lang, args.theme).render()
    output = args.output or ROOT / f"01-applications-{args.lang}-{args.theme}.svg"
    output.write_bytes(svg.encode("utf-8"))


if __name__ == "__main__":
    main()
