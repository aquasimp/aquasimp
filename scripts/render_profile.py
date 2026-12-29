"""Generate dual-theme animated SVG panels for the aquasimp GitHub profile README.

Pure SVG + CSS animations only (no scripts, no external fetches), so GitHub renders
each panel directly inside <picture> tags.
"""

import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

from check_evidence import pair_counts

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "profile"

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', system-ui, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', 'Cascadia Code', Consolas, monospace"

THEMES = {
    "dark": {
        "bg": "#0b0f14",
        "grid": "#17202c",
        "border": "#243040",
        "ink": "#e6edf3",
        "muted": "#9daebf",
        "accent": "#2dd4bf",
        "wire_low": "#1e3a4c",
        "wire_mid": "#266e7a",
        "wire_high": "#2dd4bf",
        "fill_low": "#0c151f",
        "fill_mid": "#102833",
        "fill_high": "#164e52",
        "bar_old": "#778da3",
    },
    "light": {
        "bg": "#f6f7f9",
        "grid": "#e3e7ed",
        "border": "#cfd6e0",
        "ink": "#111827",
        "muted": "#526071",
        "accent": "#087969",
        "wire_low": "#b8c7d4",
        "wire_mid": "#4c959b",
        "wire_high": "#0f766e",
        "fill_low": "#edf2f7",
        "fill_mid": "#cfe9e8",
        "fill_high": "#99ddd5",
        "bar_old": "#8395ab",
    },
}

# Downsampled 15x15 decimetre elevations from DepthWizard v1.1.0
# Philadelphia test tile prediction raster (test_PHL_4517_crop0_pred.tif).
HEIGHTS = [
    [1, 1, 1, 1, 1, 1, 6, 24, 8, 6, 12, 15, 24, 3, 1],
    [1, 1, 1, 137, 142, 119, 65, 33, 1, 1, 1, 1, 1, 1, 1],
    [1, 1, 15, 193, 202, 193, 152, 110, 1, 26, 43, 10, 10, 1, 0],
    [2, 1, 7, 75, 111, 169, 165, 105, 1, 41, 64, 50, 79, 63, 22],
    [82, 91, 68, 10, 2, 156, 189, 105, 18, 38, 24, 51, 30, 34, 10],
    [96, 113, 114, 31, 4, 185, 204, 95, 8, 26, 40, 45, 26, 69, 8],
    [88, 98, 34, 3, 10, 201, 198, 68, 5, 32, 13, 17, 41, 68, 2],
    [88, 93, 32, 27, 45, 208, 187, 27, 19, 73, 24, 27, 57, 64, 1],
    [98, 74, 17, 12, 77, 207, 167, 8, 46, 72, 19, 10, 68, 58, 8],
    [28, 7, 11, 5, 101, 183, 131, 2, 43, 62, 12, 42, 66, 38, 32],
    [1, 0, 1, 2, 116, 166, 110, 1, 52, 70, 32, 46, 77, 29, 39],
    [1, 2, 8, 9, 129, 146, 85, 5, 68, 65, 27, 60, 84, 14, 61],
    [1, 7, 3, 16, 167, 153, 49, 7, 74, 58, 8, 43, 84, 3, 61],
    [21, 1, 1, 38, 174, 161, 31, 27, 77, 59, 19, 52, 69, 5, 78],
    [5, 1, 1, 57, 174, 160, 15, 27, 70, 43, 15, 13, 17, 13, 77],
]


def save_svg(filename: str, w: int, h: int, title: str, defs: str, body: str, t: dict) -> None:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)}">\n'
        f"<title>{escape(title)}</title>\n"
        f"<defs>\n"
        f'  <clipPath id="card"><rect width="{w}" height="{h}" rx="14"/></clipPath>\n'
        f'  <pattern id="bpgrid" width="24" height="24" patternUnits="userSpaceOnUse">\n'
        f'    <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t["grid"]}" stroke-width="1"/>\n'
        f"  </pattern>\n"
        f"{defs}\n"
        f"</defs>\n"
        f'<g clip-path="url(#card)">\n'
        f'  <rect width="{w}" height="{h}" fill="{t["bg"]}"/>\n'
        f'  <rect width="{w}" height="{h}" fill="url(#bpgrid)" opacity="0.72"/>\n'
        f"{body}\n"
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13.5" '
        f'fill="none" stroke="{t["border"]}" stroke-width="1"/>\n'
        f"</g>\n"
        f"</svg>\n"
    )
    out = ASSETS / filename
    out.write_text(svg, encoding="utf-8", newline="\n")
    # Ensure well-formed XML
    ET.fromstring(svg)


