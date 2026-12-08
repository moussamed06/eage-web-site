#!/usr/bin/env python3
"""Draw the three home-hero plates (Sahara dunes, Adrar mountains, camel caravan
foreground) as SVG and render them to WebP with Playwright.

Run:  python3 tools/plates.py      (needs node + playwright)
Writes assets/img/hero/{dunes,adrar,caravan}.webp. New art = new file name
(bump PLATE_VERSION) so phones do not keep the cached old one.
"""
import math, os, random, subprocess, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "img", "hero")
W, H = 2400, 1350
PLATE_VERSION = "1"


def f(v):
    return f"{v:.1f}"


def lerp(a, b, t):
    return a + (b - a) * t


def mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(lerp(x, y, t)):02x}" for x, y in zip(a, b))


GRAIN = '''<filter id="grain" x="0" y="0" width="100%" height="100%">
<feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="n"/>
<feColorMatrix type="saturate" values="0"/>
<feComponentTransfer><feFuncA type="table" tableValues="0 0.07"/></feComponentTransfer>
<feComposite in2="SourceGraphic" operator="in"/>
</filter>
<filter id="soft"><feGaussianBlur stdDeviation="1.2"/></filter>
<filter id="haze"><feGaussianBlur stdDeviation="18"/></filter>'''


# ------------------------------------------------------------------ dunes
def dune(x0, x1, base, height, crest=0.68, wob=0.0, step=6):
    """One wind-built dune: long windward slope, steep slip face, sharp crest.
    Returns (outline points, crest point)."""
    cx = lerp(x0, x1, crest)
    pts = []
    x = x0
    while x <= x1:
        if x <= cx:
            t = (x - x0) / (cx - x0)
            y = base - height * (math.sin(t * math.pi / 2) ** 1.6)
        else:
            t = (x - cx) / (x1 - cx)
            y = base - height * (1 - t) ** 1.8 * (1 - 0.15 * t)
        y += wob * math.sin(x / 37)
        pts.append((x, y))
        x += step
    pts.append((x1, base))
    return pts, (cx, base - height)


def path_closed(pts, bottom=H):
    d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts)
    return d + f" L{f(pts[-1][0])},{bottom} L{f(pts[0][0])},{bottom} Z"


def profile(rnd, y, h, x0=-200, x1=W + 200, step=6):
    """A continuous dune ridge line: crests at random spacing, long windward
    slopes, short slip faces. Returns points and the list of (crest_x, trough_x)."""
    crests = []
    x = x0 + rnd.uniform(0, 300)
    while x < x1 + 400:
        w = rnd.uniform(420, 820) * (h / 160) ** .3
        crests.append((x, x + w * rnd.uniform(.66, .78), x + w, h * rnd.uniform(.65, 1.15)))
        x += w
    pts = []
    xx = x0
    for a, c, b, hh in crests:
        while xx <= b and xx <= x1:
            if xx <= c:
                t = (xx - a) / (c - a)
                yy = y - hh * (.5 - .5 * math.cos(t * math.pi)) ** 1.25
            else:
                t = (xx - c) / (b - c)
                yy = y - hh * (1 - t) ** 1.6
            # round the crest a touch so it is not a knife edge
            pts.append((xx, yy))
            xx += step
    return pts, [(c, b, hh) for a, c, b, hh in crests if x0 < c < x1]


