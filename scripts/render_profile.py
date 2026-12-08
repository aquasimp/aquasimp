"""Rebuild the desktop and phone SVGs from the portrait and the recorded project data."""

import base64
from html import escape
from pathlib import Path


ASSETS = Path(__file__).resolve().parents[1] / "assets" / "profile"
PORTRAIT = "data:image/jpeg;base64," + base64.b64encode((ASSETS / "portrait.jpg").read_bytes()).decode()
WHITE, MUTED, LINE = "#f4f7ff", "#bdcbe0", "#35455e"
MINT, PEACH, BLUE, LILAC = "#86e5ce", "#ffab91", "#9dbdff", "#cfb5ff"
FONT = "Segoe UI,Arial,sans-serif"
MONO = "Consolas,Menlo,monospace"


def rect(x, y, w, h, fill, radius=0, stroke="none"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" stroke="{stroke}"/>'


def path(d, stroke, width=1, fill="none", extra=""):
    return f'<path d="{d}" stroke="{stroke}" stroke-width="{width}" fill="{fill}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def circle(x, y, radius, fill, stroke="none", width=1):
    return f'<circle cx="{x}" cy="{y}" r="{radius}" fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>'


def text(x, y, content, size, color=WHITE, weight=400, mono=False, align="start", spacing=0):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="{MONO if mono else FONT}" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{align}" letter-spacing="{spacing}">'
            f'{escape(content)}</text>')


def group(x, y, body):
    return f'<g transform="translate({x} {y})">{body}</g>'


DEFS = """
<linearGradient id="bg" x2="1" y2="1" gradientUnits="objectBoundingBox">
  <stop stop-color="#202e49"/><stop offset=".48" stop-color="#141f33"/><stop offset="1" stop-color="#101925"/>
</linearGradient>
<linearGradient id="card" x2="0" y2="1"><stop stop-color="#283a54"/><stop offset="1" stop-color="#182535"/></linearGradient>
<linearGradient id="ribbon"><stop stop-color="#4d6593"/><stop offset=".48" stop-color="#a6bde3"/><stop offset="1" stop-color="#506b9a"/></linearGradient>
<pattern id="grid" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M18 0H0V18" fill="none" stroke="#819bbb" opacity=".18" stroke-width=".8"/></pattern>
<style>
  .swing {transform-origin:161px 3px;animation:swing 4.5s ease-in-out 2}
  .satellite {transform-origin:center;transform-box:fill-box;animation:orbit 14s linear 1}
  .signal {stroke-dasharray:4 110;animation:signal 3.3s linear 3}
  @keyframes swing{0%,100%{transform:rotate(-1deg)}50%{transform:rotate(1.5deg)}}
  @keyframes orbit{to{transform:rotate(360deg)}}
  @keyframes signal{to{stroke-dashoffset:-114}}
  @media(prefers-reduced-motion:reduce){.swing,.satellite,.signal{animation:none!important}}
</style>
"""


def write(name, w, h, title, desc, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
           f'width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="t d">\n'
           f'<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc>\n'
           f'<defs>{DEFS}</defs>\n{rect(1,1,w-2,h-2,"url(#bg)",16,LINE)}\n{body}\n</svg>\n')
    (ASSETS / (name + ".svg")).write_text(svg, encoding="utf-8")


def photo(x, y, w, h, radius, zoom=1.0):
    """The crop and its centre are layout choices; the source photograph stays intact."""
    photo_width = max(w, h * 630 / 605) * zoom
    photo_height = photo_width * 605 / 630
    left = x + w / 2 - photo_width * .52
    top = min(y, max(y + h - photo_height, y + h / 2 - photo_height * .475))
    return (f'<defs><clipPath id="photo"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}"/></clipPath></defs>'
            f'<image x="{left:.2f}" y="{top:.2f}" width="{photo_width:.2f}" height="{photo_height:.2f}" '
            f'xlink:href="{PORTRAIT}" clip-path="url(#photo)"/>')


def barcode(x, y):
    widths = [2, 1, 3, 1, 1, 4, 2, 1, 3, 2, 1, 2, 3, 1, 2]
    bars = []
    for i, width in enumerate(widths):
        bars.append(rect(x, y, width, 13, [MINT, BLUE, WHITE][i % 3]))
        x += width + 2
    return "".join(bars)


