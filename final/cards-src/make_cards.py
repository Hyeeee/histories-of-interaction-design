"""Builds the pottery tool card sheet (HTML) that Chromium prints to PDF.

Each card is a drawn studio tool with its ArUco marker on a taped paper label.
Markers use the js-aruco (original ArUco) 5x5 code, so the page can read them.
Units inside each SVG are 1/100 inch.
"""
import math, random, sys

MARK = 150          # marker side, 1/100 in (1.5 in)
PAD = 30            # white quiet zone around the marker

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


def label(mid, cx, cy, title, how, ink='#2b2420', sub='#6b5f55', title_above=False):
    """Marker on a white square printed on the tool. The name is printed on the tool itself."""
    w = MARK + 2 * PAD
    x, y = cx - w / 2, cy - w / 2
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{w}" fill="#ffffff" rx="10"/>', marker(mid, x + PAD, y + PAD)]
    if title_above:
        out.append(f'<text x="{cx}" y="{y - 12}" class="name" text-anchor="middle" font-size="15" style="fill:{ink}">{title}</text>')
        out.append(f'<text x="{cx}" y="{y + w + 18}" class="en" text-anchor="middle" font-size="9.5" style="fill:{sub}">{how} · ID {mid}</text>')
    else:
        out.append(f'<text x="{cx}" y="{y + w + 19}" class="name" text-anchor="middle" font-size="15" style="fill:{ink}">{title}</text>')
        out.append(f'<text x="{cx}" y="{y + w + 33}" class="en" text-anchor="middle" font-size="9.5" style="fill:{sub}">{how} · ID {mid}</text>')
    return ''.join(out)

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
    b.append(label(10, cx, cy - 10, 'Wheel base', 'lay it flat'))
    return svg(W, H, ''.join(b), 'style="filter:drop-shadow(0 2px 3px rgba(0,0,0,.15))"')


def clay_card():
    W, H = 350, 340
    cx, cy, rx, ry = 175, 170, 168, 162
    rnd = random.Random(12)
    pts = []
    for k in range(36):
        a = k / 36 * math.tau
        f = 1 + .035 * math.sin(3 * a + 1) + .025 * math.sin(5 * a) + rnd.uniform(-.008, .008)
        pts.append((cx + rx * f * math.cos(a), cy + ry * f * math.sin(a)))
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z'
    b = [f'<path d="{d}" fill="url(#clayG)" filter="url(#clay)" stroke="#7c6a56" stroke-width="1.5" stroke-linejoin="round"/>']
    for i in range(5):   # wire-cut striations near the top
        y = 26 + i * 8
        b.append(f'<path d="M{110 - i * 8} {y} C150 {y - 8} 210 {y - 6} {240 + i * 8} {y + 4}" stroke="#8d7a64" stroke-width="1" fill="none" opacity=".5"/>')
    b.append(label(11, cx, cy - 20, 'Clay', 'show it'))
    return svg(W, H, ''.join(b))

def dial_card():
    W = H = 350
    c = 175
    b = [f'<circle cx="{c}" cy="{c}" r="172" fill="#2c2a28"/>',
         f'<circle cx="{c}" cy="{c}" r="160" fill="url(#metalG)"/>']
    for i in range(21):   # ticks around the rim, outside the white square
        a = math.radians(-90 + i * 360 / 21)
        r1, r2 = (156, 140) if i % 2 == 0 else (156, 148)
        b.append(f'<line x1="{c + r1 * math.cos(a):.1f}" y1="{c + r1 * math.sin(a):.1f}" x2="{c + r2 * math.cos(a):.1f}" y2="{c + r2 * math.sin(a):.1f}" stroke="#2c2a28" stroke-width="2.5"/>')
    b.append(f'<path d="M{c} 6 l10 16 h-20z" fill="#c0392b"/>')
    b.append(label(12, c, c + 4, 'Wheel', 'turn it once', title_above=True))
    return svg(W, H, ''.join(b))

def hand_path(flip):
    return ''

