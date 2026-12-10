"""Builds the pottery tool card sheet (HTML) that Chromium prints to PDF.

Each card is a drawn studio tool with its ArUco marker on a taped paper label.
Markers use the js-aruco (original ArUco) 5x5 code, so the page can read them.
Units inside each SVG are 1/100 inch.
"""
import math, random, sys

MARK = 150          # marker side, 1/100 in (1.5 in)
PAD = 22            # white quiet zone around the marker

WORDS = {(0, 0): [1, 0, 0, 0, 0], (0, 1): [1, 0, 1, 1, 1], (1, 0): [0, 1, 0, 0, 1], (1, 1): [0, 1, 1, 1, 0]}


def marker_bits(mid):
    b = [(mid >> (9 - i)) & 1 for i in range(10)]
    return [WORDS[(b[2 * r], b[2 * r + 1])] for r in range(5)]


def marker(mid, x, y, size=MARK):
    c = size / 7
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" fill="#111"/>']
    for r, row in enumerate(marker_bits(mid)):
        for k, v in enumerate(row):
            if v:
                out.append(f'<rect x="{x + (k + 1) * c:.2f}" y="{y + (r + 1) * c:.2f}" width="{c + .3:.2f}" height="{c + .3:.2f}" fill="#fff"/>')
    return ''.join(out)


def tape(x, y, w, h, rot, seed):
    rnd = random.Random(seed)
    # torn ends: zigzag on the short sides
    pts = []
    n = 6
    for i in range(n + 1):
        pts.append((x + rnd.uniform(-3, 3), y + h * i / n))
    for i in range(n + 1):
        pts.append((x + w + rnd.uniform(-3, 3), y + h * (n - i) / n))
    d = 'M' + ' L'.join(f'{a:.1f},{b:.1f}' for a, b in pts) + 'Z'
    cx, cy = x + w / 2, y + h / 2
    return (f'<path d="{d}" fill="#e9dcb8" fill-opacity=".82" stroke="#cdbb90" stroke-width=".6" '
            f'transform="rotate({rot} {cx} {cy})" filter="url(#paper)"/>')


def label(mid, cx, cy, ko, en, rot=0, seed=1, tapes=True, note=''):
    """White paper label, marker on top, handwriting below, held by two strips of tape."""
    w = MARK + 2 * PAD
    h = MARK + 2 * PAD + 44
    x, y = cx - w / 2, cy - h / 2
    g = [f'<g transform="rotate({rot} {cx} {cy})">',
         f'<rect x="{x + 2}" y="{y + 3}" width="{w}" height="{h}" fill="#000" opacity=".12" rx="2"/>',
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#fffdf8" rx="2"/>',
         marker(mid, x + PAD, y + PAD),
         f'<text x="{cx}" y="{y + MARK + 2 * PAD + 20}" class="hand" text-anchor="middle" font-size="24">{ko}</text>',
         f'<text x="{cx}" y="{y + MARK + 2 * PAD + 36}" class="en" text-anchor="middle" font-size="10">{en} · ID {mid}</text>']
    if note:
        g.append(f'<text x="{x + w - 8}" y="{y + 14}" class="hand" text-anchor="end" font-size="15" fill="#8a3b2a">{note}</text>')
    if tapes:
        g.append(tape(x - 20, y - 10, 62, 22, -32, seed))
        g.append(tape(x + w - 42, y - 10, 62, 22, 32, seed + 7))
    g.append('</g>')
    return ''.join(g)