TIMELINE = [
    ("2025", "Started at GEC Jamui", "Computer science, specialising in AI and ML."),
    ("2026", "Presented SurakshaAI", "India Innovates, Bharat Mandapam, New Delhi."),
    ("2026", "Coordinated TEJAS India", "Chief hackathon coordinator at my college."),
    ("NOW", "Building applied ML projects", "Forecasts, incident diagnosis and satellite imagery."),
]


def journey():
    card = (rect(50,99,225,290,"#0b111b",14) + rect(47,94,225,290,"url(#card)",14,"#658196")
            + rect(47,94,225,41,MINT,13) + rect(47,116,225,17,MINT)
            + text(60,121,"ENGINEERING PASS",13,"#142d31",700,True,spacing=1)
            + text(256,121,"GEC",13,"#142d31",700,True,align="end")
            + rect(61,145,197,145,"#121a28",7,"#60758b") + photo(63,147,193,141,6,1.18)
            + text(62,321,"Anurag Anand",26,WHITE,700) + text(63,344,"Computer science · AI / ML",14,MUTED)
            + path("M63 354H257",LINE) + text(63,374,"@aquasimp",13,MINT,600,True) + barcode(194,361))
    collar = (path("M133 1L152 82H168L154 1","none",0,"url(#ribbon)")
              + path("M187 1L168 82H152L166 1","none",0,"url(#ribbon)")
              + path("M145 3L160 74M176 3L160 74","#d5e0f0",.8,extra='stroke-dasharray="3 4"')
              + rect(150,75,20,24,"#b5cad3",6,"#d8e6e8") + rect(155,79,10,13,"#283550",3)
              + rect(142,96,36,6,"#10252c",3))
    left = (rect(14,14,299,398,"#17243a",12,LINE) + rect(15,15,297,396,"url(#grid)",12)
            + '<g class="swing">' + card + collar + '</g>')
    right = (text(345,48,"JAMUI, BIHAR  /  INDIA",12,MINT,650,True,spacing=1.7)
             + text(342,100,"My engineering journey",39,WHITE,730,spacing=-1.1)
             + path("M345 122H868",LINE) + path("M354 156V357","#687f9d",1.8))
    for i,(year,title,sub) in enumerate(TIMELINE):
        y = 160 + i * 66
        right += (circle(354,y-4,5,MINT if i==3 else "#1b2637",MINT if i==3 else BLUE,2)
                  + text(372,y,year,13,MINT if i==3 else BLUE,700,True)
                  + text(432,y+2,title,21,WHITE,650) + text(432,y+25,sub,15,MUTED))
    desc = "Anurag Anand’s engineering pass and timeline, from joining GEC Jamui in 2025 to SurakshaAI, TEJAS and applied ML."
    write("journey",896,426,"Anurag Anand’s engineering journey",desc,left+right)

    phone = (rect(13,13,364,150,"url(#card)",12,LINE) + rect(14,14,361,148,"url(#grid)",12)
             + photo(24,24,104,127,8,1.65) + text(145,44,"ENGINEERING PASS",12,MINT,650,True,spacing=1)
             + text(143,78,"Anurag Anand",28,WHITE,700) + text(145,102,"GEC Jamui  ·  AI / ML",15,MUTED)
             + text(145,132,"@aquasimp",13,BLUE,550,True) + barcode(306,118)
             + text(22,203,"My engineering journey",27,WHITE,700,spacing=-.6)
             + path("M27 234V371","#7586a2",1.7))
    for i,(year,title,_) in enumerate(TIMELINE):
        y=239+i*45
        phone += (circle(27,y-5,4.5,MINT if i==3 else "#1b2637",MINT if i==3 else BLUE,1.6)
                  + text(40,y,year,13,BLUE if i<3 else MINT,640,True) + text(90,y,title,16,WHITE,600))
    write("journey-phone",390,404,"Anurag Anand’s engineering journey",desc,phone)


STACK = [
    ("Languages", BLUE, [["Python","TypeScript"],["Java","JavaScript","SQL"]]),
    ("ML & data", MINT, [["PyTorch","LightGBM"],["scikit-learn","pandas"]]),
    ("Web apps", PEACH, [["Next.js","React","FastAPI"],["Node.js","Three.js"]]),
    ("Tools & storage", LILAC, [["PostgreSQL","Docker"],["GitHub Actions","pytest"]]),
]