def dune_row(rnd, y, h, lit, shade, rim, ripples=0):
    pts, crests = profile(rnd, y, h)
    out = [f'<path d="{path_closed(pts)}" fill="{lit}"/>']
    def ys(x):
        return min(pts, key=lambda p: abs(p[0] - x))[1]
    for c, b, hh in crests:
        lee = [p for p in pts if c <= p[0] <= b]
        if len(lee) < 3:
            continue
        cy = ys(c)
        # crescent shadow: down the slip face, then back up a soft inner curve
        depth = hh * .55
        back = []
        n = 12
        for i in range(n + 1):
            t = 1 - i / n
            x = lerp(c, b, t) - (b - c) * .55 * math.sin(t * math.pi) * .35
            yy = lerp(cy, ys(b), t) + depth * math.sin(t * math.pi) * .9
            back.append((x, yy))
        sh = "M" + " L".join(f"{f(x)},{f(yy)}" for x, yy in lee + back) + " Z"
        out.append(f'<path d="{sh}" fill="{shade}"/>')
        rim_pts = [p for p in pts if c - (b - c) * 1.6 <= p[0] <= c]
        out.append('<path d="M' + " L".join(f"{f(x)},{f(yy)}" for x, yy in rim_pts) + f'" fill="none" stroke="{rim}" stroke-width="{f(1.6 + 1.6 * h / 160)}" stroke-linecap="round" opacity=".7"/>')
    for k in range(ripples):
        off = h * (.35 + k * .22)
        rp = [(x, yy + off + 4 * math.sin(x / 15 + k * 2)) for x, yy in pts]
        out.append('<path d="M' + " L".join(f"{f(x)},{f(yy)}" for x, yy in rp) + f'" fill="none" stroke="{shade}" stroke-opacity=".22" stroke-width="1.4"/>')
    return "".join(out)


def sky(id_, stops):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">{s}</linearGradient>'


