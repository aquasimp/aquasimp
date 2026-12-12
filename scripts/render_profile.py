"""Build the static desktop and narrow-screen artwork with Python 3."""

from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets" / "profile"
INK = "#123658"
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "'Segoe UI', Arial, sans-serif"


def text(x, y, label, size, *, font=SANS, color=INK, weight=400, spacing=0):
    return (
        f'<text x="{x}" y="{y}" font-family="{font}" font-weight="{weight}" '
        f'font-size="{size}" fill="{color}" letter-spacing="{spacing}">{escape(label)}</text>'
    )


def save(name, mobile, width, height, title, body):
    suffix = "-mobile" if mobile else ""
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
     viewBox="0 0 {width} {height}" role="img">
<title>{escape(title)}</title>
<defs><clipPath id="frame"><rect width="{width}" height="{height}" rx="18"/></clipPath></defs>
<g clip-path="url(#frame)">
{body}
</g>
</svg>
"""
    (ASSETS / f"{name}{suffix}.svg").write_text(svg, encoding="utf-8", newline="\n")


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


def landscape(mobile):
    # The three ridges and the path use a common coordinate system in both layouts.
    birds = "translate(102 -172)" if mobile else "translate(0 0)"
    return f'''<defs>
  <linearGradient id="sun" x2="0" y2="1">
    <stop stop-color="#ffb14d"/><stop offset="1" stop-color="#ffe49a"/>
  </linearGradient>
  <path id="pine" d="M0 0l-4 11 2-1-5 10 4-2-6 12 8-2v6h2v-6l8 2-6-12 4 2-5-10 2 1Z"/>
</defs>
<circle cx="758" cy="123" r="99" fill="#fff4d2" opacity=".52"/>
<circle cx="758" cy="123" r="82" fill="url(#sun)"/>
<g fill="#fffefa" opacity=".92">
  <path d="M457 77q6-9 25-8 8-16 30-12 19-35 52-10 16-1 23 12 22-4 30 9 22 0 27 9Z"/>
  <path d="M825 61q10-12 31-10 16-23 38-12 22-41 66-27v49Z"/>
  <path d="M573 89h143q-12-7-33-6-22-17-38-1-50-4-72 7Z"/>
</g>
<g transform="{birds}" stroke="#214966" fill="none" stroke-width="2" stroke-linecap="round">
  <path d="M634 48q6-1 10 5 3-7 11-8M661 63q5 0 8 4 2-5 8-6M676 32q5 1 7 5 3-5 9-5"/>
</g>
<path fill="#a4cfda" d="M345 242l170-102 30 5 47-28 20 4 24-13 64 35 55-40 36 22 55-36 47 12 67-42v201H345Z"/>
<path fill="#75b3c6" d="M420 230l151-87 28 7 84-34 65 47 48-33 47-10 56-36 15 3 46-15v188H420Z"/>
<path fill="#448cac" d="M359 256l149-67 113-54 55 25 43 6 79 43 162-81v132H359Z"/>
<path fill="#316995" d="M594 260l151-87 54-17 69-45 20 8 34-22 38-7v170Z"/>
<path fill="#85caba" d="M156 260Q310 258 460 208T737 194Q831 167 960 127V260Z"/>
<path fill="#419f96" d="M375 260Q481 195 589 189T816 222L960 192V260Z"/>
<path fill="#247881" d="M458 260Q587 204 698 206Q859 176 960 129V260Z"/>
<path fill="#125669" d="M575 260C711 226 771 240 960 163V260Z"/>
<path fill="#ffe1a4" d="M736 194c-71 16 63 9 41 27-11 10-116 13-122 39h-63c18-32 158-32 172-42 10-9-109-7-28-24Z"/>
<g fill="#125669">
  <use href="#pine" transform="translate(819 167) scale(1.35)"/>
  <use href="#pine" transform="translate(835 176) scale(.94)"/>
  <use href="#pine" transform="translate(856 143) scale(1.8)"/>
  <use href="#pine" transform="translate(873 153) scale(1.42)"/>
  <use href="#pine" transform="translate(890 131) scale(1.9)"/>
</g>
<g fill="#103e59">
  <path d="M740 260Q861 234 960 189V260Z"/>
  <use href="#pine" transform="translate(902 145) scale(2.45)"/>
  <use href="#pine" transform="translate(927 101) scale(3.55)"/>
  <use href="#pine" transform="translate(953 134) scale(2.6)"/>
  <use href="#pine" transform="translate(863 180) scale(1.6)"/>
  <use href="#pine" transform="translate(875 195) scale(1.05)"/>
</g>
<g fill="none" stroke="#fffde8" stroke-width="1.7">
  <path stroke-dasharray="4 6" d="M480 215L621 135 739 192 868 111"/>
  <g fill="#ffb94e" stroke-width="3">
    <circle cx="480" cy="215" r="5"/><circle cx="621" cy="135" r="6"/>
    <circle cx="739" cy="192" r="5"/><circle cx="868" cy="111" r="6"/>
  </g>
</g>'''


def banner(mobile):
    w, h = (480, 242) if mobile else (960, 260)
    art = "translate(-10 112) scale(.51)" if mobile else "translate(96 26) scale(.90)"
    copy = "translate(26 32) scale(.74)" if mobile else "translate(46 61)"
    body = f'''<defs>
  <linearGradient id="sky" x1="0" y1=".5" x2="1" y2="0">
    <stop stop-color="#fff9e9"/><stop offset=".36" stop-color="#f7f8ed"/>
    <stop offset=".72" stop-color="#c9ecf4"/><stop offset="1" stop-color="#99d7f3"/>
  </linearGradient>
</defs>
<rect width="{w}" height="{h}" fill="url(#sky)"/>
<g transform="{art}">{landscape(mobile)}</g>
<g transform="{copy}">
  <path fill="#147777" d="M10-17l3 10 10 3-10 3-3 10-3-10-10-3 10-3Z"/>
  {text(36, 2, "JAMUI, INDIA", 16, color="#13656c", weight=700, spacing=3)}
  {text(-3, 84, "Anurag Anand", 74, font=SERIF, spacing=-3)}
  {text(0, 133, "Backend engineering & applied ML", 26, weight=500)}
</g>'''
    save("anurag", mobile, w, h, "Anurag Anand · Backend engineering & applied ML", body)


def surface():
    """Project the original DepthWizard sample as an isometric height field."""
    def project(i, j):
        return f"{168 + 12 * (j - i)},{55 + 3.6 * (i + j) - .337 * HEIGHTS[i][j]:.1f}"

    faces = []
    for i in range(14):
        for j in range(14):
            corners = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
            mean = sum(HEIGHTS[a][b] for a, b in corners) / 4
            palette = ["#fff7e7", "#ffdda5", "#ffbd81", "#ff9563", "#f9764a"]
            color = palette[min(4, int(mean / 40))]
            points = " ".join(project(a, b) for a, b in corners)
            faces.append(f'<polygon points="{points}" fill="{color}"/>')
    return '<g stroke="#9f4735" stroke-width="1" stroke-linejoin="round">\n' + "\n".join(faces) + "\n</g>"


def scorecards():
    return '''<g stroke-linejoin="round" stroke-width="2">
  <g transform="translate(70 38) rotate(-13)">
    <rect width="144" height="100" rx="10" fill="#98bfe9" stroke="#275990"/>
    <path d="M12 16h86M12 29h42" stroke="#275990" stroke-width="5" stroke-linecap="round"/>
  </g>
  <g transform="translate(121 10) rotate(8)">
    <rect width="151" height="105" rx="10" fill="#fffdf6" stroke="#275990"/>
    <path d="M0 26V10Q0 0 10 0H141Q151 0 151 10V26Z" fill="#4478c2" stroke="#275990"/>
    <path d="M16 13h32" stroke="white" stroke-width="5" stroke-linecap="round"/>
    <circle cx="136" cy="13" r="4" fill="#ffe19a" stroke="none"/>
    <path d="M20 48h83M20 67h46M20 86h68" stroke="#acc9ed" stroke-width="6" stroke-linecap="round"/>
  </g>
  <circle cx="244" cy="79" r="29" stroke="#215185" fill="#ffcc65"/>
  <path d="M230 79l10 10 18-21" stroke="#214d7d" stroke-width="6" stroke-linecap="round" fill="none"/>
  <path d="M276 49l10-12m-2 21 16-5M55 68l-15-5m16 17-11 4" stroke="#4278b5" stroke-linecap="round"/>
</g>'''


def allocation():
    return '''<g stroke="#186968" stroke-width="2" stroke-linejoin="round">
  <circle cx="235" cy="51" r="35" fill="#ffce64" stroke="none"/>
  <path d="M60 94h228M38 103h166m18 0h82" fill="none" stroke-linecap="round"/>
  <path d="M83 93V65h26v28m12 0V49h26v44m12 0V29h26v64" fill="#57c1aa"/>
  <path d="M54 48l51-23 24 5 30-19m-12-1 12 1-4 12" stroke-width="3" stroke-linecap="round" fill="none"/>
  <g transform="translate(196 43)">
    <path d="M42 30v20h14V30" fill="#fff9e6"/>
    <path d="M0 37 19 0h82L82 37Z" fill="#206e85"/>
    <path d="M6 25h82M13 12h82M40 0 21 37M60 0 41 37M81 0 62 37" stroke="#c0f7ec" stroke-width="1.6"/>
  </g>
</g>'''


def project(mobile, name, label, stack, paper, accent, illustration):
    w, h = (480, 108) if mobile else (960, 116)
    art = "translate(279 16) scale(.57)" if mobile else "translate(588 0)"
    x, size, small = (24, 38, 18) if mobile else (44, 44, 21)
    body = f'''<rect width="{w}" height="{h}" fill="{paper}"/>
<g transform="{art}">{illustration}</g>
{text(x, 56 if mobile else 57, label, size, font=SERIF, spacing=-1)}
{text(x + 1, 86 if mobile else 91, stack, small, color=accent, weight=600)}'''
    save(name, mobile, w, h, f"{label} · {stack}", body)


if __name__ == "__main__":
    for mobile in (False, True):
        banner(mobile)
        project(mobile, "invictus", "Invictus", "Java 21 · Spring Boot · React",
                "#e1efff", "#25578d", scorecards())
        project(mobile, "training", "KaushalYuva", "Next.js · FastAPI · PuLP",
                "#dbf5ed", "#15655c", allocation())
        project(mobile, "terrain", "DepthWizard", "PyTorch · Three.js",
                "#ffeedc", "#97442a", surface())