def skill_box(x,y,w,h,cat,compact):
    title,color,rows=cat
    out = rect(x,y,w,h,"#1c2b40",10,LINE) + rect(x+1,y+15,3,21,color,1)
    out += text(x+14,y+30,title,17 if compact else 20,color,680)
    out += path(f"M{x+14} {y+43}h{w-28}",LINE)
    for r,tags in enumerate([] if compact else rows):
        pos=x+15
        for tag in tags:
            width=round(len(tag)*8.0)+20
            out += rect(pos,y+54+r*31,width,24,"#182438",5,"#455872")
            out += text(pos+10,y+71+r*31,tag,13.2,WHITE,450,True)
            pos += width+7
    if compact:
        lines = [item for row in rows for item in row]
        for i, tag in enumerate(lines):
            out+=text(x+14,y+64+i*17,tag,14,MUTED,450)
    return out


def tech_stack():
    w,h=896,340
    body=rect(1,1,w-2,h-2,"url(#grid)",16)
    for left,top,cat in zip([True,False,True,False],[True,True,False,False],STACK):
        x=18 if left else 604
        y=18 if top else 183
        body+=skill_box(x,y,274,138,cat,False)
        sx=292 if left else 604
        sy=y+69
        dx=396 if left else 500
        dy=149 if top else 191
        sign=1 if left else -1
        d=f"M{sx} {sy}h{20*sign}L{dx-11*sign} {dy}H{dx}"
        body+=path(d,cat[1],1.4)+path(d,WHITE,2,extra='class="signal"')+circle(sx,sy,3.2,"#141e31",cat[1],1.5)
    body+=circle(448,170,57,"#172438","#59748b",1)
    body+=circle(448,170,52,"#172438",MINT,1.4)
    body+=photo(403,125,90,90,45,2.4)
    body+=('<g class="satellite">'+path("M390 170a58 58 0 0 1 22-45 M506 170a58 58 0 0 1-22 45",MINT,3)+'</g>')
    desc="Four groups around Anurag’s portrait show the languages, ML libraries, web frameworks and tools used in his projects."
    write("stack",w,h,"Tools I use",desc,body)
    phone=rect(1,1,388,442,"url(#grid)",16)+circle(195,50,31,"#1c2b40",MINT,1.5)+photo(168,23,54,54,27,2.4)
    phone+=path("M195 82v6H102v12m93-12h93v12",BLUE,1.5)
    for i,cat in enumerate(STACK):
        phone+=skill_box(13+(i%2)*187,101+(i//2)*167,177,155,cat,True)
    write("stack-phone",390,436,"Tools I use",desc,phone)


# Mean elevations in decimetres, reduced to a 15x15 grid from the released
# DepthWizard v1.1.0 prediction raster test_PHL_4517_crop0_pred.tif.
HEIGHTS = [[1,1,1,1,1,1,6,24,8,6,12,15,24,3,1],[1,1,1,137,142,119,65,33,1,1,1,1,1,1,1],[1,1,15,193,202,193,152,110,1,26,43,10,10,1,0],[2,1,7,75,111,169,165,105,1,41,64,50,79,63,22],[82,91,68,10,2,156,189,105,18,38,24,51,30,34,10],[96,113,114,31,4,185,204,95,8,26,40,45,26,69,8],[88,98,34,3,10,201,198,68,5,32,13,17,41,68,2],[88,93,32,27,45,208,187,27,19,73,24,27,57,64,1],[98,74,17,12,77,207,167,8,46,72,19,10,68,58,8],[28,7,11,5,101,183,131,2,43,62,12,42,66,38,32],[1,0,1,2,116,166,110,1,52,70,32,46,77,29,39],[1,2,8,9,129,146,85,5,68,65,27,60,84,14,61],[1,7,3,16,167,153,49,7,74,58,8,43,84,3,61],[21,1,1,38,174,161,31,27,77,59,19,52,69,5,78],[5,1,1,57,174,160,15,27,70,43,15,13,17,13,77]]


def relief():
    def project(row,col):
        return (130+(col-row)*7.5, 40+(row+col)*2.45-HEIGHTS[row][col]*.18)
    drawing = ""
    for row in range(14):
        for col in range(14):
            points=[project(row,col),project(row,col+1),project(row+1,col+1),project(row+1,col)]
            d="M"+"L".join(f"{x:.1f},{y:.1f}" for x,y in points)+"Z"
            height=sum(HEIGHTS[rr][cc] for rr,cc in [(row,col),(row,col+1),(row+1,col+1),(row+1,col)])/4
            stroke=LILAC if height<60 else PEACH
            fill="#22344c" if height<60 else "#463d52"
            drawing+=path(d,stroke,.72,fill)
    return drawing


def seats():
    parts = []
    for i,(name,n) in enumerate([("Strict",97),("Moderate",140),("Permissive",218)]):
        y=21+i*28
        parts.append(text(9,y+9,name,13.5,MUTED,450))
        parts.append(rect(87,y,n*.52,10,[BLUE,MINT,PEACH][i],3))
        parts.append(text(97+n*.52,y+9,str(n),14,WHITE,650,True))
    return "".join(parts)


def outage():
    d="M37 53H220"
    body=path(d,"#638097",2)+path(d,PEACH,3,extra='class="signal"')
    for x in [78,170]:
        body+=path(f"M{x} 49l5 4-5 4",PEACH,1.6)
    for name,x,color in [("Stripe",36,PEACH),("Payments",128,LILAC),("Gateway",220,BLUE)]:
        body+=circle(x,53,12,"#1a273b",color,1.5)+circle(x,53,3.5,color)
        body+=text(x,85,name,14,MUTED,550,align="middle")
    return body


PROJECTS = [
    ("kaushalyuva","KaushalYuva","Training seats in Gorakhpur","97 to 218 seats under different donor rules",MINT,seats),
    ("nexus","NEXUS AI","Tracing a service outage","Faulty service in the top three in 53 of 60 cases",PEACH,outage),
    ("depth","Depth Wizard","Height from a single image","2.23 m median absolute error on 20 test crops",LILAC,relief),
]


def project_banners():
    for key,title,subject,metric,color,chart in PROJECTS:
        body=(rect(1,1,5,142,color,2)+text(26,35,subject.upper(),13,color,650,True,spacing=1.5)
              + text(24,83,title,38,WHITE,700,spacing=-.8) + text(26,116,metric,17,MUTED)
              + rect(602,12,275,121,"#121e31",10,LINE)+rect(603,13,273,119,"url(#grid)",10)
              + group(609,15,chart()))
        write(key,896,146,title,metric,body)
        phone=(text(18,29,subject.upper(),11,color,650,True,spacing=.7)
               + text(17,63,title,30,WHITE,700) + text(18,89,metric,14,MUTED)
               + rect(14,103,362,111,"#121e31",10,LINE)+rect(15,104,360,109,"url(#grid)",10)
               + group(68,104,chart()))
        write(key+"-phone",390,227,title,metric,phone)


EVENTS=[
    ("PRESENTER","India Innovates","Bharat Mandapam, New Delhi",MINT),
    ("CHIEF COORDINATOR","TEJAS India","GEC Jamui",PEACH),
    ("ORGANISER","InnovateX 2.0","24-hour national hackathon",LILAC),
]


def events():
    for phone in [False,True]:
        body=""
        for i,(role,event,venue,color) in enumerate(EVENTS):
            x=20 if phone else 20+294*i
            y=16+76*i if phone else 22
            if not phone and i:
                body+=path(f"M{x-13} 23v73",LINE)
            if phone and i:
                body+=path(f"M20 {y-7}h350",LINE)
            body+=rect(x,y+1,3,14,color,1)+text(x+10,y+13,role,12,color,650,True,spacing=.65)
            body+=text(x,y+(38 if phone else 51),event,21 if phone else 25,WHITE,670)
            body+=text(x,y+(58 if phone else 76),venue,14 if phone else 16,MUTED)
        write("campus"+("-phone" if phone else ""),390 if phone else 896,242 if phone else 125,
              "Hackathons and campus","Roles in India Innovates, TEJAS India and InnovateX 2.0.",body)


def contacts():
    icons = {
        "Email": path("M2 5h20v14H2z M2 5l10 8L22 5",MINT,1.6),
        "LinkedIn": rect(2,2,20,20,"none",3,BLUE)+text(4,18,"in",16,BLUE,700),
        "GitHub": path("M6 5v13m12-13v3c0 5-12 2-12 8",LILAC,1.8)+circle(6,4,2.2,"#192538",LILAC,1.7)+circle(6,19,2.2,"#192538",LILAC,1.7)+circle(18,4,2.2,"#192538",LILAC,1.7),
    }
    for name,icon in icons.items():
        body=group(11,10,icon)+text(44,27,name,15,WHITE,600)
        write("contact-"+name.lower(),122,42,name,name,body)


if __name__ == "__main__":
    journey()
    tech_stack()
    project_banners()
    events()
    contacts()
