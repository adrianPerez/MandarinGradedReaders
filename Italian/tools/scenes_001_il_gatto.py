"""SVG scenes for Italian 001 Il gatto e il pesce. Character kit: Ligurian harbour, orange cat, blue fish.
Pictures carry the meaning: arrow = ecco, red X = no, size contrast = piccolo / grande.

Usage: python tools/scenes_001_il_gatto.py stories/001_il_gatto
"""
import sys, pathlib, math

W, H = 800, 600
RED, GOLD = "#C2503A", "#E5A93C"
C = dict(sky1="#F7E9CC", sky2="#F1D6A8", sea="#4E97BB", sea2="#3B7FA3", foam="#E8F4F7",
         wood="#9A6B42", wood2="#7A5131", cat="#E8964A", cat2="#C8732F", catb="#F8DDB6",
         fish="#4F8FB8", fish2="#2F6B90", fishb="#CFE6EF", ink="#2B2A27", pink="#E88A8A")
HOUSES = ["#E6B85C", "#D9734E", "#E9D7A8", "#C9806A", "#F0C27A", "#B8C9A1", "#E39A6B", "#D7C08E"]


def svg(body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><defs>'
            f'<linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["sky1"]}"/><stop offset="1" stop-color="{C["sky2"]}"/></linearGradient>'
            f'<linearGradient id="se" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C["sea"]}"/><stop offset="1" stop-color="{C["sea2"]}"/></linearGradient>'
            f'</defs>{body}</svg>')