def plate_dunes():
    rnd = random.Random(3)
    sand_far, sand_near = "#EFD3A4", "#D9A055"
    rows = []
    specs = [  # y, height, lit, shade, rim, ripples
        (735, 45, "#F3DFBA", "#E6CA9E", "#FFF3DC", 0),
        (800, 70, "#EFCF98", "#DDB47E", "#FFEECD", 0),
        (880, 110, "#E9BC7C", "#CF9858", "#FFE6B4", 1),
        (1010, 170, "#E0A962", "#BD7F42", "#FFDDA0", 2),
        (1220, 250, "#D6974E", "#A86531", "#FFD28E", 3),
        (1420, 300, "#CB8843", "#93552A", "#FFC983", 3),
    ]
    for y, h, lit, shade, rim, rip in specs:
        rows.append(dune_row(rnd, y, h, lit, shade, rim, ripples=rip))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>{GRAIN}
{sky("s", [(0, "#8FC1D6"), (.45, "#CFE0DD"), (.62, "#F7E8CC"), (.7, "#FBEBD0")])}
<radialGradient id="sun" cx="1880" cy="560" r="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFF6DA" stop-opacity=".95"/><stop offset=".12" stop-color="#FFEFC4" stop-opacity=".7"/><stop offset="1" stop-color="#FFEFC4" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#s)"/>
<rect width="{W}" height="{H}" fill="url(#sun)"/>
<circle cx="1880" cy="560" r="46" fill="#FFF8E4"/>
{rows[0]}
<rect y="660" width="{W}" height="140" fill="#F6E4C4" opacity=".35" filter="url(#haze)"/>
{"".join(rows[1:])}
<rect width="{W}" height="{H}" filter="url(#grain)"/>
</svg>'''


# ------------------------------------------------------------------ Adrar
def ridge(x0, x1, base, peaks, rnd, step=5, rough=6):
    pts = []
    for x in range(int(x0), int(x1) + 1, step):
        h = 0
        for cx, hh, ww in peaks:
            h = max(h, hh * math.exp(-((x - cx) / ww) ** 2))
        h += rnd.uniform(-rough, rough) * min(1, h / 80) + 5 * math.sin(x / 31) * min(1, h / 80)
        pts.append((x, base - h))
    return pts


def mesa(x0, x1, base, top, rnd, cap=14):
    """Flat-topped butte: caprock, steep cliff, talus apron. Returns svg."""
    ramp = (x1 - x0) * .06
    talus = (x1 - x0) * .14
    tl = [(x0 - talus, base), (x0, base - (base - top) * .28), (x0 + ramp, top + 6), (x0 + ramp + 10, top)]
    for x in range(int(x0 + ramp + 10), int(x1 - ramp - 10), 14):
        tl.append((x, top + rnd.uniform(-3, 2)))
    tl += [(x1 - ramp - 10, top), (x1 - ramp, top + 6), (x1, base - (base - top) * .3), (x1 + talus, base)]
    d = "M" + " L".join(f"{f(x)},{f(y)}" for x, y in tl) + " Z"
    hgt = base - top
    g = f'<g><path d="{d}" fill="url(#cliff)"/>'
    g += f'<clipPath id="m{int(x0)}"><path d="{d}"/></clipPath><g clip-path="url(#m{int(x0)})">'
    # strata bands
    yy = top
    k = 0
    while yy < base:
        th = rnd.uniform(.05, .11) * hgt
        col = ["#B86B3E", "#9C5530", "#C97F4C", "#8A4A2B"][k % 4]
        g += f'<rect x="{f(x0 - talus)}" y="{f(yy)}" width="{f(x1 - x0 + 2 * talus)}" height="{f(th)}" fill="{col}" opacity=".55"/>'
        yy += th + rnd.uniform(2, 10)
        k += 1
    # vertical erosion runnels
    for _ in range(int((x1 - x0) / 26)):
        x = rnd.uniform(x0, x1)
        g += f'<path d="M{f(x)},{f(top + cap)} q{f(rnd.uniform(-6, 6))},{f(hgt * .4)} {f(rnd.uniform(-10, 10))},{f(hgt * .75)}" stroke="#6B3520" stroke-opacity=".35" stroke-width="{f(rnd.uniform(1.5, 4))}" fill="none"/>'
    # shadowed right flank and lit caprock
    g += f'<rect x="{f(x1 - (x1 - x0) * .28)}" y="{f(top)}" width="{f((x1 - x0) * .5)}" height="{f(hgt)}" fill="#3E1E14" opacity=".32"/>'
    g += f'<rect x="{f(x0)}" y="{f(top)}" width="{f(x1 - x0)}" height="{cap}" fill="#E39A5E" opacity=".75"/>'
    g += '</g></g>'
    return g


def palm(x, y, s=1.0):
    t = f'<path d="M{f(x)},{f(y)} q{f(7*s)},{f(-48*s)} {f(3*s)},{f(-104*s)}" stroke="#2B1D14" stroke-width="{f(7*s)}" fill="none" stroke-linecap="round"/>'
    tx, ty = x + 3 * s, y - 104 * s
    for ang, ln in [(-165, 62), (-140, 56), (-110, 44), (-80, 40), (-50, 56), (-20, 62), (5, 50), (-190, 48)]:
        a = math.radians(ang)
        ex, ey = tx + math.cos(a) * ln * s, ty + math.sin(a) * ln * s + 26 * s
        mx, my = tx + math.cos(a) * ln * .5 * s, ty + math.sin(a) * ln * .5 * s - 10 * s
        t += f'<path d="M{f(tx)},{f(ty)} Q{f(mx)},{f(my)} {f(ex)},{f(ey)}" stroke="#1F3A2C" stroke-width="{f(6*s)}" fill="none" stroke-linecap="round"/>'
    return t


def plate_adrar():
    rnd = random.Random(9)
    far = ridge(-50, W + 50, 760, [(1500, 330, 260), (1840, 410, 220), (2150, 300, 200), (1150, 180, 200)], rnd)
    far2 = ridge(-50, W + 50, 790, [(300, 120, 260), (700, 170, 240), (1950, 210, 300)], rnd)
    g = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>{GRAIN}
{sky("s", [(0, "#2C3560"), (.38, "#7A6A86"), (.55, "#E39A6B"), (.64, "#F6C48A")])}
<linearGradient id="cliff" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C47744"/><stop offset="1" stop-color="#7A3F25"/></linearGradient>
<linearGradient id="farg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5E4A66"/><stop offset="1" stop-color="#9B7A86"/></linearGradient>
<linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B0683C"/><stop offset="1" stop-color="#5C2F1C"/></linearGradient>
<radialGradient id="sun" cx="1840" cy="700" r="640" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#FFD9A0" stop-opacity=".95"/><stop offset=".2" stop-color="#F7A86A" stop-opacity=".45"/><stop offset="1" stop-color="#F7A86A" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#s)"/>
<rect width="{W}" height="{H}" fill="url(#sun)"/>
<circle cx="1840" cy="690" r="54" fill="#FFE2B0"/>
<path d="{path_closed(far)}" fill="url(#farg)"/>
<path d="{path_closed(far2)}" fill="#8C6262"/>
<rect y="740" width="{W}" height="90" fill="#F2B98A" opacity=".18" filter="url(#haze)"/>
'''
    for x0, x1, top, base in [(-120, 520, 560, 900), (640, 1150, 640, 900), (1480, 2050, 600, 920), (2180, 2600, 680, 910)]:
        g += mesa(x0, x1, base, top, rnd)
    plain = ridge(-50, W + 50, 925, [(400, 60, 300), (1300, 40, 400), (2100, 70, 300)], rnd, rough=3)
    g += f'<path d="{path_closed(plain)}" fill="url(#ground)"/>'
    for px, py, s in [(860, 970, 1.15), (930, 985, .85), (1010, 975, 1.3), (1100, 990, .9), (1180, 982, 1.05), (1250, 995, .7)]:
        g += palm(px, py, s)
    rock = ridge(-50, W + 50, 1180, [(200, 160, 260), (900, 90, 300), (1700, 180, 340), (2300, 220, 260)], rnd, rough=9)
    g += f'<path d="{path_closed(rock)}" fill="#4A2416"/>'
    for _ in range(22):
        bx, by, r = rnd.uniform(0, W), rnd.uniform(1190, 1330), rnd.uniform(14, 40)
        pts = [(bx + r * 1.5 * math.cos(a) * rnd.uniform(.75, 1.1), by - abs(r * math.sin(a)) * rnd.uniform(.7, 1.1)) for a in [math.pi * k / 6 for k in range(7)]]
        g += '<path d="M' + " L".join(f"{f(x)},{f(y)}" for x, y in pts) + ' Z" fill="#2F160D"/>'
        g += f'<path d="M{f(pts[4][0])},{f(pts[4][1])} L{f(pts[5][0])},{f(pts[5][1])} L{f(pts[6][0])},{f(pts[6][1])}" stroke="#8A4A2B" stroke-width="2" fill="none" opacity=".7"/>'
    g += f'<rect width="{W}" height="{H}" filter="url(#grain)"/></svg>'
    return g


