"""Generates the SVG assets for the GitHub profile README.
Usage:  python build.py
Optional: put your photo at assets/profile.png (or .jpg) BEFORE running to embed it in the hero banner.
"""
import base64, glob, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

# ---- Theme (edit here to change colours everywhere) ----
BG, PANEL, BORDER = "#060B1A", "#0A1430", "#1B3A7A"
BLUE, CYAN, RED = "#2F6BFF", "#3DA5FF", "#FF2D3D"
TEXT, MUTED = "#EAF0FF", "#7F90B8"

STYLE = """<style>
.h{font-family:Impact,'Arial Black','Segoe UI',sans-serif}
.m{font-family:'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace}
@keyframes blink{50%{opacity:0}}
@keyframes pulse{0%,100%{opacity:.5}50%{opacity:1}}
@keyframes dash{to{stroke-dashoffset:-60}}
.blink{animation:blink 1s step-end infinite}
.pulse{animation:pulse 2.2s ease-in-out infinite}
.flow{animation:dash 3s linear infinite}
</style>"""

DEFS = f"""<defs>
<linearGradient id="gb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6FB4FF"/><stop offset="1" stop-color="#1F4FE0"/></linearGradient>
<linearGradient id="gr" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{RED}"/></linearGradient>
<radialGradient id="glow" cx="0.8" cy="0.4" r="0.7"><stop offset="0" stop-color="{BLUE}" stop-opacity="0.45"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<radialGradient id="glow2" cx="0.1" cy="0.9" r="0.6"><stop offset="0" stop-color="{RED}" stop-opacity="0.18"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="36" height="36" patternUnits="userSpaceOnUse"><path d="M36 0H0V36" fill="none" stroke="{BLUE}" stroke-opacity="0.09"/></pattern>
</defs>"""

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{title}">'
            f'<title>{title}</title>{STYLE}{DEFS}'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="{BG}" stroke="{BORDER}" stroke-opacity="0.6"/>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#grid)"/>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#glow)"/>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#glow2)"/>'
            f'{body}</svg>')

def save(name, s):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f: f.write(s)

def slashes(x, y, s=1.0):
    return "".join(f'<polygon class="pulse" style="animation-delay:{i*0.25}s" points="{x+i*14*s},{y+22*s} {x+i*14*s+8*s},{y+22*s} {x+i*14*s+14*s},{y} {x+i*14*s+6*s},{y}" fill="{RED}"/>' for i in range(3))

def card(x, y, w, h, accent=BORDER, op=0.9):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{PANEL}" fill-opacity="{op}" stroke="{accent}" stroke-width="1.5"/>'

def label(x, y, t, col=MUTED):
    return f'<text x="{x}" y="{y}" class="m" font-size="12" letter-spacing="2" fill="{col}">{t}</text>'