DEFS = '''
<defs>
  <filter id="paper" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .18 0" result="a"/>
    <feComposite in="a" in2="SourceGraphic" operator="in" result="g"/>
    <feBlend in="SourceGraphic" in2="g" mode="multiply"/>
  </filter>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".035 .6" numOctaves="3" seed="8" result="n"/>
    <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .35 0" result="a"/>
    <feComposite in="a" in2="SourceGraphic" operator="in" result="g"/>
    <feBlend in="SourceGraphic" in2="g" mode="multiply"/>
  </filter>
  <filter id="clay" x="-5%" y="-5%" width="110%" height="110%">
    <feTurbulence type="fractalNoise" baseFrequency=".08" numOctaves="4" seed="11" result="n"/>
    <feDiffuseLighting in="n" lighting-color="#fff" surfaceScale="1.6" result="l"><feDistantLight azimuth="235" elevation="55"/></feDiffuseLighting>
    <feComposite in="l" in2="SourceGraphic" operator="in" result="lit"/>
    <feBlend in="SourceGraphic" in2="lit" mode="multiply"/>
  </filter>
  <filter id="shadow" x="-10%" y="-10%" width="120%" height="125%">
    <feDropShadow dx="0" dy="3" stdDeviation="4" flood-opacity=".22"/>
  </filter>
  <radialGradient id="clayG" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#d9cbb8"/><stop offset=".7" stop-color="#b5a38c"/><stop offset="1" stop-color="#8f7c66"/></radialGradient>
  <radialGradient id="metalG" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#eceae6"/><stop offset=".55" stop-color="#b6b2ac"/><stop offset="1" stop-color="#7f7a74"/></radialGradient>
  <linearGradient id="woodG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d8b07a"/><stop offset="1" stop-color="#b3824f"/></linearGradient>
  <linearGradient id="woodDark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a7774a"/><stop offset="1" stop-color="#7d5532"/></linearGradient>
  <linearGradient id="bucketG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d9d6cf"/><stop offset=".35" stop-color="#fbfaf7"/><stop offset=".8" stop-color="#e9e6df"/><stop offset="1" stop-color="#c9c5bd"/></linearGradient>
  <linearGradient id="skinG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efc8a8"/><stop offset="1" stop-color="#dca582"/></linearGradient>
  <linearGradient id="spongeG" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f3d77a"/><stop offset="1" stop-color="#dcae3f"/></linearGradient>
  <linearGradient id="brickG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c8735a"/><stop offset="1" stop-color="#a65540"/></linearGradient>
  <linearGradient id="doorG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#55595c"/><stop offset=".5" stop-color="#787d81"/><stop offset="1" stop-color="#4b4f52"/></linearGradient>
  <pattern id="canvasP" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#e6dcc8"/><path d="M0 1.5h6M0 4.5h6" stroke="#d6c9b0" stroke-width="1.2"/><path d="M1.5 0v6M4.5 0v6" stroke="#ddd1ba" stroke-width="1"/></pattern>
</defs>'''


def svg(w, h, body, extra=''):
    return (f'<svg class="card" {extra} width="{w / 100}in" height="{h / 100}in" viewBox="0 0 {w} {h}" '
            f'xmlns="http://www.w3.org/2000/svg">{DEFS}{body}</svg>')


def wood_lines(x, y, w, h, seed, n=9, color='#8f6237'):
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        yy = y + h * (i + .5) / n + rnd.uniform(-4, 4)
        a, b = rnd.uniform(2, 6), rnd.uniform(.006, .015)
        d = 'M' + ' L'.join(f'{x + t:.1f},{yy + a * math.sin(t * b + i):.1f}' for t in range(0, int(w) + 1, 8))
        out.append(f'<path d="{d}" stroke="{color}" stroke-width=".9" fill="none" opacity=".45"/>')
    return ''.join(out)


# ---------------------------------------------------------------- cards
def wheel_base():
    W = H = 740
    cx = cy = 370
    b = [f'<circle cx="{cx}" cy="{cy}" r="365" fill="#ddd6cb" stroke="#a79e92" stroke-width="2"/>',
         f'<circle cx="{cx}" cy="{cy}" r="330" fill="#cfc7bb"/>',
         f'<circle cx="{cx}" cy="{cy}" r="300" fill="#7c766f"/>',
         f'<circle cx="{cx}" cy="{cy}" r="286" fill="url(#metalG)"/>']
    for r in (80, 150, 220):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#8d8881" stroke-width="1.6"/>')
    # dried slip splashes on the pan
    rnd = random.Random(4)
    for i in range(26):
        a = rnd.uniform(0, 6.28); r = rnd.uniform(302, 352)
        b.append(f'<ellipse cx="{cx + r * math.cos(a):.1f}" cy="{cy + r * math.sin(a):.1f}" rx="{rnd.uniform(4, 15):.1f}" ry="{rnd.uniform(3, 8):.1f}" '
                 f'transform="rotate({math.degrees(a) + 90:.0f} {cx + r * math.cos(a):.1f} {cy + r * math.sin(a):.1f})" fill="#a8927a" opacity=".55"/>')
    b.append(f'<path d="M{cx - 18} {cy}h36M{cx} {cy - 18}v36" stroke="#55514c" stroke-width="2"/>')
    b.append(f'<text x="{cx}" y="{cy - 40}" class="hand" text-anchor="middle" font-size="26" fill="#3e3a35">흙은 여기에</text>')
    b.append(f'<text x="{cx}" y="{cy - 22}" class="en" text-anchor="middle" font-size="11" fill="#3e3a35">place clay here</text>')
    b.append(f'<text x="{cx + 230}" y="{cy - 258}" class="hand" font-size="24" fill="#5b4a3a" transform="rotate(28 {cx + 230} {cy - 258})">물레 3번</text>')
    b.append(label(10, cx, cy + 160, '물레판', 'Wheel base', rot=0, seed=3))
    return svg(W, H, ''.join(b), 'style="filter:drop-shadow(0 2px 3px rgba(0,0,0,.15))"')


