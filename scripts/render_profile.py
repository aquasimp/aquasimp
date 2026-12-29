"""Generate dual-theme animated SVG panels for the aquasimp GitHub profile README.

Pure SVG + SMIL animations only (no scripts, no external fetches), so GitHub renders
each panel directly inside <picture> tags.
"""

from html import escape
from pathlib import Path
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "profile"

SANS = "ui-sans-serif, -apple-system, 'Segoe UI', system-ui, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'JetBrains Mono', 'Cascadia Code', Consolas, monospace"

THEMES = {
    "dark": {
        "bg": "#0b0f14",
        "panel": "#0f151d",
        "panel2": "#131b26",
        "grid": "#17202c",
        "border": "#243040",
        "ink": "#e6edf3",
        "muted": "#8b949e",
        "dim": "#6e7b8b",
        "accent": "#2dd4bf",
        "accent_soft": "#134e4a",
        "accent_dim": "#0f3335",
        "amber": "#f59e0b",
        "amber_soft": "#452d0a",
        "wire_low": "#1e3a4c",
        "wire_mid": "#266e7a",
        "wire_high": "#2dd4bf",
        "fill_low": "#0c151f",
        "fill_mid": "#102833",
        "fill_high": "#164e52",
        "bar_old": "#3b4859",
        "ok": "#34d399",
    },
    "light": {
        "bg": "#f6f7f9",
        "panel": "#ffffff",
        "panel2": "#eef1f5",
        "grid": "#e3e7ed",
        "border": "#cfd6e0",
        "ink": "#111827",
        "muted": "#526071",
        "dim": "#64748b",
        "accent": "#087969",
        "accent_soft": "#ccfbf1",
        "accent_dim": "#e6faf7",
        "amber": "#994b05",
        "amber_soft": "#fef3c7",
        "wire_low": "#b8c7d4",
        "wire_mid": "#4c959b",
        "wire_high": "#0f766e",
        "fill_low": "#edf2f7",
        "fill_mid": "#cfe9e8",
        "fill_high": "#99ddd5",
        "bar_old": "#94a3b8",
        "ok": "#059669",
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
        f'<title>{escape(title)}</title>\n'
        f'<defs>\n'
        f'  <clipPath id="card"><rect width="{w}" height="{h}" rx="14"/></clipPath>\n'
        f'  <pattern id="bpgrid" width="24" height="24" patternUnits="userSpaceOnUse">\n'
        f'    <path d="M 24 0 L 0 0 0 24" fill="none" stroke="{t["grid"]}" stroke-width="1"/>\n'
        f'  </pattern>\n'
        f'{defs}\n'
        f'</defs>\n'
        f'<g clip-path="url(#card)">\n'
        f'  <rect width="{w}" height="{h}" fill="{t["bg"]}"/>\n'
        f'  <rect width="{w}" height="{h}" fill="url(#bpgrid)" opacity="0.72"/>\n'
        f'{body}\n'
        f'  <rect x="0.5" y="0.5" width="{w - 1}" height="{h - 1}" rx="13.5" '
        f'fill="none" stroke="{t["border"]}" stroke-width="1"/>\n'
        f'</g>\n'
        f'</svg>\n'
    )
    out = ASSETS / filename
    out.write_text(svg, encoding="utf-8", newline="\n")
    # Ensure well-formed XML
    ET.fromstring(svg)


def corner_brackets(w: int, h: int, color: str, m: int = 16, arm: int = 10) -> str:
    return (
        f'<g fill="none" stroke="{color}" stroke-width="1.2" opacity="0.75">'
        f'<path d="M {m} {m + arm} V {m} H {m + arm}"/>'
        f'<path d="M {w - m - arm} {m} H {w - m} V {m + arm}"/>'
        f'<path d="M {m} {h - m - arm} V {h - m} H {m + arm}"/>'
        f'<path d="M {w - m - arm} {h - m} H {w - m} V {h - m - arm}"/>'
        f'</g>'
    )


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
                HEIGHTS[i][j]
                + HEIGHTS[i + 1][j]
                + HEIGHTS[i + 1][j + 1]
                + HEIGHTS[i][j + 1]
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

    # Pulse beacons on tallest building peaks
    peaks = [(5, 6), (7, 5), (8, 5), (2, 4), (13, 4)]
    beacons = []
    for idx, (i, j) in enumerate(peaks):
        px, py = pt(i, j)
        delay = f"{idx * 0.75:.2f}s"
        beacons.append(
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.2" fill="{t["accent"]}">'
            f'<animate attributeName="opacity" values="0.35;1;0.35" dur="2.6s" begin="{delay}" repeatCount="indefinite"/>'
            f'</circle>'
            f'<circle cx="{px:.1f}" cy="{py:.1f}" r="2.2" fill="none" stroke="{t["accent"]}" stroke-width="1">'
            f'<animate attributeName="r" values="2;10" dur="2.6s" begin="{delay}" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="0.75;0" dur="2.6s" begin="{delay}" repeatCount="indefinite"/>'
            f'</circle>'
        )

    # Subtle glowing scanline sweeping across the terrain bounds (vertically feathered)
    defs = (
        f'  <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0">\n'
        f'    <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0"/>\n'
        f'    <stop offset="50%" stop-color="{t["accent"]}" stop-opacity="0.24"/>\n'
        f'    <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>\n'
        f'  </linearGradient>\n'
        f'  <linearGradient id="fadeY" x1="0" y1="0" x2="0" y2="1">\n'
        f'    <stop offset="0%" stop-color="#fff" stop-opacity="0"/>\n'
        f'    <stop offset="18%" stop-color="#fff" stop-opacity="1"/>\n'
        f'    <stop offset="82%" stop-color="#fff" stop-opacity="1"/>\n'
        f'    <stop offset="100%" stop-color="#fff" stop-opacity="0"/>\n'
        f'  </linearGradient>\n'
        f'  <mask id="sweepMask"><rect x="490" y="14" width="435" height="200" fill="url(#fadeY)"/></mask>\n'
        f'  <clipPath id="terrainBox"><rect x="490" y="14" width="435" height="200" rx="10"/></clipPath>'
    )
    body = (
        f'  <g clip-path="url(#terrainBox)">\n'
        f'    <g>\n'
        f'      <animateTransform attributeName="transform" type="translate" '
        f'values="0,0;0,-4;0,0" dur="6.5s" repeatCount="indefinite" '
        f'calcMode="spline" keySplines="0.45 0 0.55 1;0.45 0 0.55 1"/>\n'
        + "\n".join(f"      {q}" for q in quads)
        + "\n"
        + "\n".join(f"      {b}" for b in beacons)
        + "\n    </g>\n"
        f'    <g mask="url(#sweepMask)">\n'
        f'      <rect x="440" y="14" width="66" height="200" fill="url(#sweep)">\n'
        f'        <animateTransform attributeName="transform" type="translate" '
        f'values="0,0;480,0;0,0" dur="5.8s" repeatCount="indefinite" '
        f'calcMode="spline" keySplines="0.4 0 0.2 1;0.4 0 0.2 1"/>\n'
        f'      </rect>\n'
        f'    </g>\n'
        f'  </g>'
    )
    return defs, body


def build_hero(theme_name: str, t: dict) -> None:
    w, h = 960, 248
    t_defs, t_body = hero_terrain_mesh(t)
    defs = (
        t_defs
        + f'\n  <radialGradient id="glow" cx="76%" cy="52%" r="36%">\n'
        f'    <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.16"/>\n'
        f'    <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>\n'
        f'  </radialGradient>'
    )
    body = (
        f'  <rect width="{w}" height="{h}" fill="url(#glow)"/>\n'
        f'{t_body}\n'
        f'  {corner_brackets(w, h, t["dim"])}\n'
        f'  <g transform="translate(46, 54)">\n'
        f'    <circle cx="5" cy="-4" r="4" fill="{t["accent"]}">\n'
        f'      <animate attributeName="opacity" values="1;0.3;1" dur="2.2s" repeatCount="indefinite"/>\n'
        f'    </circle>\n'
        f'    <text x="18" y="1" font-family="{MONO}" font-size="12" font-weight="600" '
        f'fill="{t["accent"]}" letter-spacing="1.8">@AQUASIMP  ·  JAMUI, IN</text>\n'
        f'    <text x="-2" y="64" font-family="{SANS}" font-size="56" font-weight="800" '
        f'fill="{t["ink"]}" letter-spacing="-2">Anurag Anand</text>\n'
        f'    <rect x="383" y="25" width="3" height="42" fill="{t["accent"]}">\n'
        f'      <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.49;0.5;1" dur="1.1s" repeatCount="indefinite"/>\n'
        f'    </rect>\n'
        f'    <text x="0" y="102" font-family="{SANS}" font-size="19" font-weight="400" fill="{t["muted"]}">'
        f'Java &amp; Python backends, applied ML, and</text>\n'
        f'    <text x="0" y="128" font-family="{SANS}" font-size="19" font-weight="400" fill="{t["muted"]}">'
        f'tools built so you can check the math.</text>\n'
        f'    <g transform="translate(0, 160)" font-family="{MONO}" font-size="11.5" fill="{t["muted"]}">\n'
        f'      <rect x="0" y="-14" width="96" height="22" rx="5" fill="{t["panel2"]}" stroke="{t["border"]}"/>\n'
        f'      <text x="48" y="1" text-anchor="middle" fill="{t["ink"]}">Spring Boot</text>\n'
        f'      <rect x="104" y="-14" width="76" height="22" rx="5" fill="{t["panel2"]}" stroke="{t["border"]}"/>\n'
        f'      <text x="142" y="1" text-anchor="middle" fill="{t["ink"]}">FastAPI</text>\n'
        f'      <rect x="188" y="-14" width="76" height="22" rx="5" fill="{t["panel2"]}" stroke="{t["border"]}"/>\n'
        f'      <text x="226" y="1" text-anchor="middle" fill="{t["ink"]}">PyTorch</text>\n'
        f'      <rect x="272" y="-14" width="62" height="22" rx="5" fill="{t["panel2"]}" stroke="{t["border"]}"/>\n'
        f'      <text x="303" y="1" text-anchor="middle" fill="{t["ink"]}">PuLP</text>\n'
        f'      <rect x="342" y="-14" width="74" height="22" rx="5" fill="{t["panel2"]}" stroke="{t["border"]}"/>\n'
        f'      <text x="379" y="1" text-anchor="middle" fill="{t["ink"]}">Next.js</text>\n'
        f'    </g>\n'
        f'  </g>\n'
        f'  <text x="916" y="229" text-anchor="end" font-family="{MONO}" font-size="10.5" fill="{t["dim"]}" letter-spacing="0.8">'
        f'PHL_4517 PREDICTED HEIGHT FIELD · 15×15</text>'
    )
    save_svg(f"hero-{theme_name}.svg", w, h, "Anurag Anand (@aquasimp) — Java, Python backends and applied ML", defs, body, t)


def build_compact_hero(name: str, t: dict) -> None:
    defs, mesh = hero_terrain_mesh(t)
    body = (
        f'<g transform="translate(-45,4) scale(.53)">{mesh}</g>'
        f'<text x="22" y="36" font-family="{MONO}" font-weight="600" font-size="15" fill="{t["accent"]}">@AQUASIMP</text>'
        f'<text x="21" y="78" font-family="{SANS}" font-size="32" font-weight="800" letter-spacing="-1" fill="{t["ink"]}">Anurag Anand</text>'
        f'<text x="22" y="109" font-family="{SANS}" font-size="17" fill="{t["muted"]}">Java · Python · Applied ML</text>'
    )
    save_svg(f"compact-{name}.svg", 440, 138, "Anurag Anand · Java, Python and applied ML", defs, body, t)


def label(x: int, y: int, text: str, color: str, size: int = 22, anchor: str = "middle") -> str:
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{SANS}" '
            f'font-size="{size}" font-weight="600" fill="{color}">{escape(text)}</text>')