# ---------------- HERO ----------------
def hero():
    photo = None
    here = os.path.dirname(OUT)
    cands = [p for d in (OUT, here) for p in glob.glob(os.path.join(d, "profile.*"))
             if p.lower().endswith((".png", ".jpg", ".jpeg", ".webp"))]
    if cands:
        p = cands[0]
        data = open(p, "rb").read()
        mime = "png" if p.lower().endswith(".png") else ("webp" if p.lower().endswith(".webp") else "jpeg")
        try:  # shrink big photos so hero.svg stays small enough for GitHub
            from PIL import Image
            import io
            im = Image.open(p); im.thumbnail((700, 820))
            buf = io.BytesIO()
            if mime == "png": im.save(buf, "PNG", optimize=True)
            else: im.convert("RGB").save(buf, "JPEG", quality=85); mime = "jpeg"
            data = buf.getvalue()
        except Exception as e:
            print("(Pillow not available, using original photo size)", e)
        print("Photo found:", p, "-> embedded", len(data)//1024, "KB")
        photo = f"data:image/{mime};base64," + base64.b64encode(data).decode()
    else:
        print("WARNING: profile.png not found. Put it in the same folder as build.py or in assets/")
    if photo:
        pic = (f'<clipPath id="pc"><rect x="660" y="40" width="300" height="350" rx="22"/></clipPath>'
               f'<image href="{photo}" x="660" y="40" width="300" height="350" preserveAspectRatio="xMidYMid slice" clip-path="url(#pc)"/>')
    else:
        pic = (f'<rect x="660" y="40" width="300" height="350" rx="22" fill="{PANEL}"/>'
               f'<circle cx="810" cy="180" r="62" fill="{BORDER}"/><path d="M690 390c10-95 60-130 120-130s110 35 120 130z" fill="{BORDER}"/>'
               f'<text x="810" y="300" text-anchor="middle" class="m" font-size="13" fill="{MUTED}">ADD assets/profile.png + run build.py</text>')
    b = f"""
<circle cx="810" cy="215" r="190" fill="none" stroke="{BLUE}" stroke-opacity="0.25" stroke-dasharray="6 10" class="flow"/>
{pic}
<rect x="660" y="40" width="300" height="350" rx="22" fill="none" stroke="{BLUE}" stroke-width="2"/>
<rect x="640" y="340" width="230" height="58" rx="8" fill="{BG}" stroke="{BLUE}" stroke-width="1.5"/>
<rect x="640" y="340" width="8" height="58" rx="3" fill="{RED}"/>
<text x="662" y="364" class="m" font-size="13" font-weight="bold" letter-spacing="2" fill="{TEXT}">SQA ENGINEER</text>
<text x="662" y="384" class="m" font-size="12" fill="{CYAN}">@syedihussain</text>

<text x="50" y="82" class="m" font-size="19" fill="{MUTED}">Hi there, I'm</text>
<text x="46" y="178" class="h" font-size="96" textLength="540" lengthAdjust="spacingAndGlyphs" fill="{TEXT}">SYED USMAN</text>
<text x="46" y="268" class="h" font-size="96" textLength="330" lengthAdjust="spacingAndGlyphs" fill="url(#gb)">HUSSAIN</text>
{slashes(396, 218)}
<text x="456" y="238" class="h" font-size="24" textLength="96" lengthAdjust="spacingAndGlyphs" fill="{TEXT}">QUALITY.</text>
<text x="456" y="264" class="h" font-size="24" textLength="84" lengthAdjust="spacingAndGlyphs" fill="{TEXT}">BEYOND.</text>

<text x="50" y="318" class="m" font-size="17" fill="{TEXT}">Breaking software so users never have to.</text>
<text x="50" y="344" class="m" font-size="14" fill="{MUTED}">Manual + Automation testing  |  Selenium C#  |  API  |  Performance<tspan class="blink" fill="{CYAN}"> _</tspan></text>
"""
    x = 50
    for t, w in (("KARACHI, PK", 128), ("SQA ENGINEER", 140), ("4+ YRS IN QA", 128)):
        b += (f'<rect x="{x}" y="372" width="{w}" height="34" rx="8" fill="{PANEL}" stroke="{BORDER}"/>'
              f'<circle cx="{x+16}" cy="389" r="4" fill="{RED if t.startswith("4") else CYAN}"/>'
              f'<text x="{x+30}" y="394" class="m" font-size="12" letter-spacing="1" fill="{TEXT}">{t}</text>')
        x += w + 12
    save("hero.svg", svg(1000, 440, b, "Syed Usman Hussain - SQA Engineer"))

# ---------------- ABOUT ----------------
def about():
    b = card(20, 20, 470, 300, RED) + card(510, 20, 470, 300, BORDER)
    b += label(44, 52, "01 / FROM BUG TO RELEASE")
    b += f'<text x="44" y="96" class="h" font-size="34" textLength="400" lengthAdjust="spacingAndGlyphs" fill="{TEXT}">FIND. REPORT. VERIFY.</text>'
    b += f'<rect x="44" y="118" width="420" height="180" rx="10" fill="{BG}" stroke="{BLUE}" stroke-opacity="0.7"/>'
    b += "".join(f'<circle cx="{62+i*16}" cy="134" r="4" fill="{c}"/>' for i, c in enumerate((RED, "#FFB020", "#22C55E")))
    b += f'<text x="62" y="170" class="m" font-size="14" fill="{CYAN}">&gt; ship_with_confidence()<tspan class="blink"> |</tspan></text>'
    for i, (n, t, c) in enumerate((("01", "PLAN", BLUE), ("02", "TEST", CYAN), ("03", "SHIP", RED))):
        x = 62 + i * 140
        b += (f'<rect x="{x}" y="196" width="104" height="74" rx="8" fill="{PANEL}" stroke="{c}" stroke-width="2"/>'
              f'<text x="{x+52}" y="226" text-anchor="middle" class="m" font-size="12" fill="{MUTED}">{n}</text>'
              f'<text x="{x+52}" y="254" text-anchor="middle" class="h" font-size="22" fill="{TEXT}" letter-spacing="1">{t}</text>')
        if i < 2:
            b += f'<path d="M{x+108} 233h24" stroke="{c}" stroke-width="2" stroke-dasharray="4 4" class="flow"/><path d="M{x+128} 227l8 6-8 6" fill="none" stroke="{c}" stroke-width="2"/>'
    b += label(534, 52, "02 / BEYOND THE TEST CASE")
    b += f'<text x="534" y="96" class="h" font-size="34" textLength="420" lengthAdjust="spacingAndGlyphs" fill="{TEXT}">MORE THAN A BUG HUNTER.</text>'
    b += f'<rect x="534" y="112" width="200" height="4" rx="2" fill="{BLUE}"/><rect x="740" y="112" width="60" height="4" rx="2" fill="{RED}"/>'
    items = (("01", "MANUAL TESTING", "Test cases, bug reports, regression"),
             ("02", "AUTOMATION", "Selenium WebDriver with C#"),
             ("03", "API + PERFORMANCE", "Postman collections and JMeter load tests"))
    for i, (n, t, d) in enumerate(items):
        y = 168 + i * 50
        b += (f'<text x="534" y="{y+18}" class="h" font-size="28" fill="{RED}">{n}</text>'
              f'<text x="590" y="{y+6}" class="h" font-size="18" fill="{TEXT}" letter-spacing="1">{t}</text>'
              f'<text x="590" y="{y+28}" class="m" font-size="13" fill="{MUTED}">{d}</text>')
    save("about.svg", svg(1000, 340, b, "About"))

# ---------------- SKILLS ----------------
def skills():
    cx, cy = 235, 235
    b = f'<text x="40" y="56" class="h" font-size="34" fill="{TEXT}" letter-spacing="1">TOOLS CHANGE. <tspan fill="url(#gb)">QUALITY DOESN\'T.</tspan></text>'
    b += label(40, 80, "STACK / TOOLS / PROCESS")
    b += slashes(930, 38)
    for rx, ry, rot, dash in ((190, 90, -25, "4 8"), (150, 150, 35, "2 10"), (110, 110, 0, "")):
        b += f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})" fill="none" stroke="{BLUE}" stroke-opacity="0.55" stroke-width="1.5" ' + (f'stroke-dasharray="{dash}" class="flow"' if dash else '') + '/>'
    b += f'<polygon points="{cx},{cy-48} {cx+42},{cy-24} {cx+42},{cy+24} {cx},{cy+48} {cx-42},{cy+24} {cx-42},{cy-24}" fill="{PANEL}" stroke="{CYAN}" stroke-width="2"/>'
    b += f'<text x="{cx}" y="{cy+11}" text-anchor="middle" class="h" font-size="32" fill="{TEXT}">QA</text>'
    nodes = ((cx-150, cy-80, "SEL", BLUE), (cx+120, cy-110, "C#", CYAN), (cx+170, cy+40, "API", RED), (cx-60, cy+140, "JM", CYAN), (cx-185, cy+60, "JIRA", BLUE), (cx+40, cy+110, "GIT", RED))
    for x, y, t, c in nodes:
        b += f'<circle cx="{x}" cy="{y}" r="24" fill="{PANEL}" stroke="{c}" stroke-width="2"/><text x="{x}" y="{y+5}" text-anchor="middle" class="m" font-size="12" font-weight="bold" fill="{TEXT}">{t}</text>'
    b += f'<text x="40" y="410" class="m" font-size="12" fill="{MUTED}">CODE IS THE TOOL. QUALITY IS THE POINT.</text>'
    groups = (("01 / AUTOMATION", ("Selenium", "C#", "WebDriver")),
              ("02 / API + PERFORMANCE", ("Postman", "JMeter", "REST")),
              ("03 / PROCESS + TOOLS", ("JIRA", "ClickUp", "Git")))
    b += f'<line x1="515" y1="110" x2="515" y2="400" stroke="{BORDER}"/>'
    for gi, (g, items) in enumerate(groups):
        y = 120 + gi * 100
        b += label(545, y, g)
        for i, t in enumerate(items):
            x = 545 + i * 142
            c = RED if (gi + i) % 4 == 3 else BLUE
            b += (f'<rect x="{x}" y="{y+14}" width="130" height="54" rx="10" fill="{PANEL}" stroke="{BORDER}" stroke-width="1.5"/>'
                  f'<rect x="{x+10}" y="{y+62}" width="46" height="3" rx="1.5" fill="{c}"/>'
                  f'<text x="{x+65}" y="{y+47}" text-anchor="middle" class="m" font-size="15" font-weight="bold" fill="{TEXT}">{t}</text>')
    save("skills.svg", svg(1000, 430, b, "Skills"))

