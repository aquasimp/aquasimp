"""Generate dual-theme animated SVG panels for the aquasimp GitHub profile README.

Pure SVG + SMIL animations only (no scripts, no external fetches), so GitHub renders
and animates every panel directly inside <picture> tags.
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
        "accent": "#0d9488",
        "accent_soft": "#ccfbf1",
        "accent_dim": "#e6faf7",
        "amber": "#d97706",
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


def build_invictus(theme_name: str, t: dict) -> None:
    """Animated revision-bound judging pipeline: rev 1 scores stay locked when rev 2 arrives."""
    w, h = 960, 140
    defs = (
        f'  <linearGradient id="invGlow" x1="0" y1="0" x2="1" y2="0">\n'
        f'    <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.08"/>\n'
        f'    <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>\n'
        f'  </linearGradient>'
    )
    body = (
        f'  <rect width="380" height="{h}" fill="url(#invGlow)"/>\n'
        f'  <line x1="406" y1="22" x2="406" y2="{h - 22}" stroke="{t["border"]}" stroke-dasharray="3 4"/>\n'
        f'  <g transform="translate(36, 46)">\n'
        f'    <text x="0" y="-14" font-family="{MONO}" font-size="11" fill="{t["accent"]}" letter-spacing="1.4">01 · EVENT ENGINE</text>\n'
        f'    <text x="0" y="22" font-family="{SANS}" font-size="36" font-weight="800" fill="{t["ink"]}" letter-spacing="-1">Invictus</text>\n'
        f'    <text x="0" y="48" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}">Java 21 · Spring Boot · H2 · React</text>\n'
        f'    <text x="0" y="70" font-family="{SANS}" font-size="13.5" fill="{t["muted"]}">Row-locked seats &amp; versioned judging.</text>\n'
        f'  </g>\n'
        # Right interactive diagram: rev 1 -> packet -> rev 2 -> PUBLISH gate
        f'  <g transform="translate(442, 26)">\n'
        # Connector line rev1 -> rev2
        f'    <line x1="126" y1="44" x2="196" y2="44" stroke="{t["border"]}" stroke-width="2" stroke-dasharray="5 5">\n'
        f'      <animate attributeName="stroke-dashoffset" values="20;0" dur="1.4s" repeatCount="indefinite"/>\n'
        f'    </line>\n'
        # Connector line rev2 -> publish
        f'    <line x1="336" y1="44" x2="394" y2="44" stroke="{t["accent"]}" stroke-width="2" stroke-dasharray="5 5">\n'
        f'      <animate attributeName="stroke-dashoffset" values="20;0" dur="1.4s" repeatCount="indefinite"/>\n'
        f'    </line>\n'
        # Moving packet dot rev1 -> rev2
        f'    <circle r="4" cy="44" fill="{t["amber"]}">\n'
        f'      <animate attributeName="cx" values="126;196;196" keyTimes="0;0.55;1" dur="3.6s" repeatCount="indefinite"/>\n'
        f'      <animate attributeName="opacity" values="1;1;0" keyTimes="0;0.55;0.7" dur="3.6s" repeatCount="indefinite"/>\n'
        f'    </circle>\n'
        # Box 1: rev 1 (frozen scores)
        f'    <rect x="0" y="6" width="126" height="76" rx="9" fill="{t["panel"]}" stroke="{t["border"]}" stroke-width="1.2"/>\n'
        f'    <text x="14" y="27" font-family="{MONO}" font-size="11.2" font-weight="700" fill="{t["muted"]}">REV 1 · LOCKED</text>\n'
        f'    <rect x="14" y="38" width="46" height="16" rx="4" fill="{t["panel2"]}" stroke="{t["border"]}"/>\n'
        f'    <text x="37" y="49" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t["ink"]}">J1: 8.2</text>\n'
        f'    <rect x="66" y="38" width="46" height="16" rx="4" fill="{t["panel2"]}" stroke="{t["border"]}"/>\n'
        f'    <text x="89" y="49" text-anchor="middle" font-family="{MONO}" font-size="8.5" fill="{t["ink"]}">J2: 7.4</text>\n'
        f'    <text x="14" y="70" font-family="{MONO}" font-size="9.5" fill="{t["dim"]}">scores stay pinned</text>\n'
        # Box 2: rev 2 (fresh panel reviews ticking in)
        f'    <rect x="196" y="6" width="140" height="76" rx="9" fill="{t["panel"]}" stroke="{t["accent"]}" stroke-width="1.4">\n'
        f'      <animate attributeName="stroke-opacity" values="0.45;1;0.45" dur="3.6s" repeatCount="indefinite"/>\n'
        f'    </rect>\n'
        f'    <text x="210" y="27" font-family="{MONO}" font-size="11.2" font-weight="700" fill="{t["accent"]}">REV 2 · CURRENT</text>\n'
        f'    <g transform="translate(210, 41)">\n'
        f'      <circle cx="7" cy="5" r="5" fill="{t["accent_soft"]}" stroke="{t["accent"]}" stroke-width="1.1"/>\n'
        f'      <path d="M 4.5 5 L 6.3 7 L 9.5 3.3" fill="none" stroke="{t["accent"]}" stroke-width="1.4" stroke-linecap="round">\n'
        f'        <animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.35;0.85;1" dur="3.6s" repeatCount="indefinite"/>\n'
        f'      </path>\n'
        f'      <text x="18" y="8.5" font-family="{MONO}" font-size="9.5" fill="{t["ink"]}">Judge 1 review</text>\n'
        f'    </g>\n'
        f'    <g transform="translate(210, 58)">\n'
        f'      <circle cx="7" cy="5" r="5" fill="{t["accent_soft"]}" stroke="{t["accent"]}" stroke-width="1.1"/>\n'
        f'      <path d="M 4.5 5 L 6.3 7 L 9.5 3.3" fill="none" stroke="{t["accent"]}" stroke-width="1.4" stroke-linecap="round">\n'
        f'        <animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;0.55;0.65;0.85;1" dur="3.6s" repeatCount="indefinite"/>\n'
        f'      </path>\n'
        f'      <text x="18" y="8.5" font-family="{MONO}" font-size="9.5" fill="{t["ink"]}">Judge 2 review</text>\n'
        f'    </g>\n'
        # Box 3: PUBLISH gate
        f'    <rect x="394" y="21" width="90" height="46" rx="9" fill="{t["accent_dim"]}" stroke="{t["ok"]}" stroke-width="1.4">\n'
        f'      <animate attributeName="opacity" values="0.45;0.45;1;1;0.45" keyTimes="0;0.62;0.7;0.88;1" dur="3.6s" repeatCount="indefinite"/>\n'
        f'    </rect>\n'
        f'    <text x="439" y="42" text-anchor="middle" font-family="{MONO}" font-size="11" font-weight="700" fill="{t["ok"]}">PUBLISH</text>\n'
        f'    <text x="439" y="57" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{t["muted"]}">PDF + QR</text>\n'
        f'    <text x="242" y="100" text-anchor="middle" font-family="{MONO}" font-size="10" fill="{t["muted"]}">'
        f'panel must cover every team&apos;s latest revision before publication</text>\n'
        f'  </g>'
    )
    save_svg(f"invictus-{theme_name}.svg", w, h, "Invictus — revision-bound judging workflow", defs, body, t)


def build_kaushalyuva(theme_name: str, t: dict) -> None:
    """Animated Gorakhpur LP seat-reallocation flow: 500 requested, capped at 97 seats."""
    w, h = 960, 140
    defs = (
        f'  <linearGradient id="kyGlow" x1="0" y1="0" x2="1" y2="0">\n'
        f'    <stop offset="0%" stop-color="{t["amber"]}" stop-opacity="0.08"/>\n'
        f'    <stop offset="100%" stop-color="{t["amber"]}" stop-opacity="0"/>\n'
        f'  </linearGradient>'
    )
    body = (
        f'  <rect width="380" height="{h}" fill="url(#kyGlow)"/>\n'
        f'  <line x1="406" y1="22" x2="406" y2="{h - 22}" stroke="{t["border"]}" stroke-dasharray="3 4"/>\n'
        f'  <g transform="translate(36, 46)">\n'
        f'    <text x="0" y="-14" font-family="{MONO}" font-size="11" fill="{t["amber"]}" letter-spacing="1.4">02 · LP SOLVER · SIH 2026</text>\n'
        f'    <text x="0" y="22" font-family="{SANS}" font-size="36" font-weight="800" fill="{t["ink"]}" letter-spacing="-1">KaushalYuva</text>\n'
        f'    <text x="0" y="48" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}">Next.js · FastAPI · PuLP (CBC)</text>\n'
        f'    <text x="0" y="70" font-family="{SANS}" font-size="13.5" fill="{t["muted"]}">Seat reallocation on synthetic pilot data.</text>\n'
        f'  </g>\n'
        f'  <g transform="translate(442, 24)">\n'
        # Donor box
        f'    <rect x="0" y="8" width="136" height="62" rx="9" fill="{t["panel"]}" stroke="{t["border"]}"/>\n'
        f'    <text x="14" y="27" font-family="{MONO}" font-size="10.2" fill="{t["muted"]}">DONOR</text>\n'
        f'    <text x="14" y="44" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{t["ink"]}">Retail Sales</text>\n'
        f'    <text x="14" y="60" font-family="{MONO}" font-size="9.5" fill="{t["ok"]}">score 47 → 52 OK</text>\n'
        # Animated flow path Donor -> Gate -> Target
        f'    <line x1="136" y1="39" x2="348" y2="39" stroke="{t["border"]}" stroke-width="2" stroke-dasharray="6 6">\n'
        f'      <animate attributeName="stroke-dashoffset" values="24;0" dur="1.5s" repeatCount="indefinite"/>\n'
        f'    </line>\n'
        # Traveling seat particle stopping at cap gate
        f'    <circle cy="39" r="4.5" fill="{t["amber"]}">\n'
        f'      <animate attributeName="cx" values="140;242;344" dur="2.6s" repeatCount="indefinite"/>\n'
        f'      <animate attributeName="fill" values="{t["amber"]};{t["amber"]};{t["accent"]}" dur="2.6s" repeatCount="indefinite"/>\n'
        f'    </circle>\n'
        # Strict cap gate in the middle
        f'    <rect x="200" y="2" width="86" height="74" rx="8" fill="{t["amber_soft"]}" stroke="{t["amber"]}" stroke-width="1.4"/>\n'
        f'    <text x="243" y="21" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{t["amber"]}">CAP GATE</text>\n'
        f'    <text x="243" y="46" text-anchor="middle" font-family="{SANS}" font-size="23" font-weight="800" fill="{t["ink"]}">97</text>\n'
        f'    <text x="243" y="62" text-anchor="middle" font-family="{MONO}" font-size="9" fill="{t["muted"]}">of 500 req</text>\n'
        # Target box
        f'    <rect x="348" y="8" width="136" height="62" rx="9" fill="{t["panel"]}" stroke="{t["accent"]}"/>\n'
        f'    <text x="362" y="27" font-family="{MONO}" font-size="10.2" fill="{t["accent"]}">TARGET</text>\n'
        f'    <text x="362" y="44" font-family="{SANS}" font-size="13.5" font-weight="700" fill="{t["ink"]}">Solar PV</text>\n'
        f'    <text x="362" y="60" font-family="{MONO}" font-size="9.5" fill="{t["muted"]}">deficit 711</text>\n'
        # Horizontal ratio progress bar cleanly above its label
        f'    <rect x="0" y="84" width="484" height="7" rx="3.5" fill="{t["panel2"]}"/>\n'
        f'    <rect x="0" y="84" width="94" height="7" rx="3.5" fill="{t["accent"]}">\n'
        f'      <animate attributeName="width" values="0;94;94" keyTimes="0;0.45;1" dur="3.8s" repeatCount="indefinite" '
        f'calcMode="spline" keySplines="0.2 0.8 0.2 1;0 0 1 1"/>\n'
        f'    </rect>\n'
        f'    <line x1="94" y1="81" x2="94" y2="94" stroke="{t["amber"]}" stroke-width="2"/>\n'
        f'    <text x="0" y="105" font-family="{MONO}" font-size="9.5" fill="{t["muted"]}">97 / 500 seats transferred  ·  donor gap ratio ≤ 0.05</text>\n'
        f'  </g>'
    )
    save_svg(f"kaushalyuva-{theme_name}.svg", w, h, "KaushalYuva — Gorakhpur LP transfer capped at 97 of 500 seats", defs, body, t)


def build_depthwizard(theme_name: str, t: dict) -> None:
    """Animated LiDAR profile sweep and MedAE reduction bars (8.10 m -> 2.23 m on 20 DC crops)."""
    w, h = 960, 140
    # Cross-section sample taken straight from row 5 of HEIGHTS (normalized into plot box)
    row = HEIGHTS[5]
    lidar_pts = " ".join(f"{j * 16.5:.1f},{72 - val * 0.26:.1f}" for j, val in enumerate(row))
    area_pts = f"0,72 {lidar_pts} 231,72"
    defs = (
        f'  <linearGradient id="dwGlow" x1="0" y1="0" x2="1" y2="0">\n'
        f'    <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.09"/>\n'
        f'    <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0"/>\n'
        f'  </linearGradient>\n'
        f'  <linearGradient id="dwFill" x1="0" y1="0" x2="0" y2="1">\n'
        f'    <stop offset="0%" stop-color="{t["accent"]}" stop-opacity="0.28"/>\n'
        f'    <stop offset="100%" stop-color="{t["accent"]}" stop-opacity="0.02"/>\n'
        f'  </linearGradient>\n'
        f'  <clipPath id="dwPlot"><rect x="0" y="0" width="232" height="84" rx="6"/></clipPath>'
    )
    body = (
        f'  <rect width="380" height="{h}" fill="url(#dwGlow)"/>\n'
        f'  <line x1="406" y1="22" x2="406" y2="{h - 22}" stroke="{t["border"]}" stroke-dasharray="3 4"/>\n'
        f'  <g transform="translate(36, 46)">\n'
        f'    <text x="0" y="-14" font-family="{MONO}" font-size="11" fill="{t["accent"]}" letter-spacing="1.4">03 · ISRO / SAC · SIH 2026</text>\n'
        f'    <text x="0" y="22" font-family="{SANS}" font-size="36" font-weight="800" fill="{t["ink"]}" letter-spacing="-1">DepthWizard</text>\n'
        f'    <text x="0" y="48" font-family="{MONO}" font-size="12.5" fill="{t["muted"]}">PyTorch · DINOv2-S · FastAPI · Three.js</text>\n'
        f'    <text x="0" y="70" font-family="{SANS}" font-size="13.5" fill="{t["muted"]}">Single-view heights &amp; 3D terrain viewer.</text>\n'
        f'  </g>\n'
        # Right half: elevation cross-section + MedAE comparison bars
        f'  <g transform="translate(442, 24)">\n'
        f'    <rect x="0" y="2" width="232" height="84" rx="8" fill="{t["panel"]}" stroke="{t["border"]}"/>\n'
        f'    <g clip-path="url(#dwPlot)">\n'
        f'      <line x1="0" y1="20" x2="232" y2="20" stroke="{t["grid"]}" stroke-width="1" stroke-dasharray="2 3"/>\n'
        f'      <line x1="0" y1="46" x2="232" y2="46" stroke="{t["grid"]}" stroke-width="1" stroke-dasharray="2 3"/>\n'
        f'      <line x1="0" y1="72" x2="232" y2="72" stroke="{t["grid"]}" stroke-width="1"/>\n'
        f'      <polygon points="{area_pts}" fill="url(#dwFill)"/>\n'
        f'      <polyline points="{lidar_pts}" fill="none" stroke="{t["accent"]}" stroke-width="2.2" stroke-linejoin="round"/>\n'
        # Moving elevation scan cursor
        f'      <line y1="2" y2="86" stroke="{t["amber"]}" stroke-width="1.5" opacity="0.8">\n'
        f'        <animate attributeName="x1" values="6;226;6" dur="4.8s" repeatCount="indefinite"/>\n'
        f'        <animate attributeName="x2" values="6;226;6" dur="4.8s" repeatCount="indefinite"/>\n'
        f'      </line>\n'
        f'    </g>\n'
        f'    <text x="116" y="102" text-anchor="middle" font-family="{MONO}" font-size="9.5" fill="{t["muted"]}">'
        f'row 5 · PHL_4517 tile (0–20.4 m)</text>\n'
        # Animated MedAE bars (20 DC test crops)
        f'    <g transform="translate(258, 8)">\n'
        f'      <text x="0" y="6" font-family="{MONO}" font-size="10" fill="{t["muted"]}" letter-spacing="0.8">MEDAE · 20 DC CROPS</text>\n'
        f'      <text x="0" y="28" font-family="{MONO}" font-size="10.5" fill="{t["muted"]}">base zero-shot</text>\n'
        f'      <text x="226" y="28" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["ink"]}">8.10 m</text>\n'
        f'      <rect x="0" y="34" width="226" height="10" rx="5" fill="{t["panel2"]}"/>\n'
        f'      <rect x="0" y="34" width="226" height="10" rx="5" fill="{t["bar_old"]}"/>\n'
        f'      <text x="0" y="62" font-family="{MONO}" font-size="10.5" fill="{t["accent"]}">v1.1.0 best</text>\n'
        f'      <text x="226" y="62" text-anchor="end" font-family="{MONO}" font-size="10.5" font-weight="700" fill="{t["accent"]}">2.23 m</text>\n'
        f'      <rect x="0" y="68" width="226" height="10" rx="5" fill="{t["panel2"]}"/>\n'
        f'      <rect x="0" y="68" width="62" height="10" rx="5" fill="{t["accent"]}">\n'
        f'        <animate attributeName="width" values="226;62;62" keyTimes="0;0.42;1" dur="4.2s" repeatCount="indefinite" '
        f'calcMode="spline" keySplines="0.2 0.8 0.2 1;0 0 1 1"/>\n'
        f'      </rect>\n'
        f'      <text x="0" y="94" font-family="{MONO}" font-size="9.5" fill="{t["muted"]}">RMSE 5.88 m · 670,820 valid px</text>\n'
        f'    </g>\n'
        f'  </g>'
    )
    save_svg(f"depthwizard-{theme_name}.svg", w, h, "DepthWizard — 20 DC crops MedAE 8.10 m to 2.23 m", defs, body, t)


if __name__ == "__main__":
    ASSETS.mkdir(parents=True, exist_ok=True)
    for name, palette in THEMES.items():
        build_hero(name, palette)
        build_invictus(name, palette)
        build_kaushalyuva(name, palette)
        build_depthwizard(name, palette)
    print(f"Generated 8 animated SVGs in {ASSETS}")
