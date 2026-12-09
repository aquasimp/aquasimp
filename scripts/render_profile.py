"""Generate responsive, accessible, animated GitHub profile SVGs for Anurag Anand (@aquasimp)."""

from __future__ import annotations

import base64
from html import escape
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets" / "profile"
PORTRAIT_PATH = ASSETS / "portrait-studio.webp"

# Real decimetre elevations downsampled to 15x15 from DepthWizard v1.1.0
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

MILESTONES = [
    ("2025", "Started B.Tech CSE (AI & ML)", ["GEC Jamui · Python, Java, and full-stack web systems."]),
    ("2026", "India Innovates, New Delhi", ["Presented SurakshaAI R&D at Bharat Mandapam."]),
    ("2026", "Chief Coordinator, TEJAS India", ["Led college hackathon ops, evaluation & registration."]),
    ("Now", "Shipping applied AI systems", ["KaushalYuva (live), NEXUS AI, and DepthWizard 3D."]),
]

AXES = [
    {
        "label": "Languages",
        "color": "#CCCCCC",
        "mark": '<path d="m8 6-6 6 6 6m8-12 6 6-6 6m-3-14-3 16"/>',
        "skills": ["Python", "TypeScript", "JavaScript (ES6+)", "Java", "SQL"],
    },
    {
        "label": "ML & Data",
        "color": "#DDDDDD",
        "mark": (
            '<path d="m5 16 7-10 7 10H5Z"/>'
            '<g fill="#252525"><circle cx="5" cy="16" r="2.4"/><circle cx="12" cy="6" r="2.4"/><circle cx="19" cy="16" r="2.4"/></g>'
        ),
        "skills": ["PyTorch", "LightGBM", "scikit-learn", "statsmodels", "TreeSHAP", "PuLP", "Pandas", "NumPy"],
    },
    {
        "label": "Web & Backend",
        "color": "#BEBEBE",
        "mark": '<rect x="2" y="3" width="20" height="7" rx="2"/><rect x="2" y="14" width="20" height="7" rx="2"/><path d="M6 6.5h2m-2 11h2"/>',
        "skills": ["Next.js", "React", "FastAPI", "Node.js", "Spring Boot", "Tailwind CSS", "Three.js", "SSE / REST"],
    },
    {
        "label": "Geo, Data & Ops",
        "color": "#AFAFAF",
        "mark": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="M2 9h20m-14 1v9"/>',
        "skills": ["PostgreSQL", "SQLite", "MongoDB", "rasterio", "Docker", "GitHub Actions", "pytest", "Playwright"],
    },
]

AWARDS = [
    ("Presenter", "India Innovates", "Bharat Mandapam, New Delhi", "#D2D2D2", "#B9B9B9"),
    ("Chief coordinator", "TEJAS India", "GEC Jamui · Judging & ops", "#C0C0C0", "#CFCFCF"),
    ("Systems builder", "SIH 2026", "MSDE, ISRO/SAC & AICTE tracks", "#BEBEBE", "#D0D0D0"),
    ("Participant", "IIT Bombay × AWS", "Techfest Campus to Cloud", "#AFAFAF", "#CFCFCF"),
]


def load_portrait_b64() -> str:
    if not PORTRAIT_PATH.exists():
        raise FileNotFoundError(f"Missing studio portrait at {PORTRAIT_PATH}")
    return base64.b64encode(PORTRAIT_PATH.read_bytes()).decode("ascii")


def write_svg(filename: str, content: str) -> None:
    (ASSETS / filename).write_text(content.strip() + "\n", encoding="utf-8")