# ------------------------------------------------------------------ caravan foreground
def camel(x, y, s, color):
    """Walking dromedary facing right. (x, y) = ground under its feet."""
    body = ("M4,-50 C6,-62 16,-70 28,-72 C36,-88 52,-90 58,-74 C62,-66 68,-62 74,-63 "
            "C79,-67 82,-77 84,-87 C85,-93 89,-97 95,-96 L101,-93 L101,-89 "
            "C96,-88 93,-86 91,-82 C89,-72 85,-60 79,-50 C77,-44 73,-40 70,-37 "
            "C54,-33 36,-33 22,-37 C14,-38 7,-42 4,-50 Z")
    legs = [((68, -38), (66, -18), (61, -1)), ((71, -38), (74, -18), (78, -1)),
            ((24, -38), (23, -18), (19, -1)), ((20, -38), (14, -19), (11, -1))]
    g = f'<g transform="translate({f(x)},{f(y)}) scale({f(s)})" fill="{color}" stroke="{color}">'
    g += f'<path d="{body}" stroke="none"/>'
    for (ax, ay), (bx, by), (cx, cy) in legs:
        g += f'<path d="M{ax},{ay} L{bx},{by} L{cx},{cy}" fill="none" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round"/>'
    g += '<path d="M5,-50 q-5,8 -3,20" fill="none" stroke-width="2"/>'
    return g + '</g>'