def build_flow(name: str, t: dict, project: str, steps: list[str], accent: str) -> None:
    """Three short labels fit a phone without zooming. The arrows also work without motion."""
    parts = []
    for i, step in enumerate(steps):
        x = 12 + 204 * i
        parts.append(
            f'<rect x="{x}" y="14" width="168" height="64" rx="11" fill="{t["panel"]}" '
            f'stroke="{accent if i == 1 else t["border"]}" stroke-width="1.6"/>'
        )
        parts.append(label(x + 84, 54, step, accent if i == 1 else t["ink"], 23))
        if i < 2:
            parts.append(
                f'<path d="M{x+174} 46 h23 l-7 -7 m7 7 l-7 7" stroke="{accent}" '
                f'stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            )
    save_svg(f"{project}-{name}.svg", 600, 92, " → ".join(steps), "", "\n".join(parts), t)


def build_comparison(name: str, t: dict) -> None:
    # Common zero origin. Both bar lengths are proportional to median absolute error.
    parts = []
    for y, title, value, color in [(33, "Base", 8.10, t["bar_old"]), (77, "Tuned", 2.23, t["accent"])]:
        width = 340 * value / 8.10
        parts.extend([
            label(25, y + 8, title, t["ink"], 24, "start"),
            f'<rect x="126" y="{y-10}" width="340" height="20" rx="5" fill="{t["panel2"]}"/>',
            f'<rect x="126" y="{y-10}" width="{width:.2f}" height="20" rx="5" fill="{color}"/>',
            label(576, y + 8, f"{value:.2f} m", t["ink"], 24, "end"),
        ])
    save_svg(f"depthwizard-{name}.svg", 600, 110, "Median absolute error on 20 DC crops", "", "\n".join(parts), t)


if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    for name, palette in THEMES.items():
        build_hero(name, palette)
        build_compact_hero(name, palette)
        build_flow(name, palette, "invictus", ["New revision", "All reviews", "Publish"], palette["accent"])
        build_flow(name, palette, "kaushalyuva", ["Request 500", "5% limit", "Move 97"], palette["amber"])
        build_comparison(name, palette)
    print(f"Generated 10 SVGs in {ASSETS}")
