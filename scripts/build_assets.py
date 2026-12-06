"""Generates the SVG art for the GitHub profile README.

Style mirrors https://raymondlhh-portfolio.web.app:
  background #121316, cards #1A1C22, purple #9300EA (gradient #7B00D4 -> #9300EA -> #6800B8),
  mint #4EE2B5, heavy Poppins headings with an outlined second word.

Run:  python scripts/build_assets.py   (writes into ./assets)
"""
import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
MASCOT = ROOT / "art" / "mascot.webp"  # cropped from the portfolio mascot, 488x721
OUT.mkdir(exist_ok=True)

BG = "#121316"
CARD = "#1A1C22"
LINE = "#262933"
PURPLE = "#9300EA"
PURPLE_LIGHT = "#C77DFF"
MINT = "#4EE2B5"
MUTED = "#9A9EA9"

HEAD = "'Poppins','Segoe UI Black','Arial Black','Segoe UI',sans-serif"
BODY = "'Inter','Segoe UI','Helvetica Neue',Arial,sans-serif"

GRID = """<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
  <path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity="{op}" stroke-width="1"/>
</pattern>"""

ANIM = """<style>
  .float{animation:float 6s ease-in-out infinite}
  .pulse{animation:pulse 2s ease-in-out infinite;transform-box:fill-box;transform-origin:center}
  @keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}
  @keyframes pulse{0%,100%{opacity:1;transform:scale(1)}50%{opacity:.45;transform:scale(.7)}}
</style>"""


def text_w(s, size, weight_factor=0.58):
    """Rough text width estimate for layout (no font metrics available)."""
    return len(s) * size * weight_factor


def write(name, svg):
    (OUT / name).write_text(svg.strip() + "\n", encoding="utf-8")
    print("wrote", name)


def pill(x, y, label, color, fill_op=0.14, size=14, dot=True, anchor="start", h=34):
    plain = label.replace("&amp;", "&")
    tw = text_w(plain, size, 0.58)
    w = tw + (46 if dot else 28)
    if anchor == "end":
        x -= w
    dot_svg = (f'<circle class="pulse" cx="{x + 18}" cy="{y + h / 2}" r="4.5" fill="{color}"/>'
               if dot else "")
    tx = x + (32 if dot else 14)
    return f"""<g>
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h / 2}" fill="{color}" fill-opacity="{fill_op}"
        stroke="{color}" stroke-opacity=".55"/>
  {dot_svg}
  <text x="{tx}" y="{y + h / 2 + size * 0.36}" font-family="{BODY}" font-size="{size}" font-weight="700"
        fill="{color}" textLength="{tw}" lengthAdjust="spacingAndGlyphs">{label}</text>
</g>"""


# ---------------------------------------------------------------- banner
def banner():
    W, H = 1200, 420
    chips = [  # x, y, label, delay
        (330, 62, "C#", 0), (430, 128, "C++", 1.2), (250, 158, "3D", 2.6), (790, 64, "JS", .6),
        (900, 132, "Py", 2), (770, 196, "VR", 3.1), (1030, 175, "XR", 1.5), (1110, 112, "AR", .3),
    ]
    chip_svg = "\n".join(
        f"""<g class="float" style="animation-delay:-{d}s">
  <circle cx="{x}" cy="{y}" r="25" fill="#fff" fill-opacity=".13" stroke="#fff" stroke-opacity=".32"/>
  <text x="{x}" y="{y + 5}" text-anchor="middle" font-family="{BODY}" font-size="14" font-weight="800"
        fill="#fff">{lbl}</text>
</g>""" for x, y, lbl, d in chips)

    mascot = base64.b64encode(MASCOT.read_bytes()).decode()
    mh = 360
    mw = round(488 * mh / 721)
    mx, my = 600 - mw / 2, H - mh

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
     aria-label="Hey, I'm Ling Heng Hua, aka RAYMOND. Software Engineer and Game Developer.">
{ANIM}
<defs>
  <linearGradient id="hero" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#7B00D4"/><stop offset=".5" stop-color="{PURPLE}"/>
    <stop offset="1" stop-color="#6800B8"/>
  </linearGradient>
  <radialGradient id="glow" cx=".78" cy=".1" r=".6">
    <stop offset="0" stop-color="#fff" stop-opacity=".22"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="halo" cx=".5" cy=".5" r=".5">
    <stop offset="0" stop-color="#2a003f" stop-opacity=".55"/><stop offset="1" stop-color="#2a003f" stop-opacity="0"/>
  </radialGradient>
  {GRID.format(op=.07)}
  <clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#hero)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <rect width="{W}" height="{H}" fill="url(#glow)"/>

  <text x="56" y="76" font-family="{HEAD}" font-size="32" font-weight="800" fill="#fff">Hey,</text>
  <text x="56" y="108" font-family="{BODY}" font-size="19" font-weight="500" fill="#fff" fill-opacity=".92">I'm Ling Heng Hua, aka</text>

  <text x="600" y="318" text-anchor="middle" textLength="1110" lengthAdjust="spacingAndGlyphs"
        font-family="{HEAD}" font-size="232" font-weight="900" fill="#fff" letter-spacing="-4" fill-opacity=".96">RAYMOND</text>

  {chip_svg}

  <path d="M0 330 C 140 300, 250 352, 390 328 S 640 286, 790 322 S 1050 350, 1200 304 V {H} H 0 Z" fill="{BG}"/>

  <ellipse cx="600" cy="{H - 40}" rx="{mw * .75}" ry="60" fill="url(#halo)"/>
  <image x="{mx}" y="{my}" width="{mw}" height="{mh}" href="data:image/webp;base64,{mascot}"/>

  {pill(56, 360, "Game Developer &amp; Interactive Technologist", MINT, size=14)}
  <text x="1144" y="372" text-anchor="end" font-family="{HEAD}" font-size="24" font-weight="800" fill="#fff">Software Engineer</text>
  <text x="1144" y="398" text-anchor="end" font-family="{BODY}" font-size="15" font-weight="600" fill="{MINT}">Troffee Education  ·  XMUM</text>

  {pill(1144, 40, "Game-Based Learning", MINT, size=13, anchor="end", h=30)}
