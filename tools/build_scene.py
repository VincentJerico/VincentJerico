import os, random, re, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "assets")
LIGHT, DARK = "1f2328", "e6edf3"
random.seed(31)
W, H = 900, 2300
SNAKE = {
    "light": sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, "dist", "github-snake.svg"),
    "dark": sys.argv[2] if len(sys.argv) > 2 else os.path.join(REPO, "dist", "github-snake-dark.svg"),
}
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"

FILTERS = (
    '<filter id="sF" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2.2"/></filter>'
    '<filter id="sN" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="0.9"/></filter>'
)


from feather_lib import feather


def placed(x, y, rot, s, inner):
    return '<g transform="translate(%d,%d) rotate(%d) scale(%.2f)">%s</g>' % (x, y, rot, s, inner)


def txt(x, y, s, size, ink, anchor="start", weight="normal", style="normal", fam=MONO, op=1.0, ls=0):
    return '<text x="%d" y="%d" font-family="%s" font-size="%d" fill="#%s" text-anchor="%s" font-weight="%s" font-style="%s" opacity="%.2f" letter-spacing="%d">%s</text>' % (
        x, y, fam, size, ink, anchor, weight, style, op, ls, s)


def head(y, label, ink):
    return txt(90, y, "[ %s ]" % label, 15, ink, weight="bold", fam=SANS, ls=2)


def nested(path, x, y, w, h, vb):
    with open(os.path.join(OUT, path)) as f:
        s = f.read()
    inner = re.search(r"<svg[^>]*>(.*)</svg>", s, re.S).group(1)
    return '<svg x="%d" y="%d" width="%d" height="%d" viewBox="%s">%s</svg>' % (x, y, w, h, vb, inner)


def particles(ink, spots, fall):
    out = []
    for i, (x, y, r) in enumerate(spots):
        out.append(
            '<circle cx="%d" cy="%d" r="%.1f" fill="#%s" opacity="0">'
            '<animate attributeName="opacity" values="0;0.6;0" dur="%ss" begin="-%ds" repeatCount="indefinite"/>'
            '<animateTransform attributeName="transform" type="translate" values="0 0;%d %d" dur="%ss" begin="-%ds" repeatCount="indefinite"/>'
            "</circle>" % (x, y, r, ink, fall, i * 1.1, random.randint(-16, 16), fall, fall, i * 1.1))
    return "".join(out)


ABOUT = [
    "vincentjerico@github ~ $ whoami", "",
    "  role      : QA Engineer @ BossLabs.AI   # goal -> SDET",
    "  degree    : BSc in Information Technology",
    "  focus     : test automation · Playwright · API · performance · a11y · security",
    "  exploring : Cybersecurity · Cloud Engineering",
    "  location  : Cavite, Philippines",
    "  contact   : vincentjericoalcuran@gmail.com", "",
    "vincentjerico@github ~ $ cat now.txt", "",
    "  Latest: shipped playwright-ci, a reusable Playwright CI. Template E2E: 296s -> 158s.",
]
COLS = ["TESTING", "AUTOMATION", "API", "DATA", "CLOUD / DEVOPS", "SECURITY"]
ROWS = [
    ["Manual · Exploratory", "Playwright", "Postman", "SQL", "GitHub Actions · Docker", "OWASP ZAP · Trivy"],
    ["Test design (EP/BVA)", "Vitest · Supertest", "REST", "SQLite", "Git · CI/CD", "Auth / access control"],
    ["Bug reporting", "k6 (performance)", "Contract & schema", "Data validation", "AWS (learning)", "Security headers"],
]