def clay_card():
    W, H = 350, 330
    d = 'M40 210 C20 130 70 50 170 42 C270 34 345 95 338 185 C332 268 262 312 180 314 C95 316 52 280 40 210Z'
    b = [f'<path d="{d}" fill="url(#clayG)" filter="url(#clay)"/>',
         f'<path d="{d}" fill="none" stroke="#7c6a56" stroke-width="1.5"/>']
    # wire-cut striations across the top of the block
    for i in range(7):
        y = 70 + i * 9
        b.append(f'<path d="M{80 + i * 3} {y} C150 {y - 10} 240 {y - 6} {300 - i * 6} {y + 6}" stroke="#8d7a64" stroke-width="1" fill="none" opacity=".55"/>')
    b.append('<ellipse cx="292" cy="250" rx="20" ry="14" fill="none" stroke="#8d7a64" stroke-width="1" opacity=".6"/>')
    b.append('<ellipse cx="292" cy="250" rx="12" ry="8" fill="none" stroke="#8d7a64" stroke-width="1" opacity=".5"/>')
    b.append(label(11, 180, 188, '백자토 1kg', 'Clay', rot=-4, seed=11))
    return svg(W, H, ''.join(b))


def dial_card():
    W = H = 360
    c = 180
    b = [f'<circle cx="{c}" cy="{c}" r="172" fill="#2c2a28"/>',
         f'<circle cx="{c}" cy="{c}" r="160" fill="url(#metalG)"/>']
    for i in range(11):
        a = math.radians(-225 + i * 27)
        x1, y1 = c + 148 * math.cos(a), c + 148 * math.sin(a)
        x2, y2 = c + 134 * math.cos(a), c + 134 * math.sin(a)
        b.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#2c2a28" stroke-width="3"/>')
        tx, ty = c + 120 * math.cos(a), c + 120 * math.sin(a) + 5
        if i % 2 == 0:
            b.append(f'<text x="{tx:.1f}" y="{ty:.1f}" class="en" text-anchor="middle" font-size="13" font-weight="700" fill="#2c2a28">{i}</text>')
    b.append(f'<path d="M{c} 8 l10 18 h-20z" fill="#c0392b"/>')
    b.append(label(12, c, c + 8, '속도', 'Wheel · turn it', rot=0, seed=21, tapes=False))
    return svg(W, H, ''.join(b))


def hand_path(flip):
    # one open hand, palm toward you, fingers up: palm + four fingers + thumb
    parts = ['<rect x="30" y="150" width="150" height="150" rx="58"/>']
    for i, (x, h) in enumerate([(32, 150), (70, 175), (108, 168), (146, 135)]):
        parts.append(f'<rect x="{x}" y="{300 - 150 - h + 40}" width="36" height="{h}" rx="18"/>')
    parts.append('<rect x="160" y="170" width="38" height="120" rx="19" transform="rotate(-38 178 250)"/>')
    parts.append('<rect x="55" y="270" width="110" height="80" rx="20"/>')
    t = 'translate(230 0) scale(-1 1)' if flip else ''
    return f'<g transform="{t}" fill="url(#skinG)">{"".join(parts)}</g>'


def hands_card():
    W, H = 450, 370
    b = [f'<g transform="translate(0 10)">{hand_path(False)}</g>',
         f'<g transform="translate(220 10)">{hand_path(True)}</g>']
    rnd = random.Random(5)
    for i in range(16):   # clay slip on the fingers
        x, y = rnd.choice([rnd.uniform(40, 190), rnd.uniform(260, 410)]), rnd.uniform(40, 200)
        b.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(6, 22):.0f}" ry="{rnd.uniform(4, 10):.0f}" fill="#9a7d62" opacity=".38"/>')
    b.append(label(13, 225, 250, '손', 'Hands · bring closer', rot=0, seed=31))
    return svg(W, H, ''.join(b))