def builder_pass(portrait_b64: str) -> str:
    return f'''<g class="pass">
    <rect x="137" y="-18" width="28" height="93" rx="2" fill="url(#strap)" />
    <path d="M143 -14v76m16 -76v76" stroke="#AEAEAE" stroke-opacity=".32" stroke-dasharray="1 3" />
    <rect x="142" y="66" width="18" height="33" rx="5" fill="#878787" />
    <rect x="133" y="62" width="36" height="17" rx="5" fill="url(#metal)" stroke="#CECECE" />
    <rect x="49" y="93" width="210" height="285" rx="15" fill="#0E0E0E" opacity=".65" />
    <g clip-path="url(#pass-edge)">
      <rect x="46" y="88" width="210" height="285" fill="#222222" />
      <rect x="46" y="88" width="210" height="36" fill="#D2D2D2" />
      <rect x="132" y="96" width="38" height="6" rx="3" fill="#222222" />
      <text x="60" y="114" class="mono" font-size="10.5" fill="#1D1D1D">BUILDER PASS</text>
      <text x="242" y="114" class="mono" font-size="10.5" fill="#1D1D1D" text-anchor="end">2026</text>
      <rect x="60" y="137" width="182" height="134" rx="8" fill="url(#photo)" />
      <g clip-path="url(#portrait-edge)">
        <circle cx="151" cy="212" r="59" fill="none" stroke="#AEAEAE" stroke-opacity=".28" />
        <image class="portrait" href="data:image/webp;base64,{portrait_b64}" x="79" y="135" width="144" height="144" />
      </g>
      <rect x="60.5" y="137.5" width="181" height="133" rx="7.5" fill="none" stroke="#929292" stroke-opacity=".37" />
      <text x="60" y="298" fill="#F4F4F4" font-size="25" font-weight="700" letter-spacing="-.7">Anurag Anand</text>
      <text x="61" y="318" fill="#C4C4C4" font-size="13.8">AI / ML &amp; Full-Stack</text>
      <path d="M61 333H241" stroke="#444444" />
      <text x="61" y="355" class="mono" fill="#CECECE" font-size="12">@aquasimp</text>
      <path d="M183 342v14m8 -14v14m9 -14v14m8 -14v14m7 -14v14m8 -14v14m10 -14v14m7 -14v14" stroke="#C6C6C6" stroke-width="1.3" />
      <path d="M187 342v14m11 -14v14m14 -14v14m7 -14v14m8 -14v14m10 -14v14" stroke="#D2D2D2" stroke-width="2.2" />
      <rect x="0" y="88" width="74" height="285" fill="url(#pass-light)" class="pass-sheen" />
    </g>
    <rect x="46.5" y="88.5" width="209" height="284" rx="14.5" fill="none" stroke="#888888" stroke-opacity=".58" />
  </g>'''