def rider(x, y, s, color):
    """Seated rider on the hump, turban tail blowing back."""
    return (f'<g transform="translate({f(x)},{f(y)}) scale({f(s)})" fill="{color}">'
            '<path d="M38,-84 C37,-96 40,-104 47,-106 C53,-104 55,-96 54,-84 Z"/>'
            '<path d="M41,-84 L36,-70 L44,-72 Z"/>'
            '<circle cx="47" cy="-111" r="5.5"/>'
            '<path d="M42,-113 C44,-119 52,-119 53,-112 C49,-114 45,-114 42,-113 Z"/>'
            '<path d="M42,-110 C36,-110 31,-106 27,-108 C31,-104 37,-105 43,-107 Z"/></g>')


def plate_caravan():
    rnd = random.Random(5)
    pts, (cx, cy) = dune(-200, W + 200, 1350, 400, crest=.8)
    pts = [(x, y + 18 * math.sin(x / 210)) for x, y in pts]
    d = path_closed(pts)
    g = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>{GRAIN}
<linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#C98845"/><stop offset="1" stop-color="#9A5A2A"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset=".55" stop-color="#3A2014" stop-opacity="0"/><stop offset="1" stop-color="#2A170F" stop-opacity=".65"/></linearGradient>
</defs>
<path d="{d}" fill="url(#fd)"/>
'''
    lee = [p for p in pts if p[0] >= cx]
    back = [(lerp(cx, W + 200, 1 - i / 14) - 260 * math.sin((1 - i / 14) * math.pi), lerp(cy, 1350, 1 - i / 14) + 160 * math.sin((1 - i / 14) * math.pi)) for i in range(15)]
    g += '<path d="M' + " L".join(f"{f(x)},{f(y)}" for x, y in lee + back) + ' Z" fill="#6A3A1E" opacity=".85"/>'
    crest_line = [p for p in pts if p[0] <= cx]
    g += f'<path d="M' + " L".join(f"{f(x)},{f(y)}" for x, y in crest_line) + '" fill="none" stroke="#FFD08A" stroke-width="4" opacity=".7"/>'
    for k in range(7):
        rp = [(x, y + 40 + k * 34 + 8 * math.sin(x / 23 + k)) for x, y in pts if x < cx - 60]
        g += f'<path d="M' + " L".join(f"{f(x)},{f(y)}" for x, y in rp) + '" fill="none" stroke="#8E5428" stroke-opacity=".35" stroke-width="2"/>'
    # caravan walking up the windward slope toward the crest
    ys = {round(x): y for x, y in pts}
    def ground(x):
        return min((abs(k - x), v) for k, v in ys.items())[1]
    for i, (x, s) in enumerate([(1380, 2.1), (1630, 2.1), (1880, 2.1)]):
        yh, yf = ground(x + 15 * s), ground(x + 70 * s)
        ang = math.degrees(math.atan2(yf - yh, 55 * s))
        y = ground(x + 40 * s) + 3
        part = camel(x, y, s, "#24150D") + (rider(x, y, s, "#24150D") if i != 1 else "")
        g += f'<g transform="rotate({f(ang)} {f(x + 40 * s)} {f(y)})">{part}</g>' 
    g += f'<path d="{d}" fill="url(#fade)"/><path d="{d}" filter="url(#grain)" fill="#000"/>'
    g += '</svg>'
    return g


def render(svg, out, transparent=False):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "p.svg")
        open(src, "w").write(svg)
        png = os.path.join(tmp, "p.png")
        js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await b.newPage({{viewport:{{width:{W},height:{H}}}}});await p.goto('file://{src}');
await p.screenshot({{path:'{png}',omitBackground:{str(transparent).lower()}}});await b.close();}})();"""
        subprocess.run(["node", "-e", js], check=True)
        from PIL import Image
        im = Image.open(png)
        im = im.convert("RGBA" if transparent else "RGB")
        im.save(out, "WEBP", quality=82, method=6)
        sm = im.resize((W // 2, H // 2), Image.LANCZOS)
        sm.save(out.replace(".webp", "-sm.webp"), "WEBP", quality=80, method=6)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn, tr in [("dunes", plate_dunes, False), ("adrar", plate_adrar, False), ("caravan", plate_caravan, True)]:
        render(fn(), os.path.join(OUT, f"{name}-v{PLATE_VERSION}.webp"), tr)
        print("wrote", name)