def sponge_card():
    W, H = 330, 300
    d = 'M24 60 C20 30 50 18 90 20 L250 16 C292 16 312 36 310 70 L306 240 C304 270 284 284 250 284 L80 288 C44 288 22 270 22 236Z'
    b = [f'<path d="{d}" fill="url(#spongeG)"/>']
    rnd = random.Random(9)
    for i in range(140):
        x, y = rnd.uniform(36, 296), rnd.uniform(30, 276)
        b.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rnd.uniform(1.5, 5):.1f}" ry="{rnd.uniform(1, 3.5):.1f}" fill="#b98a22" opacity=".55"/>')
    b.append(f'<path d="{d}" fill="none" stroke="#b88a2a" stroke-width="1.5"/>')
    b.append(label(19, 165, 152, '스펀지', 'Sponge · press', rot=3, seed=41))
    return svg(W, H, ''.join(b))


def rib_card():
    W, H = 370, 300
    d = 'M30 150 C30 60 110 18 200 22 C300 26 362 80 360 150 C358 222 300 280 200 280 C150 280 140 240 110 232 C70 222 30 214 30 150Z'
    b = [f'<path d="{d}" fill="url(#woodG)"/>',
         f'<clipPath id="ribclip"><path d="{d}"/></clipPath>',
         f'<g clip-path="url(#ribclip)">{wood_lines(20, 20, 360, 270, 14, 14)}</g>',
         f'<path d="{d}" fill="none" stroke="#8a5f36" stroke-width="2"/>',
         '<path d="M48 120 C60 200 90 214 112 222" stroke="#9a7d62" stroke-width="9" fill="none" opacity=".35" stroke-linecap="round"/>']
    b.append(label(14, 220, 150, '나무 리브', 'Rib · tilt', rot=-6, seed=51))
    return svg(W, H, ''.join(b))


