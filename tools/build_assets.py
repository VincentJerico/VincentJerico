import math, os, random, re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "assets")
LIGHT, DARK = "1f2328", "e6edf3"
random.seed(23)

FILTERS = (
    '<filter id="bF" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="2.2"/></filter>'
    '<filter id="bN" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="0.9"/></filter>'
)


from feather_lib import feather


def placed(x, y, rot, s, inner):
    return '<g transform="translate(%d,%d) rotate(%d) scale(%.2f)">%s</g>' % (x, y, rot, s, inner)


def glow_defs(gid, ink, op):
    return (
        '<radialGradient id="%s" cx="50%%" cy="50%%" r="50%%">'
        '<stop offset="0%%" stop-color="#%s" stop-opacity="%.2f"/>'
        '<stop offset="100%%" stop-color="#%s" stop-opacity="0"/></radialGradient>'
    ) % (gid, ink, op, ink)


def glow_body(gid, cx, cy, rx, ry):
    return '<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="url(#%s)"/>' % (cx, cy, rx, ry, gid)


def particles(ink, spots, fall):
    out = []
    for i, (x, y, r) in enumerate(spots):
        out.append(
            '<circle cx="%d" cy="%d" r="%.1f" fill="#%s" opacity="0">'
            '<animate attributeName="opacity" values="0;0.7;0" dur="%ss" begin="-%ds" repeatCount="indefinite"/>'
            '<animateTransform attributeName="transform" type="translate" values="0 0;%d %d" dur="%ss" begin="-%ds" repeatCount="indefinite"/>'
            "</circle>" % (x, y, r, ink, fall, i * 1.3, random.randint(-14, 14), fall, fall, i * 1.3))
    return "".join(out)


def streaks(ink, xs, y0, span, n=6):
    out = []
    for i, x in enumerate(xs[:n]):
        ln = random.randint(40, 90)
        out.append(
            '<path d="M%d,%d L%d,%d" stroke="#%s" stroke-width="1" opacity="0">'
            '<animate attributeName="opacity" values="0;0.35;0" dur="%.1fs" begin="-%.1fs" repeatCount="indefinite"/>'
            '<animateTransform attributeName="transform" type="translate" values="0 -60;0 %d" dur="%.1fs" begin="-%.1fs" repeatCount="indefinite"/>'
            "</path>" % (x, y0, x + random.randint(-5, 5), y0 + ln, ink, 1.7 + i * 0.15, i * 0.41, span, 1.7 + i * 0.15, i * 0.41))
    return "".join(out)


def sun_svg(ink):
    rays = []
    for i in range(44):
        a = i * 2 * math.pi / 44 + random.uniform(-0.02, 0.02)
        ln = random.uniform(26, 50)
        r0, r1 = 46.0, 46.0 + ln
        px, py = -math.sin(a), math.cos(a)
        x0, y0 = math.cos(a) * r0, math.sin(a) * r0
        x1, y1 = math.cos(a) * r1, math.sin(a) * r1
        m1x = math.cos(a) * (r0 + ln / 3) + px * random.uniform(-3, 3)
        m1y = math.sin(a) * (r0 + ln / 3) + py * random.uniform(-3, 3)
        m2x = math.cos(a) * (r0 + 2 * ln / 3) + px * random.uniform(-3, 3)
        m2y = math.sin(a) * (r0 + 2 * ln / 3) + py * random.uniform(-3, 3)
        rays.append('<path d="M%.1f,%.1f C%.1f,%.1f %.1f,%.1f %.1f,%.1f"/>' % (x0, y0, m1x, m1y, m2x, m2y, x1, y1))
    ticks = []
    for i in range(24):
        a = i * 2 * math.pi / 24 + 0.13
        ticks.append('<path d="M%.1f,%.1f L%.1f,%.1f"/>' % (
            math.cos(a) * 42, math.sin(a) * 42, math.cos(a) * 46, math.sin(a) * 46))
    back = (placed(-70, -30, -40, 0.5, feather(ink, 7, 8, "-2", 0.4, "bF"))
            + placed(62, 34, 30, 0.42, feather(ink, 6, 7, "-4", 0.35, "bF")))
    front = (placed(-46, 22, -28, 0.55, feather(ink, 6, 7, "-1", 0.9))
             + placed(38, -52, 150, 0.46, feather(ink, 7, 8, "-3", 0.75, "bN")))
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="240" height="300" viewBox="-120 -120 240 300">'
        '<defs>%s%s</defs>%s%s'
        '<g fill="none" stroke="#%s" stroke-linecap="round">'
        '<g stroke-width="1.1"><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="120s" repeatCount="indefinite"/>%s</g>'
        '<g stroke-width="0.8" opacity="0.8">%s</g>'
        '<circle r="40" stroke-width="1.4"/>'
        '<circle r="40" cx="0.8" cy="0.6" stroke-width="0.7" opacity="0.6"/>'
        "</g>%s%s</svg>"
    ) % (glow_defs("gs", ink, 0.16), FILTERS, glow_body("gs", 0, 0, 105, 105), back,
         ink, "".join(rays), "".join(ticks), front,
         particles(ink, [(-18, 60, 1.6), (8, 74, 1.2), (26, 58, 1.4), (-4, 92, 1.0), (16, 104, 1.3)], 90))