def harbour(pier=True):
    o = f'<rect width="{W}" height="{H}" fill="url(#sk)"/><circle cx="660" cy="90" r="46" fill="#F7DE9E"/>'
    # hillside + village (pastel Ligurian houses)
    o += f'<path d="M0 250 Q200 150 420 200 T800 170 V330 H0 Z" fill="#9DB58A"/>'
    x = 10
    for i in range(12):
        w = 56 + (i * 23) % 30
        h = 70 + (i * 37) % 60
        base = 318 - (i % 3) * 6
        col = HOUSES[i % len(HOUSES)]
        o += f'<rect x="{x}" y="{base-h}" width="{w}" height="{h}" fill="{col}"/>'
        o += f'<path d="M{x-4} {base-h} h{w+8} l-6 -12 h{-w+4} z" fill="#B0573E"/>'
        for r in range(int(h // 34)):
            for c in range(max(1, int(w // 24))):
                wx, wy = x + 9 + c * 22, base - h + 14 + r * 30
                o += f'<rect x="{wx}" y="{wy}" width="9" height="14" fill="#5E7F6A"/>'
        x += w + 6
    # sea
    o += f'<rect x="0" y="320" width="{W}" height="280" fill="url(#se)"/>'
    for i in range(7):
        y = 350 + i * 36
        o += f'<path d="M{(i*53)%120 - 40} {y} q30 -10 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0" stroke="{C["foam"]}" stroke-width="3" fill="none" opacity=".35"/>'
    if pier:
        o += pier_deck()
    return o


def pier_deck(x1=330, y=440):
    o = ""
    for px in range(20, x1, 70):
        o += f'<rect x="{px}" y="{y}" width="18" height="{600-y}" fill="{C["wood2"]}"/>'
    o += f'<rect x="0" y="{y-14}" width="{x1}" height="28" rx="4" fill="{C["wood"]}"/>'
    for px in range(0, x1, 48):
        o += f'<path d="M{px} {y-14} v28" stroke="{C["wood2"]}" stroke-width="2"/>'
    return o


def cat(cx, cy, s=1.0, mood="happy", fat=1.0, wet=False, flip=False):
    """Seated orange cat facing us; cy = where it sits. s=1 -> ~180 px tall."""
    k = s
    body = "#C98A52" if wet else C["cat"]
    g = f'transform="translate({2*cx},0) scale(-1,1)"' if flip else ""
    o = f"<g {g}>"
    # tail
    o += f'<path d="M{cx+40*k*fat} {cy-14*k} q{60*k} {-10*k} {48*k} {-80*k}" stroke="{body}" stroke-width="{16*k}" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M{cx+86*k*fat} {cy-80*k} l{2*k} {-14*k}" stroke="{C["cat2"]}" stroke-width="{16*k}" stroke-linecap="round"/>'
    # body
    o += f'<ellipse cx="{cx}" cy="{cy-46*k}" rx="{50*k*fat}" ry="{50*k}" fill="{body}"/>'
    o += f'<ellipse cx="{cx}" cy="{cy-36*k}" rx="{28*k*fat}" ry="{34*k}" fill="{C["catb"]}"/>'
    for sx in (-1, 1):
        o += f'<path d="M{cx+sx*44*k*fat} {cy-70*k} q{-sx*10*k} {8*k} {-sx*4*k} {18*k}" stroke="{C["cat2"]}" stroke-width="{5*k}" fill="none" stroke-linecap="round"/>'
        o += f'<ellipse cx="{cx+sx*20*k}" cy="{cy-5*k}" rx="{15*k}" ry="{9*k}" fill="{C["catb"]}"/>'
    # head
    hx, hy = cx, cy - 118*k
    ear_drop = 22 if wet else 0
    for sx in (-1, 1):
        o += (f'<g transform="rotate({sx*ear_drop} {hx+sx*28*k} {hy-30*k})">'
              f'<path d="M{hx+sx*46*k} {hy-14*k} L{hx+sx*38*k} {hy-66*k} L{hx+sx*8*k} {hy-40*k} Z" fill="{body}"/>'
              f'<path d="M{hx+sx*38*k} {hy-22*k} L{hx+sx*35*k} {hy-52*k} L{hx+sx*18*k} {hy-38*k} Z" fill="{C["pink"]}"/></g>')
    o += f'<ellipse cx="{hx}" cy="{hy}" rx="{50*k}" ry="{44*k}" fill="{body}"/>'
    o += f'<ellipse cx="{hx}" cy="{hy+18*k}" rx="{26*k}" ry="{18*k}" fill="{C["catb"]}"/>'
    for dx in (-10, 0, 10):
        o += f'<path d="M{hx+dx*k} {hy-42*k} v{12*k}" stroke="{C["cat2"]}" stroke-width="{5*k}" stroke-linecap="round"/>'
    # eyes
    for sx in (-1, 1):
        ex, ey = hx + sx*19*k, hy - 6*k
        if mood == "happy":
            o += f'<path d="M{ex-8*k} {ey+3*k} q{8*k} {-11*k} {16*k} 0" stroke="{C["ink"]}" stroke-width="{4*k}" fill="none" stroke-linecap="round"/>'
        elif mood == "amazed":
            o += f'<circle cx="{ex}" cy="{ey}" r="{11*k}" fill="#fff"/><circle cx="{ex}" cy="{ey}" r="{5*k}" fill="{C["ink"]}"/>'
        elif mood in ("sad", "wet"):
            o += f'<path d="M{ex-8*k} {ey} q{8*k} {6*k} {16*k} 0" stroke="{C["ink"]}" stroke-width="{4*k}" fill="none" stroke-linecap="round"/>'
        else:  # hungry / plain: big round eyes looking sideways
            o += f'<ellipse cx="{ex}" cy="{ey}" rx="{8*k}" ry="{10*k}" fill="#F4E9A0"/><ellipse cx="{ex+3*k}" cy="{ey}" rx="{3.5*k}" ry="{8*k}" fill="{C["ink"]}"/>'
    # nose + mouth + whiskers
    o += f'<path d="M{hx-6*k} {hy+8*k} h{12*k} l{-6*k} {7*k} z" fill="{C["pink"]}"/>'
    if mood == "amazed":
        o += f'<ellipse cx="{hx}" cy="{hy+26*k}" rx="{7*k}" ry="{9*k}" fill="{C["ink"]}"/>'
    elif mood == "sad" or mood == "wet":
        o += f'<path d="M{hx-9*k} {hy+28*k} q{9*k} {-7*k} {18*k} 0" stroke="{C["ink"]}" stroke-width="{3*k}" fill="none" stroke-linecap="round"/>'
    else:
        o += f'<path d="M{hx-11*k} {hy+19*k} q{5.5*k} {7*k} {11*k} 0 q{5.5*k} {7*k} {11*k} 0" stroke="{C["ink"]}" stroke-width="{3*k}" fill="none" stroke-linecap="round"/>'
    if mood == "hungry":
        o += f'<ellipse cx="{hx+8*k}" cy="{hy+28*k}" rx="{6*k}" ry="{8*k}" fill="{C["pink"]}"/>'
    for sx in (-1, 1):
        for dy in (-3, 5):
            o += f'<path d="M{hx+sx*22*k} {hy+14*k} l{sx*36*k} {dy*k}" stroke="{C["ink"]}" stroke-width="{2*k}" opacity=".7"/>'
    if wet:
        for dx, dy in ((-60, -150), (54, -170), (-70, -60), (70, -40), (0, -205)):
            x, y = cx + dx*k, cy + dy*k
            o += f'<path d="M{x} {y} q{8*k} {13*k} 0 {18*k} q{-8*k} {-5*k} 0 {-18*k}" fill="#9CC8DE"/>'
    return o + "</g>"


def fish(cx, cy, s=1.0, mood="grin", flip=False, ang=0, wave=False):
    """Blue fish, head to the LEFT (flip=True: head right). s=1 -> ~150 px long."""
    k = s
    t = f"rotate({ang} {cx} {cy})" + (f" translate({2*cx},0) scale(-1,1)" if flip else "")
    o = f'<g transform="{t}">'
    o += f'<path d="M{cx+52*k} {cy} L{cx+96*k} {cy-36*k} Q{cx+86*k} {cy} {cx+96*k} {cy+36*k} Z" fill="{C["fish2"]}"/>'
    o += f'<path d="M{cx-20*k} {cy-30*k} Q{cx+10*k} {cy-62*k} {cx+40*k} {cy-24*k} Z" fill="{C["fish2"]}"/>'
    o += f'<ellipse cx="{cx}" cy="{cy}" rx="{62*k}" ry="{34*k}" fill="{C["fish"]}"/>'
    o += f'<path d="M{cx-58*k} {cy+8*k} Q{cx} {cy+44*k} {cx+56*k} {cy+8*k} Q{cx} {cy+26*k} {cx-58*k} {cy+8*k}" fill="{C["fishb"]}"/>'
    for i in range(3):
        o += f'<path d="M{cx+(4+i*14)*k} {cy-14*k} q{8*k} {10*k} 0 {20*k}" stroke="{C["fish2"]}" stroke-width="{3*k}" fill="none" opacity=".6"/>'
    # gill + eye
    o += f'<path d="M{cx-22*k} {cy-18*k} q{10*k} {18*k} 0 {34*k}" stroke="{C["fish2"]}" stroke-width="{4*k}" fill="none"/>'
    o += f'<circle cx="{cx-38*k}" cy="{cy-8*k}" r="{10*k}" fill="#fff"/><circle cx="{cx-41*k}" cy="{cy-8*k}" r="{5*k}" fill="{C["ink"]}"/>'
    if mood == "grin":
        o += f'<path d="M{cx-60*k} {cy+6*k} q{12*k} {12*k} {24*k} {2*k}" stroke="{C["ink"]}" stroke-width="{3.5*k}" fill="none" stroke-linecap="round"/>'
    elif mood == "scared":
        o += f'<ellipse cx="{cx-54*k}" cy="{cy+10*k}" rx="{6*k}" ry="{8*k}" fill="{C["ink"]}"/>'
        o += f'<path d="M{cx-50*k} {cy-24*k} l{14*k} {-6*k}" stroke="{C["ink"]}" stroke-width="{3*k}" stroke-linecap="round"/>'
    else:
        o += f'<path d="M{cx-60*k} {cy+8*k} h{14*k}" stroke="{C["ink"]}" stroke-width="{3*k}" stroke-linecap="round"/>'
    # side fin (raised = waving)
    if wave:
        o += f'<ellipse cx="{cx-4*k}" cy="{cy-44*k}" rx="{10*k}" ry="{24*k}" fill="{C["fish2"]}" transform="rotate(-25 {cx-4*k} {cy-44*k})"/>'
    else:
        o += f'<ellipse cx="{cx-4*k}" cy="{cy+8*k}" rx="{18*k}" ry="{9*k}" fill="{C["fish2"]}" transform="rotate(25 {cx-4*k} {cy+8*k})"/>'
    return o + "</g>"


def splash(cx, y, w=120):
    o = f'<ellipse cx="{cx}" cy="{y}" rx="{w}" ry="{w*0.14}" fill="{C["foam"]}" opacity=".8"/>'
    for i in range(7):
        a = math.radians(200 + i * 23)
        x2, y2 = cx + math.cos(a) * w * 0.9, y + math.sin(a) * w * 0.7
        o += f'<circle cx="{x2}" cy="{y2}" r="{w*0.07}" fill="{C["foam"]}"/>'
    return o


def arrow(x, y, ang=0):
    return (f'<g transform="rotate({ang} {x} {y})"><path d="M{x} {y} l-26 -40 h16 v-60 h20 v60 h16 z" fill="{RED}" '
            f'stroke="#fff" stroke-width="4" stroke-linejoin="round"/></g>')


def ring(x, y, rx, ry):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{GOLD}" stroke-width="7" opacity=".9"/>'


def nope(x, y, s=60):
    return (f'<circle cx="{x}" cy="{y}" r="{s}" fill="#fff" opacity=".85"/>'
            f'<path d="M{x-s*0.55} {y-s*0.55} L{x+s*0.55} {y+s*0.55} M{x+s*0.55} {y-s*0.55} L{x-s*0.55} {y+s*0.55}" '
            f'stroke="{RED}" stroke-width="{s*0.28}" stroke-linecap="round"/>')


def q(x, y, t="?", size=60, color=RED):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-family="Arial Black, Arial" font-weight="900" fill="{color}">{t}</text>'


def bones(x, y, s=1.0, ang=0):
    k = s
    o = f'<g transform="rotate({ang} {x} {y})"><path d="M{x-30*k} {y} h{56*k}" stroke="#F3EEE1" stroke-width="{5*k}" stroke-linecap="round"/>'
    for i in range(4):
        xx = x - 18*k + i*12*k
        o += f'<path d="M{xx} {y-12*k} v{24*k}" stroke="#F3EEE1" stroke-width="{4*k}" stroke-linecap="round"/>'
    o += f'<circle cx="{x-36*k}" cy="{y}" r="{9*k}" fill="#F3EEE1"/>'
    o += f'<path d="M{x+26*k} {y} l{14*k} {-12*k} v{24*k} z" fill="#F3EEE1"/></g>'
    return o


def lines_speed(x, y, n=4, dx=1):
    return "".join(f'<path d="M{x} {y+i*22} h{dx*(70-i*10)}" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".75"/>' for i in range(n))


# ---------- pages ----------
def p1():   # Ecco il gatto.
    return svg(harbour() + cat(200, 432, 1.0, "happy") + arrow(200, 220))


def p2():   # Il gatto è piccolo. Ecco il gatto piccolo.
    b = harbour() + cat(160, 432, 0.45, "happy")
    b += f'<rect x="230" y="300" width="70" height="126" rx="10" fill="#6F6A60"/><rect x="222" y="292" width="86" height="18" rx="8" fill="#5A564D"/>'
    b += ring(160, 390, 46, 52) + arrow(160, 318)
    return svg(b)


def p3():   # Ecco il pesce.
    b = harbour() + cat(140, 432, 0.6, "plain") + fish(560, 300, 0.7, "grin", ang=-15) + splash(590, 360, 90)
    b += arrow(560, 220)
    return svg(b)


def p4():   # Il pesce è grande. Grande, grande!
    b = harbour() + splash(540, 420, 220) + fish(530, 330, 2.0, "grin", ang=-8)
    b += cat(130, 432, 0.45, "amazed") + q(170, 330, "!", 70)
    return svg(b)


def p5():   # Il gatto mangia il pesce?
    b = harbour() + fish(580, 330, 1.9, "plain") + cat(220, 432, 0.8, "hungry") + q(300, 230, "?", 80)
    return svg(b)


def p6():   # No, no, no! Il pesce è grande!
    b = harbour() + splash(520, 380, 200) + fish(500, 250, 2.1, "grin", ang=20) + cat(150, 432, 0.6, "amazed")
    b += nope(680, 110, 56)
    return svg(b)


def p7():   # Il gatto è piccolo. Il pesce è grande. No, no.
    b = harbour() + fish(600, 360, 1.9, "grin", flip=True) + cat(190, 432, 0.6, "wet", wet=True)
    b += f'<ellipse cx="190" cy="440" rx="80" ry="10" fill="#9CC8DE" opacity=".7"/>'
    return svg(b)


def p8():   # Ecco il pesce piccolo. Il pesce è piccolo, piccolo.
    b = harbour() + cat(170, 432, 0.6, "plain") + fish(520, 400, 0.6, "grin", ang=-10) + splash(530, 425, 60)
    b += ring(530, 400, 80, 50) + arrow(525, 340)
    return svg(b)


def p9():   # Il gatto mangia il pesce piccolo. Mangia, mangia, mangia!
    b = harbour() + cat(220, 432, 1.0, "happy")
    b += fish(250, 345, 0.45, "scared", flip=True, ang=-8)
    for x, y in ((330, 250), (60, 260)):
        b += q(x, y, "♪", 50, C["cat2"])
    return svg(b)


def p10():  # Ecco il pesce piccolo. Ecco il pesce piccolo! Il gatto mangia, mangia, mangia.
    b = harbour() + cat(200, 432, 1.0, "happy", fat=1.15)
    for i, (x, y) in enumerate(((420, 400), (520, 360), (620, 420), (700, 370))):
        b += fish(x, y, 0.45, "grin", flip=True, ang=(-10 if i % 2 else 10))
    for x, y, a in ((80, 425, 10), (300, 420, -15), (270, 400, 25)):
        b += bones(x, y, 0.8, a)
    b += arrow(420, 360, 0) + arrow(620, 380, 0)
    return svg(b)


def p11():  # Il gatto è… grande, grande, grande!
    b = harbour()
    for cx, s, f in ((80, 0.4, 1.0), (190, 0.7, 1.15), (350, 1.25, 1.3)):
        b += cat(cx, 432, s, "amazed" if s < 1 else "happy", fat=f)
    for x in (118, 248):
        b += f'<path d="M{x} 330 h26" stroke="{RED}" stroke-width="8" stroke-linecap="round"/><path d="M{x+40} 330 l-18 -14 v28 z" fill="{RED}"/>'
    return svg(b)


def p12():  # Ecco il gatto grande! Il gatto è grande!
    b = harbour() + cat(260, 440, 1.75, "happy", fat=1.3) + arrow(345, 175, 55)
    return svg(b)


def p13():  # Ecco il pesce grande. Il gatto mangia il pesce grande?
    b = harbour() + cat(220, 440, 1.6, "hungry", fat=1.3)
    b += fish(620, 380, 1.4, "scared") + q(560, 280, "?", 70) + q(440, 140, "?", 80)
    return svg(b)


def p14():  # No, no, no! Ciao, gatto!
    b = harbour() + cat(200, 440, 1.6, "amazed", fat=1.3)
    b += fish(620, 400, 1.1, "grin", flip=True, wave=True) + splash(530, 430, 70)
    b += lines_speed(450, 370, 4, -1)
    b += nope(400, 120, 50)
    return svg(b)


SCENES = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14]

if __name__ == "__main__":
    d = pathlib.Path(sys.argv[1]) / "img"
    d.mkdir(parents=True, exist_ok=True)
    for i, fn in enumerate(SCENES, 1):
        (d / f"page{i}.svg").write_text(fn(), encoding="utf-8")
    grid = "".join(f'<div>{(d / f"page{i}.svg").read_text(encoding="utf-8")}</div>' for i in range(1, len(SCENES) + 1))
    (d / "_preview.html").write_text(f'<html><style>body{{margin:0;display:grid;grid-template-columns:repeat(4,400px)}}div{{width:400px;height:300px}}svg{{width:100%;height:100%}}</style><body>{grid}</body></html>', encoding="utf-8")
    print("ok", d)