# ---------------- PROJECTS ----------------
def projects():
    b = f'<text x="40" y="56" class="h" font-size="34" fill="{TEXT}" letter-spacing="1">THINGS I\'VE <tspan fill="url(#gb)">BUILT</tspan></text>'
    b += slashes(930, 30)
    cols = ((40, "PROJECT"), (300, "WHAT IT DOES"), (780, "FOCUS"))
    b += f'<rect x="30" y="86" width="940" height="40" rx="8" fill="{BLUE}" fill-opacity="0.18"/>'
    for x, t in cols: b += f'<text x="{x}" y="111" class="m" font-size="13" letter-spacing="2" fill="{CYAN}">{t}</text>'
    rows = (("FolioAI", "PDF resume to portfolio website generator", "Web + AI", BLUE),
            ("SQA Autopilot", "AI agent that helps with everyday QA tasks", "QA + AI", RED),
            ("Selenium C# Framework", "Demo test automation framework (coming soon)", "Automation", CYAN))
    for i, (p, d, f, c) in enumerate(rows):
        y = 140 + i * 62
        b += (f'<rect x="30" y="{y}" width="940" height="52" rx="8" fill="{PANEL}" stroke="{BORDER}"/>'
              f'<rect x="30" y="{y}" width="6" height="52" rx="3" fill="{c}"/>'
              f'<text x="52" y="{y+32}" class="h" font-size="19" textLength="{min(len(p)*13, 220)}" lengthAdjust="spacingAndGlyphs" fill="{TEXT}">{p.upper()}</text>'
              f'<text x="300" y="{y+31}" class="m" font-size="14" fill="{MUTED}">{d}</text>'
              f'<text x="780" y="{y+31}" class="m" font-size="14" font-weight="bold" fill="{c}">{f}</text>')
    save("projects.svg", svg(1000, 345, b, "Projects"))

