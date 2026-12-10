"""SVG scenes for 002 大机器 The Big Machine (narrator only, 3 new words: 有, 机器, 好).
Pictures carry the meaning: hug + ring = 有 (have), arrow = 这 (this), red X = 不, green check = 好.

Usage: python tools/scenes_002_big_machine.py stories/002_big_machine
"""
import sys, pathlib, math
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from make_scenes import PAL, panda, svg
from scenes_002 import shadow, q
from scenes_001_big_panda import arrow, ring, nope, stick, chomp, bg, RED

GREEN = "#4E8A57"
BODY, BODY2 = "#6E9C97", "#3F6662"
HOT, HOT2 = "#D0735A", "#8E3B2A"


def good(x, y, s=60):
    """Green check in a white disc: the picture for 好."""
    return (f'<circle cx="{x}" cy="{y}" r="{s}" fill="#fff" opacity=".9"/>'
            f'<path d="M{x-s*0.5} {y+s*0.02} L{x-s*0.12} {y+s*0.4} L{x+s*0.55} {y-s*0.4}" stroke="{GREEN}" '
            f'stroke-width="{s*0.26}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')


def log(x, y, L, t=56, ang=0):
    """Big bamboo log lying down, centred at (x, y)."""
    o = f'<g transform="rotate({ang} {x} {y})">'
    o += f'<rect x="{x-L/2}" y="{y-t/2}" width="{L}" height="{t}" rx="{t/2.4}" fill="{PAL["bamboo"]}"/>'
    n = max(2, int(L // 90))
    for i in range(1, n):
        xx = x - L/2 + i * L / n
        o += f'<rect x="{xx-5}" y="{y-t/2}" width="10" height="{t}" fill="{PAL["bamboo2"]}"/>'
    o += f'<ellipse cx="{x+L/2-t/5}" cy="{y}" rx="{t/5}" ry="{t/2-2}" fill="#C8D99A" stroke="{PAL["bamboo2"]}" stroke-width="4"/>'
    o += f'<rect x="{x-L/2+14}" y="{y-t/2+8}" width="{L*0.5}" height="{t*0.14}" rx="4" fill="#fff" opacity=".25"/>'
    return o + "</g>"


def gear(x, y, r, c="#B9BEC4", rot=0):
    return (f'<g transform="rotate({rot} {x} {y})"><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{c}" stroke-width="{r*0.45}" '
            f'stroke-dasharray="{r*0.42} {r*0.32}"/><circle cx="{x}" cy="{y}" r="{r*0.7}" fill="{c}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r*0.22}" fill="#6F8494"/></g>')


def puff(x, y, r, op=.92):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F3EEE1" opacity="{op}"/>'
            f'<circle cx="{x+r*0.8}" cy="{y+r*0.2}" r="{r*0.7}" fill="#F3EEE1" opacity="{op}"/>'
            f'<circle cx="{x-r*0.8}" cy="{y+r*0.25}" r="{r*0.65}" fill="#F3EEE1" opacity="{op}"/>')


def machine(cx, gy, s=1.0, state="idle"):
    """The bamboo machine. gy = ground. state: idle | work | swell.
    Returns (svg, anchors) with anchors['hopper'] (top centre) and anchors['chute'] (outlet end)."""
    k = s
    hot = state == "swell"
    body, edge = (HOT, HOT2) if hot else (BODY, BODY2)
    y0 = gy - 240*k
    o = "<g>"
    if hot:
        o += f'<g transform="translate({cx} {gy}) scale(1.14 1.08) translate({-cx} {-gy})">'
    # chimney (behind)
    o += f'<rect x="{cx+48*k}" y="{y0-74*k}" width="{28*k}" height="{80*k}" fill="#8C99A3" stroke="#5E6B74" stroke-width="{4*k}"/>'
    o += f'<rect x="{cx+40*k}" y="{y0-86*k}" width="{44*k}" height="{16*k}" rx="{5*k}" fill="#6F8494"/>'
    # hopper (funnel on top)
    hx = cx - 48*k
    o += (f'<path d="M{hx-80*k} {y0-84*k} L{hx+80*k} {y0-84*k} L{hx+34*k} {y0+4*k} L{hx-34*k} {y0+4*k} Z" '
          f'fill="{PAL["brass"]}" stroke="#8F6A2B" stroke-width="{5*k}" stroke-linejoin="round"/>')
    o += f'<rect x="{hx-86*k}" y="{y0-92*k}" width="{172*k}" height="{14*k}" rx="{6*k}" fill="#8F6A2B"/>'
    # chute (outlet, right)
    o += (f'<path d="M{cx+100*k} {y0+108*k} L{cx+196*k} {y0+168*k} L{cx+196*k} {y0+196*k} L{cx+100*k} {y0+148*k} Z" '
          f'fill="#8C99A3" stroke="#5E6B74" stroke-width="{4*k}" stroke-linejoin="round"/>')
    # base + wheels
    o += f'<rect x="{cx-124*k}" y="{gy-74*k}" width="{248*k}" height="{24*k}" rx="{8*k}" fill="{PAL["launcher"]}"/>'
    for sx in (-1, 1):
        o += f'<circle cx="{cx+sx*78*k}" cy="{gy-26*k}" r="{24*k}" fill="#4A4843"/><circle cx="{cx+sx*78*k}" cy="{gy-26*k}" r="{9*k}" fill="#B9BEC4"/>'
    # body
    o += f'<rect x="{cx-112*k}" y="{y0}" width="{224*k}" height="{172*k}" rx="{18*k}" fill="{body}" stroke="{edge}" stroke-width="{5*k}"/>'
    for bx, by in ((cx-96*k, y0+16*k), (cx+96*k, y0+16*k), (cx-96*k, y0+156*k), (cx+96*k, y0+156*k)):
        o += f'<circle cx="{bx}" cy="{by}" r="{5*k}" fill="{edge}"/>'
    # window with gears
    o += f'<rect x="{cx-92*k}" y="{y0+70*k}" width="{110*k}" height="{86*k}" rx="{10*k}" fill="#2F3B3A" stroke="{edge}" stroke-width="{4*k}"/>'
    rot = 20 if state != "idle" else 0
    o += gear(cx-56*k, y0+110*k, 28*k, rot=rot) + gear(cx-4*k, y0+128*k, 18*k, PAL["brass"], rot=-rot)
    # gauge
    gx, gyy, gr = cx+56*k, y0+56*k, 28*k
    o += f'<circle cx="{gx}" cy="{gyy}" r="{gr}" fill="#FFF8D6" stroke="{PAL["brass"]}" stroke-width="{5*k}"/>'
    o += f'<path d="M{gx+gr*0.55} {gyy-gr*0.55} A{gr*0.78} {gr*0.78} 0 0 1 {gx+gr*0.78} {gyy+gr*0.1}" stroke="{RED}" stroke-width="{6*k}" fill="none"/>'
    a = math.radians({"idle": -130, "work": -60, "swell": 10}[state])
    o += f'<path d="M{gx} {gyy} L{gx+math.cos(a)*gr*0.75} {gyy+math.sin(a)*gr*0.75}" stroke="#1A1917" stroke-width="{4*k}" stroke-linecap="round"/>'
    o += f'<circle cx="{gx}" cy="{gyy}" r="{4*k}" fill="#1A1917"/>'
    # three buttons
    for i, c in enumerate((RED, "#E5A93C", GREEN)):
        o += f'<circle cx="{cx+38*k+i*20*k}" cy="{y0+122*k}" r="{7*k}" fill="{c}" stroke="{edge}" stroke-width="{2*k}"/>'
    # crank (left)
    o += f'<circle cx="{cx-112*k}" cy="{y0+50*k}" r="{10*k}" fill="#6F8494"/>'
    o += f'<path d="M{cx-112*k} {y0+50*k} l{-34*k} {-22*k} v{-22*k}" stroke="#6F8494" stroke-width="{8*k}" fill="none" stroke-linecap="round"/>'
    if hot:
        # cracks + popping rivets
        o += f'<path d="M{cx+20*k} {y0+4*k} l{-12*k} {24*k} {14*k} {14*k} {-10*k} {26*k}" stroke="{HOT2}" stroke-width="{4*k}" fill="none"/>'
        o += f'<path d="M{cx+108*k} {y0+90*k} l{-20*k} {6*k} {8*k} {14*k} {-16*k} {10*k}" stroke="{HOT2}" stroke-width="{4*k}" fill="none"/>'
        o += "</g>"
    if state in ("work", "swell"):
        n = 3 if state == "work" else 5
        for i in range(n):
            o += puff(cx+62*k + i*14*k, y0-112*k - i*44*k, (18 + i*7)*k)
        for sx in (-1, 1):
            for i in range(2 if state == "work" else 3):
                x = cx + sx*(140 + i*20)*k * (1.15 if hot else 1)
                o += f'<path d="M{x} {y0+30*k} q{sx*14*k} {50*k} 0 {100*k}" stroke="{RED if hot else "#5E6B74"}" stroke-width="{5*k}" fill="none" stroke-linecap="round" opacity="{0.9-i*0.25}"/>'
    if hot:
        for x, y, ang in ((cx-150*k, y0-20*k, -40), (cx+150*k, y0-10*k, 40), (cx-10*k, y0-150*k, 0)):
            o += (f'<g transform="rotate({ang} {x} {y})"><path d="M{x} {y} v-40" stroke="#F3EEE1" stroke-width="14" stroke-linecap="round" opacity=".9"/>'
                  f'<circle cx="{x}" cy="{y-52}" r="14" fill="#F3EEE1" opacity=".85"/></g>')
    o += "</g>"
    return o, {"hopper": (hx, y0-92*k), "chute": (cx+196*k, y0+182*k), "top": y0}


def sticks_out(x, y, n=3):
    """Small bamboo pieces dropping off the chute end."""
    o = ""
    for i in range(n):
        o += stick(x + 18 + i*22, y + 30 + i*34, 30 + i*25, 60)
    return o


def burst(cx, cy, R=210, r=120, n=14):
    pts = []
    for i in range(2*n):
        a = math.pi * i / n
        rr = R if i % 2 == 0 else r
        pts.append(f'{cx+math.cos(a)*rr:.0f},{cy+math.sin(a)*rr*0.8:.0f}')
    o = f'<polygon points="{" ".join(pts)}" fill="{PAL["flame"]}"/>'
    pts2 = [f'{cx+math.cos(math.pi*i/n+0.1)*(R*0.62 if i % 2 == 0 else r*0.55):.0f},{cy+math.sin(math.pi*i/n+0.1)*(R*0.62 if i % 2 == 0 else r*0.55)*0.8:.0f}' for i in range(2*n)]
    return o + f'<polygon points="{" ".join(pts2)}" fill="#F6D37A"/>'


def scatter(cx, cy, n=22, rad=330):
    """Small bamboo pieces flying out from (cx, cy)."""
    o = ""
    for i in range(n):
        a = 2 * math.pi * i / n + (i % 3) * 0.2
        d = rad * (0.45 + 0.55 * ((i * 7) % 5) / 4)
        x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * 0.75
        o += stick(x, y, math.degrees(a) + 90 * (i % 2), 62, "#C8B06A" if i % 3 == 0 else None)
    return o


def ground_sticks(cx, y, n=14, spread=620):
    o = ""
    for i in range(n):
        x = cx - spread/2 + (i * 97) % spread
        o += stick(x, y + (i * 13) % 60, (i * 37) % 70 - 35, 62, "#C8B06A" if i % 3 == 0 else None)
    return o


def hug_stalk(cx, cy, k=1.0):
    """Vertical bamboo stalk held against the panda's belly, with paws over it."""
    o = f'<rect x="{cx-12*k}" y="{cy-230*k}" width="{24*k}" height="{300*k}" rx="{8*k}" fill="{PAL["bamboo"]}"/>'
    for i in range(4):
        o += f'<rect x="{cx-12*k}" y="{cy-200*k+i*72*k}" width="{24*k}" height="{7*k}" fill="{PAL["bamboo2"]}"/>'
    o += f'<path d="M{cx} {cy-226*k} q40 -20 70 -6" stroke="{PAL["bamboo2"]}" stroke-width="4" fill="none"/>'
    o += f'<ellipse cx="{cx+46*k}" cy="{cy-238*k}" rx="20" ry="7" fill="{PAL["bamboo"]}" transform="rotate(-15 {cx+46*k} {cy-238*k})"/>'
    o += f'<circle cx="{cx-16*k}" cy="{cy-6*k}" r="{17*k}" fill="{PAL["black"]}"/><circle cx="{cx+16*k}" cy="{cy+26*k}" r="{17*k}" fill="{PAL["black"]}"/>'
    return o


def thought(x, y, inner):
    return (f'<circle cx="{x-70}" cy="{y+90}" r="10" fill="#fff" opacity=".9"/><circle cx="{x-45}" cy="{y+62}" r="16" fill="#fff" opacity=".9"/>'
            f'<ellipse cx="{x+40}" cy="{y}" rx="110" ry="70" fill="#fff" opacity=".92"/>{inner}')


def big_logs():
    return log(520, 470, 420, 64, -4) + log(560, 410, 380, 58, 3) + log(500, 352, 340, 54, -2)


# ---------- pages ----------

def p1():  # 这是熊猫。熊猫有竹子。
    b = bg() + shadow(400, 530, 120) + panda(400, 450, 1.0, mood="happy", arms="belly") + hug_stalk(400, 450)
    b += ring(400, 330, 46, 200)
    return svg(b)


def p2():  # 熊猫有大竹子 ×4
    b = bg() + shadow(520, 520, 260) + big_logs()
    b += shadow(150, 545, 70) + panda(150, 500, 0.5, mood="happy", arms="open")
    b += ring(530, 410, 250, 120)
    return svg(b)


def p3():  # 小竹子？不，不。
    b = bg() + shadow(520, 520, 260) + big_logs()
    b += shadow(170, 545, 70) + panda(170, 500, 0.5, mood="sad", arms="down")
    b += thought(250, 210, stick(260, 215, -10, 80) + nope(335, 190, 34))
    return svg(b)


def p4():  # 熊猫吃大竹子？不。竹子大，熊猫小。
    b = bg() + shadow(450, 520, 270) + log(470, 470, 520, 110, -3)
    b += shadow(190, 545, 70) + panda(190, 500, 0.5, mood="amazed", arms="up")
    b += f'<path d="M248 402 q10 16 0 22 q-10 -6 0 -22" fill="#9CC8DE"/>'
    b += nope(640, 230, 62)
    return svg(b)


def p5():  # 这是机器。
    m, a = machine(400, 560, 1.0)
    return svg(bg() + shadow(400, 560, 170) + m + arrow(a["hopper"][0] + 60, a["hopper"][1] - 20))


def p6():  # 这是大机器。熊猫有机器！
    m, a = machine(470, 565, 1.15)
    b = bg() + shadow(470, 565, 200) + m
    b += shadow(120, 555, 60) + panda(120, 515, 0.45, mood="happy", arms="up")
    b += ring(470, 380, 250, 215)
    return svg(b)


def p7():  # 机器吃大竹子。吃，吃，吃！
    m, a = machine(430, 565, 1.0, "work")
    hx, hy = a["hopper"]
    b = bg() + shadow(430, 565, 180) + m
    b = b.replace(m, "") + log(hx, hy - 90, 300, 60, -70) + m  # log goes in behind the hopper rim
    b += shadow(110, 555, 55) + panda(110, 515, 0.42, mood="amazed", arms="open")
    return svg(b)


def p8():  # 大竹子……机器……小竹子！
    m, a = machine(330, 545, 0.9, "work")
    cxo, cyo = a["chute"]
    b = bg() + shadow(330, 545, 170) + m + sticks_out(cxo, cyo - 30, 3) + ground_sticks(cxo + 70, cyo + 40, 5, 120)
    b += log(110, 250, 160, 40, 0) + stick(700, 250, 0, 60)
    for x in (205, 560):
        b += f'<path d="M{x} 250 h40" stroke="{RED}" stroke-width="8" stroke-linecap="round"/><path d="M{x+56} 250 l-20 -15 v30 z" fill="{RED}"/>'
    b += arrow(cxo + 60, cyo - 60, -40)
    return svg(b)


def p9():  # 熊猫吃小竹子。好！好！
    b = bg() + shadow(330, 540, 100) + panda(330, 480, 0.75, mood="happy", arms="belly") + chomp(330, 480, 0.75, 110)
    b += good(600, 230, 70)
    return svg(b)


def p10():  # 好吃！小竹子好吃！
    b = bg() + ground_sticks(400, 500, 8, 600)
    b += shadow(400, 540, 120) + panda(400, 460, 0.95, mood="happy", arms="belly") + chomp(400, 460, 0.95, 120)
    b += good(640, 200, 56) + good(160, 200, 56)
    for x, y in ((250, 300), (560, 320), (520, 140)):
        b += q(x, y, "~", 46, PAL["bamboo2"])
    return svg(b)


def p11():  # 这是好机器！熊猫有好机器。
    m, a = machine(470, 565, 1.0)
    b = bg() + shadow(470, 565, 180) + m + good(a["hopper"][0] - 10, a["hopper"][1] - 70, 50)
    b += shadow(130, 555, 60) + panda(130, 510, 0.5, mood="happy", arms="open")
    return svg(b)


def p12():  # 熊猫有大竹子 ×3 … 机器吃，吃，吃……
    m, a = machine(470, 565, 0.95, "work")
    hx, hy = a["hopper"]
    b = bg() + shadow(470, 565, 180)
    for i, ang in enumerate((-80, -62, -96)):
        b += log(hx + (i - 1) * 30, hy - 80, 260, 50, ang)
    b += m
    b += log(140, 540, 230, 50, -5) + log(150, 490, 220, 46, 4)
    b += shadow(150, 470, 50) + panda(150, 430, 0.42, mood="happy", arms="up")
    return svg(b)


def p13():  # 机器……大，大，大！不好！
    m, a = machine(450, 565, 1.0, "swell")
    b = bg() + shadow(450, 565, 200) + m
    b += shadow(110, 555, 55) + panda(110, 515, 0.42, mood="amazed", arms="up")
    b += q(80, 330, "!", 70) + q(130, 310, "!", 50)
    return svg(b)


def p14():  # 小竹子！×3 (boom)
    b = bg() + f'<rect width="800" height="600" fill="#FFF3D6" opacity=".35"/>'
    b += burst(420, 340) + scatter(420, 330, 24, 340)
    for x, y, r in ((300, 470, 50), (520, 480, 60), (420, 500, 46)):
        b += puff(x, y, r)
    b += gear(170, 150, 26, rot=30) + gear(680, 120, 20, PAL["brass"], rot=10)
    return svg(b)


def p15():  # 机器不好。熊猫有小竹子 ×3
    b = bg()
    # broken machine: slumped body, hopper on the ground, loose gears
    b += (f'<g transform="rotate(-12 620 470)"><rect x="520" y="400" width="190" height="110" rx="16" fill="{BODY}" stroke="{BODY2}" stroke-width="5"/>'
          f'<path d="M560 400 l14 40 -18 22 16 48" stroke="#2F3B3A" stroke-width="6" fill="none"/></g>')
    b += f'<path d="M690 540 L760 470 L790 500 L740 560 Z" fill="{PAL["brass"]}" stroke="#8F6A2B" stroke-width="4"/>'
    b += gear(500, 545, 22, rot=15) + gear(560, 560, 14, PAL["brass"])
    b += puff(610, 360, 26, .8) + puff(640, 300, 20, .6)
    b += nope(620, 200, 50)
    b += ground_sticks(270, 480, 16, 460)
    b += shadow(260, 545, 110) + panda(260, 470, 0.85, mood="happy", arms="open")
    b += ground_sticks(260, 520, 6, 300)
    return svg(b)


def p16():  # 熊猫吃小竹子。好吃！好吃！
    b = bg() + ground_sticks(400, 500, 14, 700)
    b += shadow(400, 545, 150) + panda(400, 440, 1.2, mood="happy", arms="belly") + chomp(400, 440, 1.2, 110)
    b += good(660, 170, 60)
    return svg(b)


SCENES = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12, p13, p14, p15, p16]

if __name__ == "__main__":
    d = pathlib.Path(sys.argv[1]) / "img"
    d.mkdir(parents=True, exist_ok=True)
    for i, fn in enumerate(SCENES, 1):
        (d / f"page{i}.svg").write_text(fn(), encoding="utf-8")
    grid = "".join(f'<div>{(d / f"page{i}.svg").read_text(encoding="utf-8")}</div>' for i in range(1, len(SCENES) + 1))
    (d / "_preview.html").write_text(f'<html><style>body{{margin:0;display:grid;grid-template-columns:repeat(4,400px)}}div{{width:400px;height:300px}}svg{{width:100%;height:100%}}</style><body>{grid}</body></html>', encoding="utf-8")
    print("ok", d)