</g>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="28" fill="none" stroke="#fff" stroke-opacity=".12"/>
</svg>"""
    write("banner.svg", svg)


# ---------------------------------------------------------------- section titles
def section(name, solid, outline, tag, tag_color=PURPLE_LIGHT):
    W, H = 1200, 112
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
     aria-label="{solid} {outline}">
{ANIM}
<defs>{GRID.format(op=.035)}
  <linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{PURPLE}" stop-opacity=".22"/>
    <stop offset=".45" stop-color="{PURPLE}" stop-opacity="0"/></linearGradient>
</defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="{BG}" stroke="{LINE}"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="url(#grid)"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="url(#fade)"/>
<text x="40" y="76" font-family="{HEAD}" font-size="54" font-weight="900" letter-spacing="-1">
  <tspan fill="#fff">{solid}</tspan><tspan dx="16" fill="none" stroke="#fff" stroke-opacity=".38" stroke-width="2">{outline}</tspan>
</text>
{pill(1160, 39, tag, tag_color, size=14, anchor="end")}
</svg>"""
    write(f"title-{name}.svg", svg)


# ---------------------------------------------------------------- stats + focus
def stats():
    W, H = 1200, 168
    items = [("+15", "PROJECTS COMPLETED"), ("3.1", "CGPA (HONOURS)"), ("11", "MEDIA CATEGORIES")]
    cw = (W - 2 * 24) / 3
    cards = []
    for i, (num, label) in enumerate(items):
        x = i * (cw + 24)
        cards.append(f"""<g>
  <rect x="{x + .5}" y=".5" width="{cw - 1}" height="{H - 1}" rx="22" fill="{CARD}" stroke="{LINE}"/>
  <text x="{x + 34}" y="92" font-family="{HEAD}" font-size="60" font-weight="900" fill="#fff">{num}</text>
  <rect x="{x + 34}" y="112" width="34" height="4" rx="2" fill="{MINT}"/>
  <text x="{x + 34}" y="142" font-family="{BODY}" font-size="14" font-weight="700" letter-spacing="2.2"
        fill="{MUTED}">{label}</text>
</g>""")
    write("stats.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
     aria-label="15+ projects completed, 3.1 CGPA honours, 11 media categories">
{"".join(cards)}
</svg>""")


def focus():
    W, H = 1200, 150
    items = [
        (PURPLE, PURPLE_LIGHT, "VR", "Virtual &amp; Mixed Reality",
         "Unity VR, Google VR, OpenXR &amp; Oculus Quest development"),
        (MINT, MINT, "GA", "Game Architecture",
         "Unreal Engine &amp; Unity gameplay mechanics, C#, 2D/3D art"),
    ]
    cw = (W - 24) / 2
    out = []
    for i, (c, ctext, mono, title, desc) in enumerate(items):
        x = i * (cw + 24)
        out.append(f"""<linearGradient id="g{i}" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{c}" stop-opacity=".3"/><stop offset="1" stop-color="{CARD}" stop-opacity=".95"/>
</linearGradient>
<rect x="{x + .5}" y=".5" width="{cw - 1}" height="{H - 1}" rx="22" fill="{CARD}"/>
<rect x="{x + .5}" y=".5" width="{cw - 1}" height="{H - 1}" rx="22" fill="url(#g{i})" stroke="{c}" stroke-opacity=".35"/>
<rect x="{x + 32}" y="40" width="70" height="70" rx="18" fill="{c}" fill-opacity=".2" stroke="{c}" stroke-opacity=".6"/>
<text x="{x + 67}" y="83" text-anchor="middle" font-family="{HEAD}" font-size="24" font-weight="900" fill="{ctext}">{mono}</text>
<text x="{x + 128}" y="70" font-family="{HEAD}" font-size="25" font-weight="800" fill="#fff">{title}</text>
<text x="{x + 128}" y="100" font-family="{BODY}" font-size="15" font-weight="500" fill="{MUTED}">{desc}</text>""")
    write("focus.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
     aria-label="Focus areas: Virtual and Mixed Reality; Game Architecture">
{"".join(out)}
</svg>""")