def hands_card():
    """One open hand, palm toward you. The marker sits on the palm."""
    W, H = 420, 600
    skin = 'url(#skinG)'
    crease = 'stroke="#b9805f" stroke-width="1.4" fill="none" opacity=".5"'
    b = ['<g transform="translate(64 0)">']
    # fingers: (x, width, top, tilt) fanned slightly from their base
    for x, w, top, tilt in [(58, 54, 96, -7), (116, 56, 52, -2), (176, 54, 70, 3), (232, 50, 130, 9)]:
        cx = x + w / 2
        b.append(f'<g transform="rotate({tilt} {cx} 300)"><rect x="{x}" y="{top}" width="{w}" height="{330 - top}" rx="{w / 2}" fill="{skin}"/>')
        for k in (0.36, 0.64):
            yy = top + (300 - top) * k
            b.append(f'<path d="M{x + 13} {yy:.0f} q{w / 2 - 13} 5 {w - 26} 0" {crease}/>')
        b.append('</g>')
    # thumb: grows from the lower left of the palm and points up and out
    b.append(f'<g transform="rotate(-38 70 500)"><rect x="40" y="300" width="60" height="210" rx="30" fill="{skin}"/>'
             f'<path d="M54 380 q16 6 32 0" {crease}/></g>')
    # palm and wrist
    b.append(f'<path d="M48 300 C48 270 66 258 98 256 C150 252 210 252 252 258 C282 262 294 280 294 306 L294 468 '
             f'C294 516 268 540 244 548 L240 598 L104 598 L100 548 C72 538 48 512 48 468Z" fill="{skin}"/>')
    b.append(f'<path d="M72 524 C124 540 208 542 268 514" {crease}/>')
    b.append(label(13, 171, 384, 'Hands', 'bring it closer'))
    b.append('</g>')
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
    b.append(label(19, 166, 134, 'Sponge', 'press the floor'))
    return svg(W, H, ''.join(b))


def rib_card():
    W, H = 470, 340
    d = 'M24 170 C24 62 120 12 232 16 C356 20 450 84 446 172 C442 262 368 326 240 326 C176 326 160 280 122 270 C72 258 24 250 24 170Z'
    b = [f'<path d="{d}" fill="url(#woodG)"/>',
         f'<clipPath id="ribclip"><path d="{d}"/></clipPath>',
         f'<g clip-path="url(#ribclip)">{wood_lines(20, 16, 430, 310, 14, 16)}</g>',
         f'<path d="{d}" fill="none" stroke="#8a5f36" stroke-width="2"/>']
    b.append(label(14, 262, 150, 'Rib', 'tilt it'))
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
    b.append(label(20, 310, 134, 'Wire', 'cut the pot off'))
    return svg(W, H, ''.join(b))


def trim_card():
    W, H = 620, 300
    b = [board(W, H),
         '<rect x="150" y="128" width="320" height="46" rx="16" fill="url(#woodG)"/>',
         wood_lines(150, 128, 320, 46, 71, 4),
         '<rect x="128" y="132" width="26" height="38" rx="5" fill="#9b9b9b"/><rect x="466" y="132" width="26" height="38" rx="5" fill="#9b9b9b"/>',
         '<path d="M130 151 C90 150 50 112 60 92 C72 70 108 96 128 140" stroke="#4d4d4d" stroke-width="7" fill="none" stroke-linejoin="round"/>',
         '<path d="M490 151 C530 150 576 170 572 200 C566 226 520 214 492 162" stroke="#4d4d4d" stroke-width="7" fill="none" stroke-linejoin="round"/>']
    b.append(label(21, 310, 134, 'Trimming tool', 'trim the foot'))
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
    b.append(label(22, 330, 146, 'Name stamp', 'sign the bottom'))
    # small impression in the corner of the board, like a test stamp
    b.append('<g transform="translate(150 230) rotate(-6)"><rect width="70" height="70" rx="4" fill="#b8392b"/>'
             '<text x="35" y="33" text-anchor="middle" class="seal" font-size="26" fill="#f6e9dc">M</text>'
             '<text x="35" y="61" text-anchor="middle" class="seal" font-size="26" fill="#f6e9dc">C</text></g>')
    return svg(W, H, ''.join(b))


