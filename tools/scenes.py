"""SVG drawings for the card illustrations and page dune bands. (The old drawn home journey, journey_svg, is no longer used on the site; the home hero now uses the plates from tools/plates.py.)
and the small card illustrations. Pure Python, no dependencies; everything is drawn as SVG
so it stays sharp and light."""
import math, random

VW, VH = 1600, 900          # journey viewBox
# Each layer is wider than the view and slides left as the visitor scrolls.
# travel = how far it moves (in viewBox units) between the start and the end of the journey.
LAYERS = {"far": 800, "mid": 1760, "near": 3200}


def _f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _path(points, close_to=VH):
    """Closed path from a list of (x, y), filled down to the bottom of the view."""
    d = "M" + " L".join(f"{_f(x)},{_f(y)}" for x, y in points)
    return d + f" L{_f(points[-1][0])},{close_to} L{_f(points[0][0])},{close_to} Z"


def _line(points):
    return "M" + " L".join(f"{_f(x)},{_f(y)}" for x, y in points)


def _dunes(x0, x1, base, amp, wl, phase, step=8, taper=0):
    """Wind-shaped dunes: a gentle windward slope and a steeper slip face.
    taper: over the last `taper` units the sand sinks out of sight (into the rocks behind)."""
    pts = []
    x = x0
    while x <= x1:
        t = (x / wl + phase) % 1.0
        # asymmetric crest: rises slowly (0..0.7), drops fast (0.7..1)
        s = (t / 0.7) if t < 0.7 else (1 - (t - 0.7) / 0.3)
        s = s * s * (3 - 2 * s)
        y = base - amp * s - amp * .18 * math.sin(x / (wl * .37) + phase * 7)
        if taper and x > x1 - taper:
            k = (x - (x1 - taper)) / taper
            y += k * k * 320
        pts.append((x, y))
        x += step
    return pts


def _mountains(x0, x1, base, peaks, seed, step=6):
    rnd = random.Random(seed)
    jitter = [rnd.uniform(-1, 1) for _ in range(int((x1 - x0) / step) + 2)]
    pts = []
    for i, x in enumerate(range(int(x0), int(x1) + 1, step)):
        h = 0
        for cx, height, width in peaks:
            h = max(h, height * math.exp(-((x - cx) / width) ** 2))
        # rough, rocky skyline
        h += (jitter[i] * 6 + 4 * math.sin(x / 23)) * min(1, h / 60)
        pts.append((x, base - h))
    return pts


def _mesas(x0, x1, base, tops, seed, step=5):
    """Flat-topped plateaus with steep cliffs, like the Adrar escarpments."""
    rnd = random.Random(seed)
    pts = []
    for x in range(int(x0), int(x1) + 1, step):
        h = 0
        for a, b, height in tops:
            ramp = 26
            if a - ramp < x < b + ramp:
                k = min(1, (x - (a - ramp)) / ramp, ((b + ramp) - x) / ramp)
                k = k ** .6
                h = max(h, height * k)
        h += rnd.uniform(-2, 2) if h > 10 else 0
        pts.append((x, base - h))
    return pts


def _palm(x, y, s=1.0):
    trunk = f'<path d="M{_f(x)},{_f(y)} q{_f(6*s)},{_f(-40*s)} {_f(2*s)},{_f(-86*s)}" stroke="#3B2A1E" stroke-width="{_f(6*s)}" fill="none" stroke-linecap="round"/>'
    tx, ty = x + 2 * s, y - 86 * s
    fronds = ""
    for ang, ln in [(-160, 52), (-130, 46), (-95, 36), (-60, 46), (-25, 52), (10, 40), (-195, 40)]:
        a = math.radians(ang)
        ex, ey = tx + math.cos(a) * ln * s, ty + math.sin(a) * ln * s + 18 * s
        mx, my = tx + math.cos(a) * ln * .5 * s, ty + math.sin(a) * ln * .5 * s - 8 * s
        fronds += f'<path d="M{_f(tx)},{_f(ty)} Q{_f(mx)},{_f(my)} {_f(ex)},{_f(ey)}" stroke="#2F5A45" stroke-width="{_f(5*s)}" fill="none" stroke-linecap="round"/>'
    return trunk + fronds