def board(w, h):
    return (f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="10" fill="url(#canvasP)" stroke="#bfae8e" stroke-width="1.5"/>')


def wire_card():
    W, H = 620, 300
    b = [board(W, H)]
    for x in (40, 520):
        b.append(f'<rect x="{x}" y="118" width="60" height="64" rx="20" fill="url(#woodDark)"/>')
        b.append(f'<g clip-path="none">{wood_lines(x, 118, 60, 64, x, 4, "#5c3d22")}</g>')
    b.append('<path d="M100 150 C200 110 420 190 520 150" stroke="#6f6f6f" stroke-width="2.4" fill="none"/>')
    b.append('<path d="M100 150 C200 110 420 190 520 150" stroke="#d9d9d9" stroke-width=".8" fill="none"/>')
    b.append(label(20, 310, 152, '철사', 'Wire · cut it off', rot=2, seed=61))
    return svg(W, H, ''.join(b))


def trim_card():
    W, H = 620, 300
    b = [board(W, H),
         '<rect x="150" y="128" width="320" height="46" rx="16" fill="url(#woodG)"/>',
         wood_lines(150, 128, 320, 46, 71, 4),
         '<rect x="128" y="132" width="26" height="38" rx="5" fill="#9b9b9b"/><rect x="466" y="132" width="26" height="38" rx="5" fill="#9b9b9b"/>',
         '<path d="M130 151 C90 150 50 112 60 92 C72 70 108 96 128 140" stroke="#4d4d4d" stroke-width="7" fill="none" stroke-linejoin="round"/>',
         '<path d="M490 151 C530 150 576 170 572 200 C566 226 520 214 492 162" stroke="#4d4d4d" stroke-width="7" fill="none" stroke-linejoin="round"/>']
    b.append(label(21, 310, 150, '굽칼', 'Trimming tool · spin', rot=-2, seed=71))
    return svg(W, H, ''.join(b))


def stamp_card():
    W, H = 520, 330
    b = [board(W, H),
         # carved stone seal, side view
         '<linearGradient id="stoneG" x1="0" x2="1"><stop offset="0" stop-color="#6f8479"/><stop offset=".45" stop-color="#a9bcb2"/><stop offset="1" stop-color="#62766c"/></linearGradient>',
         '<rect x="40" y="150" width="88" height="130" rx="4" fill="url(#stoneG)"/>',
         '<path d="M40 152 C40 110 60 92 84 92 C108 92 128 110 128 152Z" fill="url(#stoneG)"/>',
         '<path d="M58 140 C64 118 104 118 110 140" stroke="#556a60" stroke-width="3" fill="none"/>',
         '<path d="M70 122 C76 108 92 108 98 122" stroke="#556a60" stroke-width="2.5" fill="none"/>',
         '<path d="M52 180 L60 270 M112 176 L106 262" stroke="#ffffff" stroke-width="1.5" opacity=".35"/>',
         '<rect x="40" y="272" width="88" height="10" fill="#a63a2b"/>']
    b.append(label(22, 325, 166, '낙관', 'Name stamp · press', rot=0, seed=81))
    # small impression in the corner of the board, like a test stamp
    b.append('<g transform="translate(150 230) rotate(-6)"><rect width="70" height="70" rx="4" fill="#b8392b"/>'
             '<text x="35" y="33" text-anchor="middle" class="seal" font-size="26" fill="#f6e9dc">혜</text>'
             '<text x="35" y="61" text-anchor="middle" class="seal" font-size="26" fill="#f6e9dc">정</text></g>')
    return svg(W, H, ''.join(b))


def bucket(mid, ko, en, glaze, drip_rnd):
    W, H = 290, 390
    b = ['<path d="M40 70 L250 70 L232 370 C230 380 220 384 210 384 L80 384 C70 384 60 380 58 370Z" fill="url(#bucketG)" stroke="#a9a59d" stroke-width="1.5"/>',
         '<rect x="28" y="56" width="234" height="26" rx="8" fill="#f2f0ec" stroke="#a9a59d" stroke-width="1.5"/>',
         '<path d="M40 70 C40 0 250 0 250 70" stroke="#8b8780" stroke-width="5" fill="none"/>']
    rnd = random.Random(drip_rnd)
    xs = sorted(rnd.uniform(48, 240) for _ in range(5))
    for x in xs:   # glaze dripped down from the rim
        L = rnd.uniform(40, 140); wd = rnd.uniform(9, 20)
        b.append(f'<path d="M{x - wd / 2:.0f} 80 L{x - wd / 3:.0f} {80 + L:.0f} C{x - wd / 3:.0f} {92 + L:.0f} {x + wd / 3:.0f} {92 + L:.0f} {x + wd / 3:.0f} {80 + L:.0f} L{x + wd / 2:.0f} 80Z" fill="{glaze}" opacity=".9"/>')
    b.append(f'<rect x="28" y="56" width="234" height="12" rx="6" fill="{glaze}" opacity=".85"/>')
    b.append(label(mid, 145, 262, ko, en, rot=rnd.uniform(-3, 3), seed=mid * 3))
    return svg(W, H, ''.join(b))


def shelf_card():
    W, H = 520, 340
    b = ['<rect x="10" y="30" width="500" height="290" rx="6" fill="#efe6d6" stroke="#c9b99c" stroke-width="1.5"/>',
         '<rect x="10" y="296" width="500" height="22" fill="url(#woodG)"/>', wood_lines(10, 296, 500, 22, 91, 2),
         '<rect x="10" y="30" width="500" height="18" fill="url(#woodG)"/>']
    pots = [(60, 'M0 0 h46 l-6 70 h-34z', '#8fbfa6'), (414, 'M0 70 C-6 40 4 14 18 0 h12 C44 14 54 40 48 70z', '#3d2116'),
            (468, 'M0 0 h30 l-4 44 h-22z', '#efebe3')]
    for x, d, col in pots:
        b.append(f'<path d="{d}" transform="translate({x} {296 - (70 if "70" in d else 44)})" fill="{col}" stroke="#00000022"/>')
    b.append(label(23, 260, 176, '내 선반', 'Shelf · look back', rot=0, seed=93))
    return svg(W, H, ''.join(b))


def kiln_card():
    W, H = 600, 560
    b = ['<path d="M20 540 L20 170 C20 70 140 20 300 20 C460 20 580 70 580 170 L580 540Z" fill="url(#brickG)" stroke="#7d3a28" stroke-width="2"/>']
    for r in range(18):   # brick courses
        y = 70 + r * 26
        b.append(f'<line x1="20" y1="{y}" x2="580" y2="{y}" stroke="#7f3c2b" stroke-width="1.4" opacity=".6"/>')
        off = 0 if r % 2 else 40
        for x in range(20 + off, 580, 80):
            b.append(f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y + 26}" stroke="#7f3c2b" stroke-width="1.2" opacity=".5"/>')
    b.append('<rect x="120" y="120" width="360" height="400" rx="14" fill="url(#doorG)" stroke="#2f3133" stroke-width="3"/>')
    for y in (170, 470):
        b.append(f'<rect x="452" y="{y - 14}" width="18" height="60" rx="6" fill="#2f3133"/>')
    b.append('<circle cx="300" cy="150" r="13" fill="#1f1f1f" stroke="#999" stroke-width="3"/>')
    b.append('<circle cx="300" cy="150" r="6" fill="#ff8a3d"/>')
    b.append('<g transform="translate(500 70)"><circle r="30" fill="#f2efe8" stroke="#333" stroke-width="3"/>'
             '<path d="M0 0 L18 -12" stroke="#c0392b" stroke-width="3"/><text y="20" text-anchor="middle" class="en" font-size="9">1250°C</text></g>')
    b.append(label(18, 300, 330, '가마 1호', 'Kiln · cover the pot', rot=0, seed=101))
    return svg(W, H, ''.join(b))


def page(title, sub, cards, note=''):
    return (f'<section class="page"><header><div><h1>{title}</h1><p>{sub}</p></div><div class="hand big">{note}</div></header>'
            f'<div class="cards">{"".join(cards)}</div>'
            '<footer>Print at 100% (actual size). Cut around each tool. Keep the white label and the black square flat and uncovered.</footer></section>')


PAGES = [
    page('Wheel base', 'Lay it flat in front of the webcam. Every tool works over this wheel.', [wheel_base()], '실기실, 오전 9시'),
    page('Morning · Throwing', 'Drop the clay, kick the wheel with the speed dial, and pull the walls up with your hands.', [clay_card(), dial_card(), hands_card()], '물레 차기'),
    page('Morning · Finishing on the wheel', 'Press the floor with the sponge, shape the rim with the rib, then cut the pot off with the wire.', [sponge_card(), rib_card(), wire_card()], '모양 잡기'),
    page('Afternoon · Leather hard', 'Trim the foot, then sign it with your stamp.', [trim_card(), stamp_card()], '굽 깎기'),
    page('A week later · Glazing', 'Hold a bucket over the pot to pour.', [bucket(15, '청자유', 'Celadon glaze', '#8fbfa6', 1), bucket(16, '백자유', 'Snow white glaze', '#efebe3', 2), bucket(17, '천목유', 'Tenmoku glaze', '#4a2a1c', 3)], '시유'),
    page('Night · Firing, and after', 'Cover the pot with the kiln. Next morning, look back at your shelf.', [kiln_card(), shelf_card()], '가마 굽기'),
]

HTML = f'''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="../node_modules/@fontsource/nanum-pen-script/400.css">
<link rel="stylesheet" href="../node_modules/@fontsource/gowun-batang/700.css">
<style>
@page {{ size: letter; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
body {{ font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; color: #2b2420; -webkit-print-color-adjust: exact; print-color-adjust: exact }}
.page {{ width: 8.5in; height: 11in; padding: .45in .5in .4in; display: flex; flex-direction: column; page-break-after: always; background: #fbf8f2 }}
header {{ display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 1px solid #d8cdbd; padding-bottom: .12in }}
h1 {{ font-size: 17pt; font-weight: 600 }}
header p {{ font-size: 9.5pt; color: #7a6c60; margin-top: 3px }}
.hand {{ font-family: "Nanum Pen Script", cursive; fill: #2b2420 }}
.big {{ font-size: 24pt; color: #8a5a3a }}
.en {{ font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; fill: #6b5f55; letter-spacing: .3px }}
.seal {{ font-family: "Gowun Batang", serif; font-weight: 700 }}
.cards {{ flex: 1; display: flex; flex-wrap: wrap; align-content: center; justify-content: center; gap: .3in .25in }}
footer {{ font-size: 8pt; color: #9b8e82; text-align: center }}
</style></head><body>{"".join(PAGES)}</body></html>'''

open(sys.argv[1] if len(sys.argv) > 1 else 'cards.html', 'w').write(HTML)
print('ok')