def hero_terrain_mesh(t: dict) -> tuple[str, str]:
    """Build an animated isometric wireframe from the real 15x15 HEIGHTS raster."""
    ox, oy = 708, 94
    sx, sy, sz = 13.8, 4.6, 0.34

    def pt(i: int, j: int, z_scale: float = 1.0) -> tuple[float, float]:
        x = ox + sx * (j - i)
        y = oy + sy * (i + j) - sz * HEIGHTS[i][j] * z_scale
        return x, y

    quads = []
    for i in range(14):
        for j in range(14):
            corners = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]
            h_avg = (
                HEIGHTS[i][j] + HEIGHTS[i + 1][j] + HEIGHTS[i + 1][j + 1] + HEIGHTS[i][j + 1]
            ) / 4.0
            if h_avg >= 120:
                fill, stroke, sw = t["fill_high"], t["wire_high"], "0.95"
            elif h_avg >= 45:
                fill, stroke, sw = t["fill_mid"], t["wire_mid"], "0.8"
            else:
                fill, stroke, sw = t["fill_low"], t["wire_low"], "0.65"
            pstr = " ".join(f"{x:.1f},{y:.1f}" for x, y in corners)
            quads.append(
                f'<polygon points="{pstr}" fill="{fill}" fill-opacity="0.88" '
                f'stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'
            )

    # The three highlights are real raster samples, not live telemetry.
    dots = []
    for i, j in ((2, 4), (7, 5), (13, 4)):
        x, y = pt(i, j)
        dots.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{t["accent"]}" fill-opacity=".15"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2" fill="{t["accent"]}"/>'
        )
    defs = f"""
    <style>
      @media (prefers-reduced-motion: no-preference) {{
        .beam {{ animation: scan 9s ease-in-out infinite alternate }}
        @keyframes scan {{ from {{ transform:translateX(-210px) }} to {{ transform:translateX(210px) }} }}
      }}
    </style>
    <linearGradient id="sweep">
      <stop stop-color="{t["accent"]}" stop-opacity="0"/>
      <stop offset=".50" stop-color="{t["accent"]}" stop-opacity=".17"/>
      <stop offset=".51" stop-color="{t["accent"]}" stop-opacity="0"/>
    </linearGradient>
    <clipPath id="field">
      <path d="M 509 158 L 610 26 L 793 18 L 906 158 L 708 223 Z"/>
    </clipPath>
    """
    body = "\n".join(quads + dots)
    body += '<g clip-path="url(#field)"><rect class="beam" x="646" width="124" height="220" fill="url(#sweep)"/></g>'
    return defs.rstrip(), body


def text(x, y, content, color, size, weight=500, *, mono=False, tracking=0, anchor="start"):
    return (
        f'<text x="{x}" y="{y}" font-family="{MONO if mono else SANS}" xml:space="preserve" '
        f'font-size="{size}" font-weight="{weight}" letter-spacing="{tracking}" '
        f'text-anchor="{anchor}" fill="{color}">{escape(content)}</text>'
    )


def build_hero(name, t, compact=False):
    defs, mesh = hero_terrain_mesh(t)
    title = "Anurag Anand · Backend systems and developer tools · Java and Python"
    w, h = (460, 148) if compact else (960, 226)
    defs += f"""
    <radialGradient id="glow" cx="76%" cy="52%" r="35%">
      <stop stop-color="{t["accent"]}" stop-opacity=".13"/>
      <stop offset="1" stop-color="{t["accent"]}" stop-opacity="0"/>
    </radialGradient>"""
    parts = [f'<rect width="{w}" height="{h}" fill="url(#glow)"/>']
    if compact:
        parts += [
            f'<g transform="translate(-11 7) scale(.53)">{mesh}</g>',
            text(22, 36, "JAVA   /   PYTHON", t["accent"], 15, 650, mono=True, tracking=1.3),
            text(20, 80, "Anurag Anand", t["ink"], 34, 750, tracking=-1.3),
            text(22, 114, "Backend & developer tools", t["muted"], 18, 500),
        ]
    else:
        parts += [
            f'<g transform="translate(55 -3) scale(.94 .89)">{mesh}</g>',
            f'<path stroke="{t["accent"]}" stroke-width="3" d="M46 48h24"/>',
            text(82, 53, "@AQUASIMP", t["accent"], 15, 650, mono=True, tracking=2),
            text(42, 119, "Anurag Anand", t["ink"], 58, 750, tracking=-2.1),
            text(46, 158, "Backend systems & developer tools", t["ink"], 24, 550, tracking=-0.4),
            text(
                46,
                191,
                "Java  /  Spring Boot     +     Python  /  FastAPI",
                t["muted"],
                16,
                500,
                mono=True,
            ),
            text(924, 208, "DepthWizard  /  PHL 4517", t["muted"], 13, 500, mono=True, anchor="end"),
        ]
    prefix = "compact" if compact else "hero"
    save_svg(f"{prefix}-{name}.svg", w, h, title, defs, "\n".join(parts), t)


def build_recall(name, t):
    """Common zero and 100% endpoints. Lengths come from the recorded pairs."""
    parts = []
    for x, color, label in [(22, t["bar_old"], "Original"), (207, t["accent"], "With local types")]:
        parts += [
            f'<rect x="{x}" y="16" width="14" height="14" fill="{color}" rx="3"/>',
            text(x + 22, 30, label, t["ink"], 20, 600),
        ]
    parts.append(text(575, 30, "Recall", t["muted"], 19, 500, anchor="end"))
    descriptions = []
    for y, data, label in [(65, "nexus", "NexusAI"), (131, "mapper", "Mapper")]:
        counts = pair_counts(data)
        parts.append(text(22, y + 19, label, t["ink"], 21, 600))
        values = []
        for dy, key, color in [(0, "mapper", t["bar_old"]), (26, "receivers", t["accent"])]:
            hits, observed, _ = counts[key]
            width = 348 * hits / observed
            values.append(f"{hits / observed:.1%}")
            parts += [
                f'<rect x="137" y="{y + dy - 9}" width="348" height="15" fill="{t["grid"]}" rx="3"/>',
                f'<rect x="137" y="{y + dy - 9}" width="{width:.2f}" height="15" fill="{color}" rx="3"/>',
                text(576, y + dy + 6, values[-1], t["ink"], 20, 550, mono=True, anchor="end"),
            ]
        descriptions.append(f"{label} recall from {values[0]} to {values[1]}")
    save_svg(f"recall-{name}.svg", 600, 184, ". ".join(descriptions), "", "\n".join(parts), t)


if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    for theme, palette in THEMES.items():
        build_hero(theme, palette)
        build_hero(theme, palette, compact=True)
        build_recall(theme, palette)
    print(f"Generated six SVGs in {ASSETS}")