# ---------------- CONNECT ----------------
def connect():
    b = card(20, 20, 960, 190, BORDER, 0.6)
    b += label(48, 56, "03 / START A CONVERSATION")
    b += f'<text x="46" y="124" class="h" font-size="68" textLength="170" lengthAdjust="spacingAndGlyphs" fill="{TEXT}">LET\'S</text>'
    b += f'<text x="46" y="188" class="h" font-size="68" textLength="310" lengthAdjust="spacingAndGlyphs" fill="url(#gb)">CONNECT.</text>'
    b += f'<text x="520" y="100" class="h" font-size="32" textLength="340" lengthAdjust="spacingAndGlyphs" fill="{TEXT}">TEST SOMETHING GREAT.</text>'
    b += slashes(890, 74, 0.9)
    b += f'<text x="520" y="132" class="m" font-size="14" fill="{MUTED}">Open to QA roles, collabs and testing talk.</text>'
    b += f'<text x="520" y="158" class="m" font-size="14" fill="{CYAN}">Pick a link below<tspan class="blink"> _</tspan></text>'
    save("connect.svg", svg(1000, 230, b, "Let's connect"))

def button(name, title, sub, accent):
    b = (f'<rect x="1" y="1" width="458" height="66" rx="12" fill="{PANEL}" stroke="{accent}" stroke-width="1.5"/>'
         f'<rect x="1" y="1" width="8" height="66" rx="3" fill="{accent}"/>'
         f'<text x="30" y="32" class="h" font-size="22" fill="{TEXT}" letter-spacing="1">{title}</text>'
         f'<text x="30" y="52" class="m" font-size="12" fill="{MUTED}">{sub}</text>'
         f'<text x="420" y="45" class="h" font-size="26" fill="{accent}">&#8594;</text>')
    save(name, f'<svg xmlns="http://www.w3.org/2000/svg" width="460" height="68" viewBox="0 0 460 68"><title>{title}</title>{STYLE}{b}</svg>')

hero(); about(); skills(); projects(); connect()
button("link_portfolio.svg", "PORTFOLIO", "suh-sqa.netlify.app", BLUE)
button("link_linkedin.svg", "LINKEDIN", "Connect and exchange ideas", RED)
print("Done. SVGs written to", OUT)