def _camel(x, y, s=1.0, color="#3B2A1E"):
    """A small walking camel silhouette, facing right. (x, y) = where its feet touch the ground."""
    p = ("M0,0 l3,-26 l-1,-10 c-2,-8 2,-16 10,-20 c6,-10 18,-12 26,-4 c6,-6 14,-4 18,4 "
         "c4,-2 6,-8 8,-16 c1,-6 4,-10 9,-10 c5,0 9,3 9,6 l-4,2 c-3,6 -6,14 -10,22 "
         "c-2,6 -6,10 -12,12 l-2,14 l3,26 l-5,0 l-4,-24 l-6,-6 l-4,6 l-2,24 l-5,0 l0,-26 "
         "c-8,2 -18,2 -26,0 l-3,26 l-5,0 l1,-24 l-4,-4 l-5,28 z")
    return (f'<path transform="translate({_f(x)},{_f(y)}) scale({_f(s)})" d="{p}" fill="{color}"/>')


def journey_svg(labels):
    """The home-page journey. JS moves the layers, the sun and the sky colours on scroll."""
    far_w, mid_w, near_w = VW + LAYERS["far"], VW + LAYERS["mid"], VW + LAYERS["near"]

    # ---- far: pale dune line, then the Kediet ej Jill massif in the haze
    far = f'<path d="{_path(_mountains(1050, far_w, 612, [(1350, 120, 140), (1700, 250, 210), (1980, 300, 160), (2250, 190, 170)], 3))}" fill="#7C5C66"/>'
    far += f'<path d="{_path(_mountains(1150, far_w, 618, [(1500, 90, 160), (1850, 150, 200), (2300, 120, 150)], 5))}" fill="#8F6B6E"/>'
    far += f'<path d="{_path(_dunes(0, 1750, 604, 22, 340, .2, taper=500))}" fill="#EFD5A6"/>'

    # ---- mid: dunes with a caravan, then the Adrar mesas
    mesas = _mesas(1700, mid_w, 690, [(1900, 2300, 210), (2420, 2700, 150), (2820, 3300, 240)], 7)
    mid = f'<path d="{_path(mesas)}" fill="#A9653E"/>'
    # strata bands on the cliffs
    mid += '<g clip-path="url(#mesaclip)">' + "".join(
        f'<rect x="1600" y="{y}" width="{mid_w}" height="{h}" fill="{c}"/>'
        for y, h, c in [(470, 14, "#C27C4C"), (520, 9, "#8C4F30"), (560, 18, "#B87245"), (610, 8, "#8C4F30"), (640, 20, "#9A5A37"), (690, 210, "#8C5232")]) + '</g>'
    mid_d = _dunes(0, 2300, 676, 46, 430, .55, taper=420)
    mid += f'<path d="{_path(mid_d)}" fill="#E7BF80"/>'
    mid += f'<path d="{_line(_dunes(0, 1900, 680, 40, 430, .55))}" fill="none" stroke="#C99350" stroke-opacity=".5" stroke-width="2"/>'
    for i, cx in enumerate([900, 960, 1022]):
        y = min(p[1] for p in mid_d if abs(p[0] - cx) < 5) + 2
        mid += _camel(cx, y, .55 - i * .02)

    # ---- near: big dunes with ripples, an oasis, then rocky ground and boulders
    rock = _mountains(2300, near_w, 812, [(2900, 40, 220), (3400, 120, 260), (3900, 200, 300), (4500, 170, 260)], 11, step=8)
    near = f'<path d="{_path(rock)}" fill="#8A5636"/>'
    near += f'<path d="{_path(_mountains(2400, near_w, 840, [(3200, 50, 200), (3800, 90, 260), (4400, 110, 220)], 13, step=8))}" fill="#6E4129"/>'
    rnd = random.Random(21)
    for _ in range(26):
        bx, by, r = rnd.uniform(3000, near_w), rnd.uniform(850, 890), rnd.uniform(6, 22)
        near += f'<ellipse cx="{_f(bx)}" cy="{_f(by)}" rx="{_f(r * 1.4)}" ry="{_f(r)}" fill="#5B3522" fill-opacity=".8"/>'
    for px, py, s in [(2640, 812, 1.0), (2700, 820, .8), (2780, 815, 1.15), (2850, 826, .75)]:
        near += _palm(px, py, s)
    near_d = _dunes(0, 3000, 790, 92, 620, .1, taper=520)
    near += f'<path d="{_path(near_d)}" fill="#DBA65E"/>'
    near += f'<path d="{_path(_dunes(0, 3000, 812, 60, 620, .1, taper=520))}" fill="#C98F48" fill-opacity=".55"/>'
    for k in range(6):
        near += f'<path d="{_line(_dunes(0, 2500, 830 + k * 12, 50 - k * 4, 620, .1 + k * .004, step=14))}" fill="none" stroke="#B37A3A" stroke-opacity=".35" stroke-width="1.5"/>'

    stars = "".join(f'<circle cx="{_f(random.Random(i).uniform(0, VW))}" cy="{_f(random.Random(i * 7).uniform(20, 360))}" r="{_f(random.Random(i * 3).uniform(.8, 2.2))}" fill="#fff"/>' for i in range(60))

    return f'''<svg class="journey-svg" viewBox="0 0 {VW} {VH}" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop id="sky0" offset="0" stop-color="#A9D3E2"/><stop id="sky1" offset=".75" stop-color="#FBEED6"/></linearGradient>
<linearGradient id="haze" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBEED6" stop-opacity=".0"/><stop offset=".25" stop-color="#FBEED6" stop-opacity=".25"/><stop offset="1" stop-color="#FBEED6" stop-opacity=".0"/></linearGradient>
<radialGradient id="glow"><stop offset="0" stop-color="#FFF4D0" stop-opacity=".9"/><stop offset="1" stop-color="#FFF4D0" stop-opacity="0"/></radialGradient>
<clipPath id="mesaclip"><path d="{_path(mesas)}"/></clipPath>
</defs>
<rect width="{VW}" height="{VH}" fill="url(#sky)"/>
<g class="j-stars" opacity="0">{stars}</g>
<g class="j-sun"><circle r="150" fill="url(#glow)"/><circle class="j-sun-disc" r="44" fill="#FFE39A"/></g>
<g class="j-layer" data-travel="{LAYERS["far"]}">{far}</g>
<g class="j-layer" data-travel="{LAYERS["mid"]}">{mid}</g>
<g class="j-layer" data-travel="{LAYERS["near"]}">{near}</g>
<rect class="j-dusk" width="{VW}" height="{VH}" fill="#2E375E" opacity="0"/>
</svg>'''