def build_journey(portrait_b64: str) -> None:
    layouts = [
        {
            "file": "journey.svg",
            "width": 896,
            "height": 432,
            "stage": (16, 16, 302, 400),
            "pass": "",
            "content": (356, 48),
            "heading_size": 48,
            "compact": False,
        },
        {
            "file": "journey-phone.svg",
            "width": 420,
            "height": 748,
            "stage": (12, 12, 396, 326),
            "pass": "translate(71 0) scale(.84)",
            "content": (22, 372),
            "heading_size": 38,
            "compact": True,
        },
    ]

    for layout in layouts:
        w, h = layout["width"], layout["height"]
        sx, sy, sw, sh = layout["stage"]
        cx, cy = layout["content"]
        compact = layout["compact"]
        rule_w = w - cx - sx - (10 if compact else 14)

        row_positions = [122, 184, 246, 314] if compact else [132, 193, 254, 325]
        spine_top = row_positions[0] - 5
        spine_len = row_positions[-1] - row_positions[0]
        rows = []
        for idx, (date, title, details) in enumerate(MILESTONES):
            current = idx == len(MILESTONES) - 1
            detail_lines = "".join(
                f'\n      <text x="66" y="{22 + li * 17}" class="detail">{escape(line)}</text>'
                for li, line in enumerate(details)
            )
            rows.append(
                f'''<g transform="translate(0 {row_positions[idx]})">
      <circle cx="5" cy="-5" r="5" class="{'current-dot' if current else 'milestone-dot'}" />
      <text x="19" y="0" class="mono {'current-date' if current else 'date'}">{escape(date)}</text>
      <text x="66" y="0" class="milestone">{escape(title)}</text>{detail_lines}
    </g>'''
            )

        timeline_markup = f'''<path d="M5 {spine_top}v{spine_len}" fill="none" stroke="#505050" stroke-width="1.5" />
    <path class="timeline-trace" d="M5 {spine_top}v{spine_len}" pathLength="{spine_len}" fill="none" stroke="#D2D2D2" stroke-width="2.2" stroke-linecap="round" />
    ''' + "\n    ".join(rows)

        pass_attr = f' transform="{layout["pass"]}"' if layout["pass"] else ""
        sub_txt = (
            "Applied ML, full-stack systems &amp; verifiable results."
            if compact
            else "Applied machine learning, full-stack web apps, and verifiable results."
        )
        eyebrow_y = -4 if compact else 0
        head_y = 32 if compact else 44
        sub_y = 58 if compact else 72
        rule_y = 82 if compact else 96

        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" id="still" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title description">
  <title id="title">Anurag Anand — The journey so far</title>
  <desc id="description">A hanging builder pass for Anurag Anand next to a timeline from GEC Jamui to India Innovates, TEJAS India Hackathon, and applied AI systems.</desc>
  <defs>
    <style>
      svg {{ font-family: system-ui, -apple-system, "Segoe UI", sans-serif; fill: #F4F4F4; }}
      .mono {{ font-family: ui-monospace, Consolas, monospace; font-weight: 700; }}
      .eyebrow {{ font-size: 11.5px; letter-spacing: 1.4px; fill: #BEBEBE; }}
      .headline {{ font-size: {layout["heading_size"]}px; font-weight: 700; letter-spacing: -1.6px; }}
      .subtitle {{ font-size: {13.5 if compact else 14.5}px; fill: #C1C1C1; }}
      .date, .current-date {{ font-size: 13px; fill: #C8C8C8; }}
      .current-date {{ fill: #EEEEEE; }}
      .milestone {{ font-size: {16 if compact else 17}px; font-weight: 650; }}
      .detail {{ font-size: {12.5 if compact else 13.8}px; fill: #C1C1C1; }}
      .milestone-dot {{ fill: #171717; stroke: #B9B9B9; stroke-width: 1.5; }}
      .current-dot {{ fill: #EEEEEE; }}
      .live-dot {{ fill: #BEBEBE; }}
      .pass {{ transform-origin: 151px 0; transform: rotate(-3.5deg); }}
      .portrait {{ filter: grayscale(1); }}
      .pass-sheen {{ opacity: 0; }}
      .timeline-trace {{ opacity: 0; stroke-dasharray: 18 {spine_len + 12}; stroke-dashoffset: 19; }}
      @media (prefers-reduced-motion: no-preference) {{
        .pass {{ animation: settle 2.8s ease-in-out; }}
        .pass-sheen {{ animation: pass-light 1.25s .46s ease-in-out; }}
        .timeline-trace {{ animation: trace 1.6s .45s ease-in-out; }}
        .current-dot {{ animation: arrive .65s 1.6s ease-out; }}
        .live-dot {{ animation: pulse 2.4s ease-in-out infinite; }}
      }}
      svg:target * {{ animation: none; }}
      @keyframes pass-light {{
        0% {{ transform: translateX(-25px) skewX(-12deg); opacity: 0; }}
        32%, 66% {{ opacity: .32; }}
        100% {{ transform: translateX(345px) skewX(-12deg); opacity: 0; }}
      }}
      @keyframes settle {{
        0%, 100% {{ transform: rotate(-3.5deg); }}
        23% {{ transform: rotate(2.3deg); }}
        49% {{ transform: rotate(-6.4deg); }}
        71% {{ transform: rotate(-2.4deg); }}
        88% {{ transform: rotate(-4.1deg); }}
      }}
      @keyframes trace {{
        0% {{ opacity: 0; stroke-dashoffset: 19; }}
        15%, 78% {{ opacity: 1; }}
        100% {{ opacity: 0; stroke-dashoffset: -{spine_len + 2}; }}
      }}
      @keyframes arrive {{
        0%, 100% {{ stroke: #EEEEEE; stroke-width: 0; stroke-opacity: 0; }}
        30% {{ stroke: #EEEEEE; stroke-width: 7; stroke-opacity: .35; }}
      }}
      @keyframes pulse {{
        0%, 100% {{ opacity: 1; }}
        50% {{ opacity: .35; }}
      }}
    </style>
    <linearGradient id="background" x2="1" y2="1">
      <stop stop-color="#262626" />
      <stop offset=".68" stop-color="#171717" />
      <stop offset="1" stop-color="#1D1D1D" />
    </linearGradient>
    <radialGradient id="stage" cx=".5" cy=".4" r=".74">
      <stop stop-color="#393939" />
      <stop offset="1" stop-color="#202020" />
    </radialGradient>
    <pattern id="grid" width="23" height="23" patternUnits="userSpaceOnUse">
      <path d="M23 0H0V23" fill="none" stroke="#B6B6B6" stroke-opacity=".11" />
    </pattern>
    <linearGradient id="strap">
      <stop stop-color="#454545" />
      <stop offset=".53" stop-color="#737373" />
      <stop offset="1" stop-color="#3C3C3C" />
    </linearGradient>
    <linearGradient id="metal" x2="0" y2="1">
      <stop stop-color="#D9D9D9" />
      <stop offset="1" stop-color="#777777" />
    </linearGradient>
    <linearGradient id="photo" x2="1" y2="1">
      <stop stop-color="#242424" />
      <stop offset="1" stop-color="#151515" />
    </linearGradient>
    <linearGradient id="pass-light">
      <stop stop-color="#FFFFFF" stop-opacity="0" />
      <stop offset=".52" stop-color="#FFFFFF" stop-opacity=".72" />
      <stop offset="1" stop-color="#FFFFFF" stop-opacity="0" />
    </linearGradient>
    <clipPath id="stage-edge"><rect width="{sw}" height="{sh}" rx="13" /></clipPath>
    <clipPath id="pass-edge"><rect x="46" y="88" width="210" height="285" rx="15" /></clipPath>
    <clipPath id="portrait-edge"><rect x="60" y="137" width="182" height="134" rx="8" /></clipPath>
  </defs>
  <rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="20" fill="url(#background)" stroke="#494949" />
  <g transform="translate({sx} {sy})">
    <g clip-path="url(#stage-edge)">
      <rect width="{sw}" height="{sh}" fill="url(#stage)" />
      <rect width="{sw}" height="{sh}" fill="url(#grid)" />
      <g{pass_attr}>
        {builder_pass(portrait_b64)}
      </g>
    </g>
    <rect x=".5" y=".5" width="{sw - 1}" height="{sh - 1}" rx="12.5" fill="none" stroke="#646464" stroke-opacity=".58" />
  </g>
  <g transform="translate({cx} {cy})">
    <circle cx="4" cy="{eyebrow_y - 4}" r="3.5" class="live-dot" />
    <text x="14" y="{eyebrow_y}" class="mono eyebrow">GEC JAMUI · BIHAR, INDIA</text>
    <text x="0" y="{head_y}" class="headline">The journey so far</text>
    <text x="1" y="{sub_y}" class="subtitle">{sub_txt}</text>
    <path d="M0 {rule_y}H{rule_w}" stroke="#464646" />
    {timeline_markup}
  </g>
</svg>'''
        write_svg(layout["file"], svg)


def layout_badges(skills: list[str], available: float, compact: bool) -> tuple[float, str]:
    font_size = 12 if compact else 13.5
    badge_height = 22 if compact else 26
    gap = 5 if compact else 6
    x, y = 0.0, 0.0
    badges: list[str] = []
    for idx, name in enumerate(skills):
        width = math.ceil(len(name) * font_size * 0.62) + (12 if compact else 18)
        if x > 0 and x + width > available:
            x = 0.0
            y += badge_height + gap
        badges.append(
            f'''<g class="badge" transform="translate({x:g} {y:g})" style="--stagger:{idx * 65}ms">
      <rect class="badge-light" width="{width}" height="{badge_height}" rx="6" fill="currentColor" fill-opacity=".07" stroke="currentColor" stroke-opacity=".43"/>
      <text x="{width / 2:g}" y="{badge_height / 2:g}" dy=".34em" class="skill" text-anchor="middle" font-size="{font_size}">{escape(name)}</text>
    </g>'''
        )
        x += width + gap
    return y + badge_height, "\n      ".join(badges)


def circuit_branch(cx: float, cy: float, rim: float, end_x: float, end_y: float, color: str, delay: str, compact: bool) -> tuple[str, str]:
    sx = 1 if end_x >= cx else -1
    sy = 1 if end_y >= cy else -1
    x = cx + sx * rim * math.sqrt(0.5)
    y = cy + sy * rim * math.sqrt(0.5)
    dx = abs(end_x - x) - (0 if compact else 14)
    dy = abs(end_y - y) - (10 if compact else 0)
    diagonal = min(dx, dy)
    route = (
        f"M{x:.3f} {y:.3f} h{sx * (dx - diagonal):.3f} v{sy * (dy - diagonal):.3f} "
        f"l{sx * diagonal:.3f} {sy * diagonal:.3f} L{end_x:.3f} {end_y:.3f}"
    )
    angle = math.degrees(math.atan2(sy, sx))
    trace = f'''<g fill="none" stroke="{color}" stroke-linecap="round" stroke-linejoin="round" style="{delay}">
      <path d="{route}" stroke-width="7" opacity=".09"/>
      <path d="{route}" stroke-width="1.8" opacity=".75"/>
      <path class="signal" d="{route}" pathLength="100"/>
      <path class="spark" d="{route}" pathLength="100" stroke="#F8F8F8"/>
    </g>'''
    sockets = f'''<g stroke="{color}" style="{delay}">
      <g transform="rotate({angle - 21.6:.2f} {cx:.2f} {cy:.2f})" fill="none" stroke-linecap="round">
        <circle cx="{cx:.2f}" cy="{cy:.2f}" r="{rim}" stroke-width="2.2" pathLength="100" stroke-dasharray="12 88"/>
        <circle class="launch" cx="{cx:.2f}" cy="{cy:.2f}" r="{rim}" stroke-width="7" pathLength="100" stroke-dasharray="12 88"/>
      </g>
      <circle cx="{x:.3f}" cy="{y:.3f}" r="3.3" fill="#1E1E1E" stroke-width="1.7"/>
      <circle class="arrival" cx="{end_x:.3f}" cy="{end_y:.3f}" r="8" fill="none" stroke-width="2"/>
      <circle cx="{end_x:.3f}" cy="{end_y:.3f}" r="4.3" fill="#202020" stroke-width="1.7"/>
      <circle cx="{end_x:.3f}" cy="{end_y:.3f}" r="1.5" fill="{color}" stroke="none"/>
    </g>'''
    return trace, sockets


def build_stack(portrait_b64: str) -> None:
    for compact, filename in [(False, "stack.svg"), (True, "stack-phone.svg")]:
        width = 420 if compact else 896
        margin = 12 if compact else 20
        box_width = 191 if compact else 312
        indent = 10 if compact else 16
        badge_top = 42 if compact else 46
        layouts = [layout_badges(axis["skills"], box_width - 2 * indent, compact) for axis in AXES]
        top_height = badge_top + max(layouts[0][0], layouts[1][0]) + indent
        bottom_height = badge_top + max(layouts[2][0], layouts[3][0]) + indent
        gutter = 126 if compact else 24
        height = round(2 * margin + top_height + gutter + bottom_height)
        cx = width / 2
        cy = margin + top_height + gutter / 2
        radius = 32 if compact else 55
        rim = radius + 12

        traces: list[str] = []
        sockets_list: list[str] = []
        cards: list[str] = []
        for idx, axis in enumerate(AXES):
            left = idx % 2 == 0
            top = idx < 2
            box_height = top_height if top else bottom_height
            x = margin if left else width - margin - box_width
            y = margin if top else height - margin - box_height
            end_x = x + box_width / 2 if compact else x + (box_width if left else 0)
            end_y = y + (box_height if top else 0) if compact else y + box_height / 2
            delay = f"--delay:{idx * 3 - 12}s"
            tr, sk = circuit_branch(cx, cy, rim, end_x, end_y, axis["color"], delay, compact)
            traces.append(tr)
            sockets_list.append(sk)

            side = box_width - 4 if left else 4
            entry = (
                f"M{box_width / 2:g} {box_height if top else 0:g} v{-4 if top else 4} H{side}"
                if compact
                else f"M{end_x - x:g} {end_y - y:g} H{side}"
            )
            bus = f"{entry} V{badge_top - 6} H{indent if left else box_width - indent}"
            cards.append(
                f'''<g class="axis" transform="translate({x:g} {y:g})" style="{delay}">
      <rect x=".5" y=".5" width="{box_width - 1:g}" height="{box_height - 1:g}" rx="10" fill="#252525" stroke="#515151"/>
      <g fill="none" stroke="{axis["color"]}" stroke-linecap="round" stroke-linejoin="round">
        <path d="{bus}" stroke-opacity=".22"/>
        <path d="{bus}" class="bus-pulse" pathLength="100" stroke-width="2"/>
      </g>
      <g transform="translate({indent} 12) scale(.77)" stroke="{axis["color"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" fill="none">{axis["mark"]}</g>
      <text x="{indent + 26}" y="28" class="heading" fill="{axis["color"]}">{escape(axis["label"])}</text>
      <g transform="translate({indent} {badge_top})" color="{axis["color"]}">{layouts[idx][1]}</g>
    </g>'''
            )

        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" id="still" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
  <title id="title">Anurag Anand’s tech stack</title>
  <desc id="desc">Four separate circuit axes connect Anurag to Languages, ML &amp; Data, Web &amp; Backend, and Geo, Data &amp; Ops.</desc>
  <style>
    text {{ font-family: system-ui, "Segoe UI", sans-serif; }}
    .heading {{ font-size: {14.5 if compact else 18.5}px; font-weight: 700; }}
    .skill {{ font-family: ui-monospace, Consolas, "Liberation Mono", monospace; fill: #F1F1F1; }}
    .portrait {{ filter: grayscale(1); }}
    .signal, .spark, .arrival, .launch, .bus-pulse {{ opacity: 0; }}
    .signal {{ stroke-width: 4; stroke-dasharray: 12 120; }}
    .spark {{ stroke-width: 2; stroke-dasharray: 3 129; }}
    .bus-pulse {{ stroke-dasharray: 20 110; }}
    @media (prefers-reduced-motion: no-preference) {{
      .launch {{ animation: send 12s var(--delay) ease-in-out infinite; }}
      .signal, .spark {{ animation: travel 12s var(--delay) linear infinite; }}
      .arrival {{ animation: receive 12s var(--delay) ease-out infinite; }}
      .bus-pulse {{ animation: distribute 12s var(--delay) linear infinite; }}
      .badge-light {{ animation: acknowledge 12s calc(var(--delay) + var(--stagger)) ease-in-out infinite; }}
    }}
    svg:target * {{ animation: none; }}
    @keyframes travel {{
      0% {{ opacity: 0; stroke-dashoffset: 12; }}
      2%, 9% {{ opacity: .95; }}
      11%, 100% {{ opacity: 0; stroke-dashoffset: -100; }}
    }}
    @keyframes send {{ 0%, 8%, 100% {{ opacity: 0; }} 2.5% {{ opacity: .42; }} }}
    @keyframes receive {{ 0%, 9%, 18%, 100% {{ opacity: 0; }} 11.5% {{ opacity: .72; }} }}
    @keyframes distribute {{
      0%, 10% {{ opacity: 0; stroke-dashoffset: 20; }}
      12%, 16% {{ opacity: .9; }}
      19%, 100% {{ opacity: 0; stroke-dashoffset: -100; }}
    }}
    @keyframes acknowledge {{
      0%, 14%, 21%, 100% {{ fill-opacity: .07; stroke-opacity: .43; }}
      17% {{ fill-opacity: .24; stroke-opacity: .98; }}
    }}
  </style>
  <defs>
    <radialGradient id="night"><stop stop-color="#373737"/><stop offset="1" stop-color="#1B1B1B"/></radialGradient>
    <clipPath id="face"><circle r="{radius}"/></clipPath>
  </defs>
  <rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="15" fill="url(#night)" stroke="#545454"/>
  {chr(10).join("  " + t for t in traces)}
  {chr(10).join("  " + c for c in cards)}
  <g transform="translate({cx:g} {cy:g})">
    <circle r="{rim}" fill="none" stroke="#707070" stroke-dasharray="1 3"/>
    <circle r="{radius + 6}" fill="#242424" stroke="#A2A2A2"/>
    <circle r="{radius}" fill="#1B1B1B"/>
    <image class="portrait" href="data:image/webp;base64,{portrait_b64}" x="{-radius * 1.15:.2f}" y="{-radius * 1.05:.2f}" width="{radius * 2.30:.2f}" height="{radius * 2.30:.2f}" clip-path="url(#face)"/>
    <circle r="{radius}" fill="none" stroke="#BBBBBB"/>
  </g>
  {chr(10).join("  " + s for s in sockets_list)}
</svg>'''
        write_svg(filename, svg)


def panel_shell(width: int, height: int, title: str, extra_css: str, contents: str) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" id="still" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-labelledby="title">
  <title id="title">{escape(title)}</title>
  <style>
    text {{ font-family: system-ui, "Segoe UI", sans-serif; fill: #F4F4F4; }}
    .mono {{ font-family: ui-monospace, Consolas, monospace; }}
    .label {{ font-weight: 700; }}
    .detail {{ fill: #CACACA; }}
    .accent {{ stroke: #B1B1B1; }}
    .glyph {{ fill: none; stroke: #C1C1C1; stroke-width: 1.8; stroke-linecap: round; stroke-linejoin: round; }}
    @media (prefers-reduced-motion: no-preference) {{
      .glyph .accent {{ animation: highlight 2.2s ease-in-out infinite; }}
      {extra_css}
    }}
    svg:target * {{ animation: none !important; }}
    @keyframes highlight {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .45; }} }}
    @keyframes packet {{ 0% {{ stroke-dashoffset: 18; opacity: 0; }} 15%, 85% {{ opacity: 1; }} 100% {{ stroke-dashoffset: -102; opacity: 0; }} }}
    @keyframes ring {{ 0%, 100% {{ stroke-opacity: .85; r: 16; }} 50% {{ stroke-opacity: .2; r: 20; }} }}
    @keyframes dot {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .35; }} }}
  </style>
  <defs>
    <linearGradient id="surface" x2="1" y2="1"><stop stop-color="#2D2D2D"/><stop offset=".65" stop-color="#1B1B1B"/><stop offset="1" stop-color="#232323"/></linearGradient>
    <pattern id="grid" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M10 0H0V10" fill="none" stroke="#BBBBBB" stroke-opacity=".14"/></pattern>
  </defs>
  <rect x=".5" y=".5" width="{width - 1}" height="{height - 1}" rx="14" fill="url(#surface)" stroke="#535353"/>
  {contents.strip()}
</svg>'''


def kaushalyuva_chart() -> str:
    # Inner coordinate space: 292 x 122
    bars = [
        ("Strict", 97, "#949494", 0.44),
        ("Moderate", 140, "#BEBEBE", 0.64),
        ("Permissive", 218, "#EFEFEF", 1.00),
    ]
    rows = []
    for i, (label, val, color, ratio) in enumerate(bars):
        y = 44 + i * 25
        bar_w = round(136 * ratio, 1)
        rows.append(
            f'<text x="12" y="{y + 9}" font-size="11.5" fill="#CACACA">{label}</text>'
            f'<rect x="92" y="{y}" width="136" height="9" rx="4.5" fill="#2C2C2C"/>'
            f'<rect x="92" y="{y}" width="{bar_w}" height="9" rx="4.5" fill="{color}"/>'
            f'<text x="278" y="{y + 9}" class="mono" font-size="11.5" font-weight="700" text-anchor="end" fill="#F4F4F4">{val}</text>'
        )
    return (
        '<rect x="12" y="10" width="268" height="22" rx="6" fill="#212121" stroke="#454545"/>'
        '<text x="146" y="25" class="mono" font-size="10.2" font-weight="700" text-anchor="middle" fill="#BEBEBE">'
        '12M WAPE: 6.93% naive → 3.41% (-50.8%)</text>'
        + "".join(rows)
    )


def nexus_chart() -> str:
    # Inner coordinate space: 292 x 122
    return '''<g class="glyph">
      <path d="M52 46 H240" stroke="#646464" stroke-width="2"/>
      <path d="M52 46 H240" stroke="#D2D2D2" stroke-width="3" stroke-dasharray="16 105" pathLength="100" class="packet"/>
      <path d="M92 42 l6 4 -6 4 M192 42 l6 4 -6 4" stroke="#D2D2D2" stroke-width="1.7"/>
      <circle cx="50" cy="46" r="16" fill="none" stroke="#D2D2D2" stroke-width="1.3" class="fault-ring"/>
      <circle cx="50" cy="46" r="11" fill="#202020" stroke="#D2D2D2" stroke-width="1.8"/>
      <circle cx="50" cy="46" r="3.5" fill="#D2D2D2" stroke="none"/>
      <circle cx="146" cy="46" r="11" fill="#262626" stroke="#AFAFAF" stroke-width="1.8"/>
      <circle cx="146" cy="46" r="3.5" fill="#AFAFAF" stroke="none"/>
      <circle cx="242" cy="46" r="11" fill="#262626" stroke="#DDDDDD" stroke-width="1.8"/>
      <circle cx="242" cy="46" r="3.5" fill="#DDDDDD" stroke="none"/>
    </g>
    <text x="50" y="74" font-size="11" font-weight="600" text-anchor="middle" fill="#B9B9B9">Stripe API</text>
    <text x="146" y="74" font-size="11" font-weight="600" text-anchor="middle" fill="#CACACA">Payments</text>
    <text x="242" y="74" font-size="11" font-weight="600" text-anchor="middle" fill="#CACACA">Gateway</text>
    <rect x="12" y="88" width="268" height="22" rx="6" fill="#1D1D1D" stroke="#4A4A4A"/>
    <text x="146" y="103" class="mono" font-size="10.2" font-weight="700" text-anchor="middle" fill="#DDDDDD">0 FP · 72 ms delay · 53/60 Top-3</text>'''


def depthwizard_chart() -> str:
    # Real 15x15 Philadelphia elevation wireframe inside 292 x 122
    def project(row: int, col: int) -> tuple[float, float]:
        return (148 + (col - row) * 8.0, 41 + (row + col) * 2.45 - HEIGHTS[row][col] * 0.165)

    polys: list[str] = []
    for row in range(14):
        for col in range(14):
            pts = [project(row, col), project(row, col + 1), project(row + 1, col + 1), project(row + 1, col)]
            d = "M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z"
            avg = (HEIGHTS[row][col] + HEIGHTS[row][col + 1] + HEIGHTS[row + 1][col + 1] + HEIGHTS[row + 1][col]) / 4
            stroke = "#A0A0A0" if avg < 60 else "#F2F2F2"
            fill = "#292929" if avg < 60 else "#464646"
            cls = ' class="roof"' if avg >= 60 else ""
            polys.append(f'<path{cls} d="{d}" stroke="{stroke}" stroke-width=".72" fill="{fill}"/>')
    return (
        '<text x="12" y="17" class="mono" font-size="9.6" fill="#C1C1C1">PHL tile · 0–21 m</text>'
        + "".join(polys)
    )


def build_projects() -> None:
    projects = [
        {
            "slug": "kaushalyuva",
            "eyebrow": "SIH 2026 · PS 26246 · LIVE ON VERCEL",
            "eyebrow_color": "#BEBEBE",
            "live": True,
            "name": "KaushalYuva",
            "result": "3.41% 12M forecast WAPE · 97–218 seats rebalanced",
            "drawing": kaushalyuva_chart(),
            "extra_css": ".live-pill { animation: dot 2s ease-in-out infinite; }",
        },
        {
            "slug": "nexus",
            "eyebrow": "AUTONOMOUS SRE · 108 EPISODE BENCHMARK",
            "eyebrow_color": "#DDDDDD",
            "live": False,
            "name": "NEXUS AI",
            "result": "95.0% RCA accuracy · 88.3% top-3 localization",
            "drawing": nexus_chart(),
            "extra_css": ".packet { animation: packet 2.2s linear infinite; } .fault-ring { animation: ring 2.2s ease-in-out infinite; }",
        },
        {
            "slug": "depth",
            "eyebrow": "SIH 2026 · PS 26175 · ISRO / SAC",
            "eyebrow_color": "#AFAFAF",
            "live": False,
            "name": "DepthWizard",
            "result": "2.23 m median error · 0.88 Pearson r (670k px)",
            "drawing": depthwizard_chart(),
            "extra_css": ".roof { animation: highlight 3.6s ease-in-out infinite; }",
        },
    ]

    for p in projects:
        # Desktop: 896 x 148
        eyebrow_x = 40 if p["live"] else 28
        live_dot = '<circle cx="32" cy="29" r="3.5" fill="#BEBEBE" class="live-pill"/>' if p["live"] else ""
        desktop = panel_shell(
            896,
            148,
            p["name"],
            p["extra_css"],
            f'''<rect x="1" y="1" width="5" height="146" rx="2" fill="{p["eyebrow_color"]}"/>
  {live_dot}
  <text x="{eyebrow_x}" y="33" class="mono" font-size="11.5" font-weight="700" letter-spacing="1.4" fill="{p["eyebrow_color"]}">{escape(p["eyebrow"])}</text>
  <text x="28" y="76" font-size="33" class="label">{escape(p["name"])}</text>
  <text x="28" y="110" font-size="18.5" fill="#B9B9B9">{escape(p["result"])}</text>
  <g transform="translate(578 13)">
    <rect width="292" height="122" rx="9" fill="#1D1D1D" stroke="#525252"/>
    <rect width="292" height="122" rx="9" fill="url(#grid)"/>
    {p["drawing"]}
  </g>''',
        )
        write_svg(f'{p["slug"]}.svg', desktop)

        # Mobile: 380 x 246
        m_eyebrow_x = 29 if p["live"] else 18
        m_live_dot = '<circle cx="21" cy="24" r="3" fill="#BEBEBE" class="live-pill"/>' if p["live"] else ""
        mobile = panel_shell(
            380,
            246,
            p["name"],
            p["extra_css"],
            f'''{m_live_dot}
  <text x="{m_eyebrow_x}" y="28" class="mono" font-size="10.5" font-weight="700" letter-spacing=".8" fill="{p["eyebrow_color"]}">{escape(p["eyebrow"])}</text>
  <text x="18" y="57" font-size="25" class="label">{escape(p["name"])}</text>
  <text x="18" y="80" font-size="13.8" fill="#B9B9B9">{escape(p["result"])}</text>
  <g transform="translate(24 94) scale(1.137)">
    <rect width="292" height="122" rx="9" fill="#1D1D1D" stroke="#525252"/>
    <rect width="292" height="122" rx="9" fill="url(#grid)"/>
    {p["drawing"]}
  </g>''',
        )
        write_svg(f'{p["slug"]}-phone.svg', mobile)


def build_campus() -> None:
    for compact, filename in [(False, "campus.svg"), (True, "campus-phone.svg")]:
        width = 380 if compact else 896
        height = len(AWARDS) * 84 if compact else 128
        entries: list[str] = []
        for idx, (role, event, context, bar_col, txt_col) in enumerate(AWARDS):
            x = 0 if compact else round(idx * width / len(AWARDS))
            y = idx * 84 if compact else 0
            sep = "M18 0h344" if compact else "M0 18v92"
            divider = f'\n      <path d="{sep}" stroke="#505050"/>' if idx else ""
            entries.append(
                f'''<g transform="translate({x} {y})">{divider}
      <path d="M21 {18 if compact else 23}v13" stroke="{bar_col}" stroke-width="3"/>
      <text x="31" y="{29 if compact else 34}" fill="{txt_col}" font-size="13.5" font-weight="700">{escape(role)}</text>
      <text x="19" y="{54 if compact else 70}" class="label" font-size="{20.5 if compact else 22.5}">{escape(event)}</text>
      <text x="20" y="{73 if compact else 96}" class="detail" font-size="{14 if compact else 13}">{escape(context)}</text>
    </g>'''
            )
        write_svg(filename, panel_shell(width, height, "Hackathons and leadership", "", "\n  ".join(entries)))


def build_contacts() -> None:
    buttons = [
        (
            "contact-email.svg",
            "Email me",
            '<rect x="1" y="4" width="22" height="16" rx="3"/><path d="m2 6 10 7L22 6"/>',
            True,
            116,
        ),
        (
            "contact-linkedin.svg",
            "LinkedIn",
            '<rect x="1" y="1" width="22" height="22" rx="4"/><path d="M7 10v8m5-8v8m0-5c0-4 6-4 6 0v5"/><circle cx="7" cy="6.5" r=".8"/>',
            False,
            116,
        ),
        (
            "contact-github.svg",
            "GitHub",
            '<circle cx="6" cy="5" r="2.5"/><circle cx="6" cy="19" r="2.5"/><circle cx="17" cy="5" r="2.5"/><path d="M6 8v8m11-8c0 6-9 6-11 8"/>',
            False,
            116,
        ),
        (
            "contact-live.svg",
            "Live App",
            '<circle cx="12" cy="12" r="9"/><path d="M9 12l6-4v8z" fill="#BEBEBE" stroke="none"/>',
            False,
            116,
        ),
    ]
    for filename, label, glyph, primary, width in buttons:
        bg = "#D7D7D7" if primary else "#252525"
        stroke = "#E7E7E7" if primary else "#616161"
        ink = "#1E1E1E" if primary else "#EAEAEA"
        icon_stroke = ink if primary else ("#BEBEBE" if label == "Live App" else "#EAEAEA")
        svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="44" viewBox="0 0 {width} 44" role="img" aria-label="{escape(label)}">
  <rect x=".5" y=".5" width="{width - 1}" height="43" rx="9" fill="{bg}" stroke="{stroke}"/>
  <g transform="translate(11 12) scale(.82)" fill="none" stroke="{icon_stroke}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{glyph}</g>
  <text x="37" y="28" font-family="system-ui, Segoe UI, sans-serif" font-size="14.5" font-weight="650" fill="{ink}">{escape(label)}</text>
</svg>'''
        write_svg(filename, svg)


def main() -> None:
    portrait_b64 = load_portrait_b64()
    build_journey(portrait_b64)
    build_stack(portrait_b64)
    build_projects()
    build_campus()
    build_contacts()
    print("Generated all profile SVGs successfully.")


if __name__ == "__main__":
    main()