def scene(ink, tag):
    p = []
    # sun (reuse verified animated sun, nested so SMIL runs)
    p.append(nested("sun-%s.svg" % tag, 330, 0, 240, 300, "-120 -120 240 300"))
    p.append(txt(450, 344, "Hey, I'm VJ", 26, ink, "middle", "bold", fam=SANS))
    p.append(txt(450, 374, "QA Engineer @ BossLabs.AI · Cavite, Philippines", 13, ink, "middle", fam=SANS))
    p.append(txt(450, 394, "I like figuring out why things break.", 13, ink, "middle", fam=SANS))
    p.append(txt(450, 426, "Icarus flew too close to the sun. I fly too close to the edge case.", 13, ink, "middle", "normal", "italic", SANS))
    p.append('<path d="M90,452 L810,452" stroke="#%s" stroke-width="1" opacity="0.25"/>' % ink)
    # ABOUT
    p.append(head(488, "ABOUT", ink))
    p.append('<rect x="90" y="502" width="720" height="262" rx="6" fill="#%s" opacity="0.05"/>' % ink)
    for i, line in enumerate(ABOUT):
        p.append(txt(106, 528 + i * 20, line.replace("&", "&amp;").replace("<", "&lt;"), 12, ink, op=0.92))
    # STACK
    p.append(head(802, "STACK", ink))
    tx, ty, cw, hh, rh = 90, 816, 120, 30, 44
    p.append('<rect x="%d" y="%d" width="%d" height="%d" fill="#%s" opacity="0.05"/>' % (tx, ty, cw * 6, hh, ink))
    p.append('<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="#%s" stroke-width="1" opacity="0.25"/>' % (tx, ty, cw * 6, hh + 3 * rh, ink))
    for r in range(4):
        y = ty + hh + r * rh if r else ty
        p.append('<path d="M%d,%d L%d,%d" stroke="#%s" stroke-width="1" opacity="0.25"/>' % (tx, ty + hh + r * rh, tx + cw * 6, ty + hh + r * rh, ink))
    for c in range(7):
        p.append('<path d="M%d,%d L%d,%d" stroke="#%s" stroke-width="1" opacity="0.25"/>' % (tx + c * cw, ty, tx + c * cw, ty + hh + 3 * rh, ink))
    for c, hcell in enumerate(COLS):
        p.append(txt(tx + c * cw + 8, ty + 20, hcell, 10, ink, weight="bold", fam=SANS))
    for r, row in enumerate(ROWS):
        for c, cell in enumerate(row):
            p.append(txt(tx + c * cw + 8, ty + hh + r * rh + 26, cell.replace("&", "&amp;"), 9.5, ink, fam=SANS, op=0.9))
    # icon row (reuse mono icons)
    with open(os.path.join(OUT, "stack-%s.svg" % tag)) as f:
        icons = re.findall(r'<svg x="\d+" y="0" width="32" height="32" viewBox="[^"]*">.*?</svg>', f.read(), re.S)
    for i, ic in enumerate(icons):
        x = 142 + i * 56
        ic2 = re.sub(r'^<svg x="\d+" y="0"', '<svg x="%d" y="990"' % x, ic)
        p.append(ic2)
    p.append(txt(90, 1046, "+ k6 · Vitest · Supertest · Zod · axe-core · OWASP ZAP · Trivy", 10, ink, op=0.7, fam=SANS))
    # CONTRIBUTIONS: real snk snake (accurate graph + worm), inlined so it animates inside the scene
    p.append(head(1086, "CONTRIBUTIONS", ink))
    with open(SNAKE[tag]) as f:
        snake = re.search(r"<svg[^>]*>(.*)</svg>", f.read(), re.S).group(1)
    p.append('<svg x="90" y="1100" width="720" height="157" viewBox="-16 -32 880 192">%s</svg>' % snake)
    # CONNECT
    p.append(head(1292, "CONNECT", ink))
    p.append(nested("badge-email-%s.svg" % tag, 330, 1306, 80, 28, "0 0 80 28"))
    p.append(nested("badge-github-%s.svg" % tag, 430, 1306, 159, 28, "0 0 159 28"))
    # terminal
    p.append('<rect x="90" y="1360" width="720" height="40" rx="6" fill="#%s" opacity="0.05"/>' % ink)
    p.append(txt(106, 1385, "vincentjerico@github ~ $", 12, ink, op=0.92))
    p.append('<rect x="286" y="1374" width="7" height="14" fill="#%s"><animate attributeName="opacity" values="1;0;1" dur="1.2s" repeatCount="indefinite"/></rect>' % ink)
    # Icarus raster bottom
    with open(os.path.join(OUT, "icarus-figure-%s.svg" % tag)) as f:
        b64 = re.search(r'base64,([A-Za-z0-9+/=]+)"', f.read()).group(1)
    streaks = []
    for i, x in enumerate([300, 360, 420, 480, 540, 600]):
        ln = random.randint(50, 100)
        streaks.append('<path d="M%d,%d L%d,%d" stroke="#%s" stroke-width="1" opacity="0"><animate attributeName="opacity" values="0;0.4;0" dur="%.1fs" begin="-%.1fs" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 -60;0 160" dur="%.1fs" begin="-%.1fs" repeatCount="indefinite"/></path>' % (
            x, 1420, x + random.randint(-6, 6), 1420 + ln, ink, 1.6 + i * 0.13, i * 0.37, 1.6 + i * 0.13, i * 0.37))
    p.append('<g fill="none" stroke-linecap="round">%s</g>' % "".join(streaks))
    p.append('<image href="data:image/png;base64,%s" x="190" y="1438" width="520" height="822"/>' % b64)
    content = "".join(p)

    # continuous feather fall: each feather travels the full page height, staggered so the fall never empties
    def falling(x, rot, s, op, blur, dur, begin):
        wander = (x, 120, x + 35, 900, x - 25, 1600, x + 15, 2360)
        return (
            '<g><animateTransform attributeName="transform" type="translate" values="%d %d;%d %d;%d %d;%d %d" keyTimes="0;0.35;0.7;1" dur="%ds" begin="-%ds" repeatCount="indefinite"/>'
            % (wander + (dur, begin)) + placed(0, 0, rot, s, feather(ink, 6, 7, "-%d" % (int(begin) % 9 + 1), op, blur)) + "</g>")

    far = [(80, -30, 0.5, 0.35, 100), (300, 20, 0.45, 0.3, 108), (520, 45, 0.55, 0.38, 96),
           (740, -15, 0.5, 0.32, 104), (860, 60, 0.45, 0.3, 110), (180, 10, 0.5, 0.34, 98)]
    mid = [(140, 25, 0.7, 0.55, 80), (380, -20, 0.65, 0.5, 84), (600, 35, 0.75, 0.58, 78),
           (820, -35, 0.7, 0.52, 82), (260, 50, 0.65, 0.5, 86), (700, 15, 0.7, 0.55, 79)]
    near = [(220, -25, 1.0, 0.85, 60), (460, 30, 0.9, 0.8, 64), (680, -40, 1.1, 0.9, 58),
            (120, 55, 0.95, 0.8, 62), (560, 20, 1.05, 0.85, 61), (840, -15, 0.9, 0.78, 63)]
    fall_far = "".join(falling(x, r, s, op, "sF", d, round(d * i / len(far), 1)) for i, (x, r, s, op, d) in enumerate(far))
    fall_front = "".join(falling(x, r, s, op, "sN", d, round(d * i / len(mid), 1)) for i, (x, r, s, op, d) in enumerate(mid))
    fall_front += "".join(falling(x, r, s, op, None, d, round(d * i / len(near), 1)) for i, (x, r, s, op, d) in enumerate(near))
    fall_front += particles(ink, [(150, 500, 1.4), (700, 700, 1.2), (200, 1000, 1.3), (760, 1200, 1.1), (450, 1600, 1.4), (300, 2000, 1.2)], 140)
    return '<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>%s</defs>%s%s%s</svg>' % (
        W, H, W, H, FILTERS, fall_far, content, fall_front)


for ink, tag in ((LIGHT, "light"), (DARK, "dark")):
    data = scene(ink, tag)
    with open(os.path.join(OUT, "scene-%s.svg" % tag), "w") as f:
        f.write(data)
print("done", {t: os.path.getsize(os.path.join(OUT, "scene-%s.svg" % t)) for t in ("light", "dark")})