# ------------------------------------------------------------------ card illustrations
def card_scene(kind):
    if kind == "globe":
        # Nouakchott linked to Kuwait and Basrah on a simple globe
        g = '<rect width="400" height="250" fill="#2E375E"/>'
        g += '<circle cx="200" cy="300" r="250" fill="#36427A"/>'
        for r in (210, 170, 130):
            g += f'<ellipse cx="200" cy="300" rx="{r + 40}" ry="{r}" fill="none" stroke="#fff" stroke-opacity=".08"/>'
        pts = {"nkc": (90, 150), "kw": (300, 120), "bs": (285, 95)}
        g += '<path d="M90,150 Q195,20 300,120" fill="none" stroke="#E9B51A" stroke-width="2.5" stroke-dasharray="6 5"/>'
        g += '<path d="M90,150 Q190,0 285,95" fill="none" stroke="#448F78" stroke-width="2.5" stroke-dasharray="6 5"/>'
        for k, (x, y) in pts.items():
            g += f'<circle cx="{x}" cy="{y}" r="6" fill="#fff"/><circle cx="{x}" cy="{y}" r="12" fill="none" stroke="#fff" stroke-opacity=".4"/>'
        g += '<text x="90" y="178" fill="#fff" font-family="IBM Plex Mono, monospace" font-size="12" text-anchor="middle">NOUAKCHOTT</text>'
        g += '<text x="318" y="145" fill="#fff" font-family="IBM Plex Mono, monospace" font-size="12" text-anchor="middle">KUWAIT</text>'
        g += '<text x="285" y="78" fill="#fff" font-family="IBM Plex Mono, monospace" font-size="12" text-anchor="middle">BASRAH</text>'
        return f'<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{g}</svg>'
    if kind == "welllog":
        g = '<rect width="400" height="250" fill="#fff"/>'
        for x in (40, 150, 260, 370):
            g += f'<line x1="{x}" y1="0" x2="{x}" y2="250" stroke="#2E375E" stroke-opacity=".25"/>'
        for y in range(0, 251, 25):
            g += f'<line x1="40" y1="{y}" x2="370" y2="{y}" stroke="#2E375E" stroke-opacity=".08"/>'
        rnd = random.Random(4)
        gr, rs, nd = [], [], []
        for y in range(0, 251, 4):
            sand = 90 < y < 150 or 190 < y < 225
            gr.append((60 + (25 if sand else 70) + rnd.uniform(-10, 10), y))
            rs.append((165 + (90 if 100 < y < 140 else 25) + rnd.uniform(-8, 8), y))
            nd.append((280 + (60 if sand else 30) + rnd.uniform(-6, 6), y))
        g += '<rect x="40" y="90" width="330" height="60" fill="#E9B51A" fill-opacity=".18"/><rect x="40" y="190" width="330" height="35" fill="#E9B51A" fill-opacity=".18"/>'
        g += f'<path d="{_line(gr)}" fill="none" stroke="#00A95C" stroke-width="2"/>'
        g += f'<path d="{_line(rs)}" fill="none" stroke="#D01C1F" stroke-width="2"/>'
        g += f'<path d="{_line(nd)}" fill="none" stroke="#2E375E" stroke-width="2"/>'
        g += '<g font-family="IBM Plex Mono, monospace" font-size="11" fill="#2E375E"><text x="95" y="16" text-anchor="middle">GR</text><text x="205" y="16" text-anchor="middle">RES</text><text x="315" y="16" text-anchor="middle">NPHI</text></g>'
        return f'<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{g}</svg>'
    if kind == "seismic":
        traces = ""
        for i in range(26):
            x = 16 + i * 14.7
            d = "M%.1f,0" % x
            for yy in range(0, 251, 6):
                amp = 4 * math.sin(yy / 9 + i * .35) * (1.6 if 95 < yy + 10 * math.sin(i / 4) < 125 else .6)
                d += " L%.1f,%d" % (x + amp, yy)
            traces += f'<path d="{d}" fill="none" stroke="#2E375E" stroke-width="1" stroke-opacity=".55"/>'
        hz = '<path d="M0,112 C120,96 260,136 400,104" stroke="#448F78" stroke-width="3" fill="none"/><path d="M230,40 L290,250" stroke="#D01C1F" stroke-width="2" stroke-dasharray="6 4" fill="none"/>'
        return f'<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="250" fill="#fff"/>{traces}{hz}</svg>'
    if kind == "offshore":
        g = '<rect width="400" height="250" fill="#F3EBDD"/><rect y="120" width="400" height="130" fill="#2E375E"/>'
        for k in range(5):
            g += f'<path d="{_line([(x, 132 + k * 22 + 3 * math.sin(x / 18 + k)) for x in range(0, 401, 10)])}" stroke="#fff" stroke-opacity=".15" fill="none"/>'
        g += '<g fill="#1D2340"><rect x="250" y="80" width="90" height="16"/><rect x="258" y="96" width="8" height="40"/><rect x="324" y="96" width="8" height="40"/><rect x="290" y="40" width="6" height="40"/><rect x="262" y="62" width="40" height="18"/></g>'
        g += '<path d="M296,40 q10,-14 22,-10" stroke="#D01C1F" stroke-width="4" fill="none" stroke-linecap="round"/>'
        g += '<g fill="#448F78" fill-opacity=".8"><circle cx="120" cy="200" r="6"/><circle cx="132" cy="180" r="4"/><circle cx="118" cy="164" r="3"/><circle cx="128" cy="150" r="2"/></g>'
        g += '<text x="80" y="236" fill="#fff" font-family="IBM Plex Mono, monospace" font-size="12">CH4</text>'
        return f'<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{g}</svg>'
    # strata (default)
    layers = "".join(f'<path d="M0,{70 + i * 34} C100,{55 + i * 34} 250,{95 + i * 34} 400,{65 + i * 34} L400,250 L0,250Z" fill="{c}"/>'
                     for i, c in enumerate(["#F3EBDD", "#E6C38B", "#D6A45E", "#448F78", "#2E375E"]))
    return f'<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="250" fill="#FBF7EF"/>{layers}<circle cx="320" cy="48" r="20" fill="#E9B51A"/></svg>'


def wave(y, amp, phase, w=1440, h=200, n=3):
    pts = []
    for i in range(49):
        x = w * i / 48
        yy = y + amp * math.sin(2 * math.pi * (x / w) * n / 2 + phase) + amp * .35 * math.sin(2 * math.pi * x / w * 1.7 + phase * 2)
        pts.append((x, yy))
    return _path(pts, h)


def dunes_band(variant="sand"):
    if variant == "navy":
        bands = [("#448F78", .3, 70, 18, .4), ("#448F78", .5, 120, 14, 1.3)]
    else:
        bands = [("#2E375E", .08, 40, 16, 2.2), ("#E6C38B", 1, 80, 18, .4), ("#D6A45E", 1, 135, 14, 1.3)]
    paths = "".join(f'<path d="{wave(y, a, p)}" fill="{c}" fill-opacity="{o}"/>' for c, o, y, a, p in bands)
    return f'<svg class="dunes" viewBox="0 0 1440 200" preserveAspectRatio="none" aria-hidden="true"><g class="drift">{paths}</g></svg>'