# ---------------------------------------------------------------- tech stack
def tech():
    W = 1200
    tools = [
        ("U", "#ffffff", "Unity Engine", "XR, 2D/3D Game Dev"),
        ("UE", "#C9CED8", "Unreal Engine", "Blueprints &amp; 3D Visuals"),
        ("M", "#37C6C0", "Autodesk Maya", "3D Modeling &amp; Rigging"),
        ("B", "#F5792A", "Blender", "3D Animation &amp; Assets"),
        ("An", "#FF5A3C", "Adobe Animate", "2D Animation &amp; Motion"),
        ("C#", "#B57BFF", "C# &amp; C++", "Game &amp; Engine Code"),
        ("Py", "#FFD43B", "Python &amp; JS", "Scripting &amp; Web Logic"),
        ("XR", MINT, "Oculus &amp; Vuforia", "VR &amp; AR SDKs"),
    ]
    pad, gap, cols = 28, 18, 4
    cw = (W - 2 * pad - (cols - 1) * gap) / cols
    ch = 92
    parts = []
    for i, (mono, col, title, sub) in enumerate(tools):
        r, c = divmod(i, cols)
        x, y = pad + c * (cw + gap), pad + r * (ch + gap)
        parts.append(f"""<g>
  <rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="18" fill="{CARD}" stroke="{LINE}"/>
  <rect x="{x + 18}" y="{y + 20}" width="52" height="52" rx="14" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-opacity=".5"/>
  <text x="{x + 44}" y="{y + 53}" text-anchor="middle" font-family="{HEAD}" font-size="18" font-weight="900" fill="{col}">{mono}</text>
  <text x="{x + 86}" y="{y + 43}" font-family="{HEAD}" font-size="17" font-weight="800" fill="#fff">{title}</text>
  <text x="{x + 86}" y="{y + 66}" font-family="{BODY}" font-size="13" font-weight="500" fill="{MUTED}">{sub}</text>
</g>""")
    y = pad + 2 * (ch + gap) + 6
    langs = ["C#", "C++", "C", "Python", "JavaScript", "HTML5", "CSS3", "Unity", "Unreal Engine",
             "Blender", "Maya", "Premiere Pro", "Git &amp; GitHub"]
    x = pad
    row_h = 36
    for lang in langs:
        disp = lang.replace("&amp;", "&")
        w = text_w(disp, 14, 0.6) + 30
        if x + w > W - pad:
            x, y = pad, y + row_h + 10
        parts.append(f"""<g><rect x="{x}" y="{y}" width="{w}" height="{row_h}" rx="18" fill="{PURPLE}" fill-opacity=".12"
  stroke="{PURPLE}" stroke-opacity=".45"/><text x="{x + w / 2}" y="{y + 23}" text-anchor="middle" font-family="{BODY}"
  font-size="14" font-weight="700" fill="{PURPLE_LIGHT}">{lang}</text></g>""")
        x += w + 10
    H = y + row_h + pad
    write("tech.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
     aria-label="Tech stack: Unity, Unreal Engine, Maya, Blender, Adobe Animate, C#, C++, Python, JavaScript, Oculus, Vuforia">
<defs>{GRID.format(op=.035)}</defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="24" fill="{BG}" stroke="{LINE}"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="24" fill="url(#grid)"/>
{"".join(parts)}
</svg>""")


# ---------------------------------------------------------------- project cards
def project(slug, kicker, color, title_lines, desc_lines, meta):
    W, H = 600, 230
    title = "".join(
        f'<tspan x="34" dy="{0 if i == 0 else 30}">{t}</tspan>' for i, t in enumerate(title_lines))
    desc = "".join(
        f'<tspan x="34" dy="{0 if i == 0 else 21}">{t}</tspan>' for i, t in enumerate(desc_lines))
    ty = 96
    dy = ty + 30 * (len(title_lines) - 1) + 36
    write(f"project-{slug}.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
     aria-label="{' '.join(title_lines)}">
{ANIM}
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
  <stop offset="0" stop-color="{color}" stop-opacity=".26"/><stop offset=".6" stop-color="{CARD}" stop-opacity="0"/>
</linearGradient></defs>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="{CARD}" stroke="{LINE}"/>
<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="22" fill="url(#g)"/>
{pill(34, 26, kicker, color, size=12, h=28)}
<text x="34" y="{ty}" font-family="{HEAD}" font-size="22" font-weight="800" fill="#fff">{title}</text>
<text x="34" y="{dy}" font-family="{BODY}" font-size="14" font-weight="500" fill="{MUTED}">{desc}</text>
<text x="34" y="{H - 24}" font-family="{BODY}" font-size="13" font-weight="700" fill="{MINT}">{meta}</text>
<text x="{W - 34}" y="{H - 24}" text-anchor="end" font-family="{BODY}" font-size="13" font-weight="700" fill="#fff" fill-opacity=".7">View  →</text>
</svg>""")


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 220
    write("footer.svg", f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img"
     aria-label="Let's work together. Let's create something extraordinary!">
{ANIM}
<defs>
  <linearGradient id="hero" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#7B00D4"/><stop offset=".5" stop-color="{PURPLE}"/><stop offset="1" stop-color="#6800B8"/>
  </linearGradient>
  {GRID.format(op=.07)}
  <clipPath id="card"><rect width="{W}" height="{H}" rx="28"/></clipPath>
</defs>
<g clip-path="url(#card)">
  <rect width="{W}" height="{H}" fill="url(#hero)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)"/>
  <path d="M0 0 H{W} V40 C 1020 78, 860 18, 680 46 S 300 80, 0 34 Z" fill="{BG}"/>
  <text x="600" y="136" text-anchor="middle" font-family="{HEAD}" font-size="58" font-weight="900" letter-spacing="-1">
    <tspan fill="#fff">LET'S WORK</tspan><tspan dx="16" fill="none" stroke="#fff" stroke-opacity=".6" stroke-width="2">TOGETHER</tspan>
  </text>
  <text x="600" y="178" text-anchor="middle" font-family="{BODY}" font-size="18" font-weight="600" fill="#fff" fill-opacity=".9">Let's create something extraordinary!</text>
</g>
</svg>""")


if __name__ == "__main__":
    banner()
    section("about", "ABOUT", "ME", "Profile")
    section("stack", "PREMIUM", "TOOLS", "Tech Stack", MINT)
    section("projects", "FEATURED", "PROJECTS", "Portfolio")
    section("stats", "GITHUB", "ACTIVITY", "Stats", MINT)
    stats()
    focus()
    tech()
    project("ar-optimizer", "Augmented Reality", PURPLE_LIGHT,
            ["AR Multiplayer Optimizer"],
            ["A Unity Editor tool to improve real-time synchronization",
             "in multi-user AR using Vuforia and Photon PUN 2."],
            "2026/01  ·  Unity · C# · Vuforia · Photon")
    project("ar-farm", "Augmented Reality", MINT,
            ["The Three Little Pigs:", "Building My AR Farm"],
            ["Build your own farm in AR, inspired by the classic tale."],
            "2026/01  ·  Unity · AR")
    project("ghost-hunt", "Game Development", PURPLE_LIGHT,
            ["Ghost-Hunt"],
            ["Unity game project — source on GitHub."],
            "C#  ·  ★ 1")
    project("kana-craft", "Augmented Reality", MINT,
            ["AR-Kana-Craft-2"],
            ["Unity AR project — source on GitHub."],
            "C#  ·  ★ 1")
    footer()