def bucket(mid, title, how, glaze, drip_rnd, ink='#2b2420'):
    W, H = 300, 400
    b = ['<path d="M28 72 L272 72 L258 380 C257 390 248 394 238 394 L62 394 C52 394 43 390 42 380Z" fill="url(#bucketG)" stroke="#a9a59d" stroke-width="1.5"/>',
         '<rect x="16" y="58" width="268" height="26" rx="8" fill="#f2f0ec" stroke="#a9a59d" stroke-width="1.5"/>',
         '<path d="M30 72 C30 -2 270 -2 270 72" stroke="#8b8780" stroke-width="5" fill="none"/>']
    rnd = random.Random(drip_rnd)
    for x in sorted(rnd.uniform(40, 262) for _ in range(5)):   # glaze dripped down from the rim, above the square
        L = rnd.uniform(14, 34); wd = rnd.uniform(9, 18)
        b.append(f'<path d="M{x - wd / 2:.0f} 82 L{x - wd / 3:.0f} {82 + L:.0f} C{x - wd / 3:.0f} {92 + L:.0f} {x + wd / 3:.0f} {92 + L:.0f} {x + wd / 3:.0f} {82 + L:.0f} L{x + wd / 2:.0f} 82Z" fill="{glaze}" opacity=".9"/>')
    b.append(f'<rect x="16" y="58" width="268" height="12" rx="6" fill="{glaze}" opacity=".85"/>')
    b.append(label(mid, 150, 228, title, how, ink=ink))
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
    b.append(label(23, 260, 152, 'Shelf', 'look back'))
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
    b.append(label(18, 300, 300, 'Kiln', 'load and fire', ink='#f4efe8', sub='#d6d2cc'))
    return svg(W, H, ''.join(b))


def page(title, sub, cards, note=''):
    return (f'<section class="page"><header><div><h1>{title}</h1><p>{sub}</p></div></header>'
            f'<div class="cards">{"".join(cards)}</div>'
            '<footer>Print at 100% (actual size). Cut around each tool. Keep the white label and the black square flat and uncovered.</footer></section>')


PAGES = [
    page('Wheel base', 'Lay it flat in front of the webcam. Once the clay is on it, the wheel spins by itself.', [wheel_base()], 'the studio, 9 am'),
    page('Morning · Throwing', 'Drop the clay on the wheel base and the wheel starts by itself. Shape the rim with the rib.', [clay_card(), rib_card()], 'on the wheel'),
    page('Morning · Throwing', 'Pull the walls up with your hands, and press the floor down with the sponge.', [hands_card(), sponge_card()], 'wet hands'),
    page('Morning into afternoon', 'Cut the pot off the wheel with the wire. Once it is leather hard, it goes upside down on the wheel to trim the foot.', [wire_card(), trim_card()], 'trimming day'),
    page('Afternoon · and the morning after', 'Stamp your name on the bottom while it is upside down. After the kiln opens, look back at your shelf.', [stamp_card(), shelf_card()], 'my things'),
    page('A week later · Glazing', 'Hold a bucket over the pot to pour.', [bucket(15, 'Celadon', 'pour it', '#8fbfa6', 1), bucket(16, 'Snow white', 'pour it', '#efebe3', 2), bucket(17, 'Tenmoku', 'pour it', '#4a2a1c', 3)], 'glazing'),
    page('Night · Firing', 'Hold up the kiln to carry the pot in and close the door. Keep it up until the firing is done.', [kiln_card()], 'firing night'),
]

HTML = f'''<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="../node_modules/@fontsource/caveat/500.css">
<link rel="stylesheet" href="../node_modules/@fontsource/gowun-batang/700.css">
<style>
@page {{ size: letter; margin: 0 }}
* {{ box-sizing: border-box; margin: 0; padding: 0 }}
body {{ font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; color: #2b2420; -webkit-print-color-adjust: exact; print-color-adjust: exact }}
.page {{ width: 8.5in; height: 11in; padding: .45in .5in .4in; display: flex; flex-direction: column; page-break-after: always; background: #fbf8f2 }}
header {{ display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 1px solid #d8cdbd; padding-bottom: .12in }}
h1 {{ font-size: 17pt; font-weight: 600 }}
header p {{ font-size: 9.5pt; color: #7a6c60; margin-top: 3px }}
.hand {{ font-family: "Caveat", cursive; fill: #2b2420 }}
.name {{ font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; font-weight: 600; fill: #2b2420 }}
.big {{ font-size: 22pt; color: #8a5a3a; font-family: "Caveat", cursive }}
.en {{ font-family: "Helvetica Neue", Helvetica, Arial, sans-serif; fill: #6b5f55; letter-spacing: .3px }}
.seal {{ font-family: Georgia, serif; font-weight: 700 }}
.cards {{ flex: 1; display: flex; flex-wrap: wrap; align-content: center; justify-content: center; gap: .3in .25in }}
footer {{ font-size: 8pt; color: #9b8e82; text-align: center }}
</style></head><body>{"".join(PAGES)}</body></html>'''

open(sys.argv[1] if len(sys.argv) > 1 else 'cards.html', 'w').write(HTML)
print('ok')