def divider_svg(ink):
    far = [(30, 30, -20, 0.5, 0.35), (180, 90, 25, 0.45, 0.3), (430, 20, 40, 0.55, 0.4),
           (760, 100, -30, 0.5, 0.32), (950, 40, 15, 0.45, 0.35)]
    mid = [(120, 60, 15, 0.75, 0.6), (320, 110, -15, 0.8, 0.65), (560, 50, 30, 0.7, 0.6), (840, 90, -40, 0.75, 0.62)]
    near = [(240, 30, -35, 1.05, 0.95), (640, 70, 20, 1.15, 1.0), (900, 20, 55, 0.95, 0.9), (110, 110, 60, 0.9, 0.85)]
    body = "".join(placed(x, y, r, s, feather(ink, 7, 8, "-%d" % (i + 1), op, "bF"))
                   for i, (x, y, r, s, op) in enumerate(far))
    body += "".join(placed(x, y, r, s, feather(ink, 6, 7, "-%d" % (i + 6), op, "bN"))
                    for i, (x, y, r, s, op) in enumerate(mid))
    body += streaks(ink, [150, 380, 520, 700, 880, 980], 0, 200)
    body += "".join(placed(x, y, r, s, feather(ink, 5, 6, "-%d" % (i + 11), op))
                    for i, (x, y, r, s, op) in enumerate(near))
    body += particles(ink, [(100, 40, 1.4), (300, 150, 1.1), (500, 90, 1.3), (720, 160, 1.0), (930, 120, 1.2)], 90)
    return '<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="200" viewBox="0 0 1000 200"><defs>%s</defs>%s</svg>' % (FILTERS, body)


def stack_svg(ink, tag):
    with open(os.path.join(OUT, "stack-%s.svg" % tag)) as f:
        old = f.read()
    icons = "".join(re.findall(r'<svg x="\d+" y="0" width="32" height="32" viewBox="[^"]*">.*?</svg>', old, re.S))
    behind = "".join(placed(x, 14, r, 0.4, feather(ink, 7, 8, "-%d" % (i + 1), 0.5, "bN"))
                     for i, (x, r) in enumerate([(44, -20), (156, 25), (268, -30), (380, 15), (492, -15)]))
    front = (placed(100, 36, -25, 0.32, feather(ink, 6, 7, "-6", 0.45, "bN"))
             + placed(300, 40, 30, 0.3, feather(ink, 7, 8, "-7", 0.4, "bN"))
             + placed(470, 34, -40, 0.34, feather(ink, 6, 8, "-8", 0.45, "bN"))
             + placed(540, 44, 20, 0.28, feather(ink, 5, 6, "-9", 0.6)))
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="592" height="96" viewBox="0 0 592 96">'
        '<defs>%s%s</defs>%s%s<g transform="translate(0,32)">%s</g>%s%s</svg>'
    ) % (glow_defs("gk", ink, 0.06), FILTERS, glow_body("gk", 296, 48, 300, 44), behind, icons, front,
         particles(ink, [(80, 20, 1.2), (250, 70, 1.0), (420, 24, 1.3), (560, 74, 1.1)], 60))


def figure_svg(ink, tag):
    with open(os.path.join(OUT, "icarus-figure-%s.svg" % tag)) as f:
        old = f.read()
    b64 = re.search(r'base64,([A-Za-z0-9+/=]+)"', old).group(1)
    behind = (placed(140, 300, -30, 0.6, feather(ink, 8, 9, "-1", 0.5, "bF"))
              + placed(760, 1000, 25, 0.55, feather(ink, 7, 9, "-2", 0.45, "bF")))
    over = (
        placed(300, 520, -25, 0.7, feather(ink, 6, 7, "-3", 0.85))
        + placed(640, 690, 22, 0.62, feather(ink, 7, 8, "-4", 0.7, "bN"))
        + placed(450, 960, 48, 0.9, feather(ink, 5, 6, "-5", 0.95))
        + placed(700, 380, -14, 0.5, feather(ink, 8, 9, "-6", 0.5, "bF"))
        + placed(150, 820, 60, 0.55, feather(ink, 6, 8, "-7", 0.5, "bN"))
    )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="1420" viewBox="0 0 900 1420">'
        '<defs>%s%s</defs>%s'
        '<g fill="none" stroke-linecap="round">%s</g>%s'
        '<image href="data:image/png;base64,%s" x="43" y="134" width="814" height="1286"/>'
        "%s%s</svg>"
    ) % (glow_defs("gf", ink, 0.10), FILTERS, glow_body("gf", 450, 800, 430, 620),
         streaks(ink, [210, 280, 350, 430, 500, 570, 640, 700], 10, 220, 8), behind, b64, over,
         particles(ink, [(300, 300, 1.6), (560, 520, 1.3), (420, 760, 1.5), (660, 980, 1.2), (240, 1100, 1.4)], 120))


for ink, tag in ((LIGHT, "light"), (DARK, "dark")):
    for name, fn in (("sun", sun_svg), ("feathers", divider_svg), ("stack", lambda i: stack_svg(i, tag)),
                     ("icarus-figure", lambda i: figure_svg(i, tag))):
        data = fn(ink)
        with open(os.path.join(OUT, "%s-%s.svg" % (name, tag)), "w") as f:
            f.write(data)
print("done", {n: os.path.getsize(os.path.join(OUT, "%s-%s.svg" % (n, t)))
               for n in ("sun", "feathers", "stack", "icarus-figure") for t in ("light", "dark")})