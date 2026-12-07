"""SVG scenes for story 002 (方方没有脸 / robot panda gets a face). Reuses the character kit from make_scenes.py.

Usage: python tools/scenes_002.py stories/002_robot_face
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from make_scenes import PAL, W, H, panda, girl, bamboo, sky, svg, launcher, missile

METAL, METAL2, BOLT = "#C9D3DA", "#9FB0BC", "#6F8494"


def robot(cx, cy, s=1.0, eyes=False, ears=False, nose=False, mouth=None, look=0, belly=1.0):
    """Fangfang: boxy robot panda. cy = feet. mouth: None | 'closed' | 'open' | 'smile' | 'chomp'.
    look: pupil offset (-1 left .. 1 right)."""
    k = s
    o = "<g>"
    # legs + feet
    for sx in (-1, 1):
        o += f'<rect x="{cx+sx*34*k-16*k}" y="{cy-46*k}" width="{32*k}" height="{46*k}" rx="{8*k}" fill="{PAL["black"]}"/>'
    # body
    bw, bh = 120*k*belly, 110*k
    o += f'<rect x="{cx-bw/2}" y="{cy-40*k-bh}" width="{bw}" height="{bh}" rx="{22*k}" fill="{METAL}" stroke="{METAL2}" stroke-width="{4*k}"/>'
    o += f'<rect x="{cx-30*k}" y="{cy-40*k-bh+24*k}" width="{60*k}" height="{40*k}" rx="{8*k}" fill="#E6ECEF" stroke="{METAL2}" stroke-width="{3*k}"/>'
    for i, c in enumerate(("#C2503A", "#E5A93C", "#4E8A57")):
        o += f'<circle cx="{cx-16*k+i*16*k}" cy="{cy-40*k-bh+44*k}" r="{5*k}" fill="{c}"/>'
    # arms (black, panda-like, with joints)
    for sx in (-1, 1):
        ax = cx + sx*(bw/2 + 8*k)
        o += f'<rect x="{ax-14*k}" y="{cy-40*k-bh+10*k}" width="{28*k}" height="{80*k}" rx="{14*k}" fill="{PAL["black"]}"/>'
        o += f'<circle cx="{ax}" cy="{cy-40*k-bh+16*k}" r="{6*k}" fill="{BOLT}"/>'
    # neck
    o += f'<rect x="{cx-16*k}" y="{cy-40*k-bh-14*k}" width="{32*k}" height="{18*k}" fill="{METAL2}"/>'
    # head: big square
    hs = 168*k
    hx, hy = cx - hs/2, cy - 40*k - bh - 14*k - hs
    hcx, hcy = cx, hy + hs/2
    # ears behind head top corners
    if ears:
        for sx in (-1, 1):
            ex = hcx + sx*hs*0.40
            o += f'<circle cx="{ex}" cy="{hy+6*k}" r="{30*k}" fill="{PAL["black"]}"/>'
            o += f'<circle cx="{ex}" cy="{hy+6*k}" r="{14*k}" fill="#4A4843"/>'
    o += f'<rect x="{hx}" y="{hy}" width="{hs}" height="{hs}" rx="{18*k}" fill="#E9EEF1" stroke="{METAL2}" stroke-width="{5*k}"/>'
    for bx, by in ((hx+14*k, hy+14*k), (hx+hs-14*k, hy+14*k), (hx+14*k, hy+hs-14*k), (hx+hs-14*k, hy+hs-14*k)):
        o += f'<circle cx="{bx}" cy="{by}" r="{5*k}" fill="{BOLT}"/>'
    # antenna
    o += f'<path d="M{hcx} {hy} v{-28*k}" stroke="{METAL2}" stroke-width="{5*k}"/><circle cx="{hcx}" cy="{hy-32*k}" r="{9*k}" fill="#C2503A"/>'
    if eyes:
        for sx in (-1, 1):
            ex, ey = hcx + sx*40*k, hcy - 24*k
            o += f'<ellipse cx="{ex}" cy="{ey}" rx="{26*k}" ry="{30*k}" fill="{PAL["patch"]}" transform="rotate({sx*16} {ex} {ey})"/>'
            o += f'<circle cx="{ex}" cy="{ey}" r="{16*k}" fill="#FFF8D6" stroke="{PAL["brass"]}" stroke-width="{3*k}"/>'
            o += f'<circle cx="{ex+look*7*k}" cy="{ey}" r="{7*k}" fill="#1A1917"/>'
            o += f'<circle cx="{ex+look*7*k+3*k}" cy="{ey-3*k}" r="{2.2*k}" fill="#fff"/>'
    if nose:
        o += f'<ellipse cx="{hcx}" cy="{hcy+16*k}" rx="{24*k}" ry="{17*k}" fill="{PAL["black"]}"/>'
        o += f'<ellipse cx="{hcx-8*k}" cy="{hcy+11*k}" rx="{7*k}" ry="{4*k}" fill="#6B6860"/>'
    if mouth == "closed":
        o += f'<rect x="{hcx-40*k}" y="{hcy+46*k}" width="{80*k}" height="{14*k}" rx="{7*k}" fill="{PAL["black"]}"/>'
    elif mouth in ("open", "chomp"):
        mh = 46*k if mouth == "open" else 58*k
        o += f'<rect x="{hcx-58*k}" y="{hcy+38*k}" width="{116*k}" height="{mh}" rx="{14*k}" fill="#3A1F1A" stroke="{PAL["black"]}" stroke-width="{4*k}"/>'
        for i in range(6):
            o += f'<rect x="{hcx-52*k+i*18*k}" y="{hcy+40*k}" width="{14*k}" height="{10*k}" rx="{2*k}" fill="#fff"/>'
            o += f'<rect x="{hcx-52*k+i*18*k}" y="{hcy+38*k+mh-12*k}" width="{14*k}" height="{10*k}" rx="{2*k}" fill="#fff"/>'
    elif mouth == "smile":
        o += f'<path d="M{hcx-48*k} {hcy+44*k} q{48*k} {40*k} {96*k} 0" fill="#3A1F1A" stroke="{PAL["black"]}" stroke-width="{4*k}"/>'
    o += "</g>"
    return o, (hcx, hcy, hs)


def workbench(x, y, w=260):
    o = f'<rect x="{x}" y="{y}" width="{w}" height="18" rx="4" fill="{PAL["launcher"]}"/>'
    o += f'<rect x="{x+14}" y="{y+18}" width="14" height="70" fill="#8C6B45"/><rect x="{x+w-28}" y="{y+18}" width="14" height="70" fill="#8C6B45"/>'
    # parts on the bench: a spare eye, a gear, a bolt box
    o += f'<circle cx="{x+50}" cy="{y-14}" r="14" fill="#FFF8D6" stroke="{PAL["brass"]}" stroke-width="3"/>'
    o += f'<circle cx="{x+110}" cy="{y-16}" r="16" fill="none" stroke="#8C99A3" stroke-width="7" stroke-dasharray="6 4"/>'
    o += f'<rect x="{x+150}" y="{y-26}" width="60" height="26" rx="4" fill="#7FA88A"/>'
    return o


def sniff(x, y, n=3, dx=1):
    o = ""
    for i in range(n):
        yy = y + i*24
        o += f'<path d="M{x} {yy} q{dx*20} -14 {dx*40} 0 t{dx*40} 0 t{dx*40} 0" stroke="#8A5A2E" stroke-width="5" fill="none" opacity=".85" stroke-linecap="round"/>'
    return o


def waves(x, y, dx=1, n=3):
    return "".join(f'<path d="M{x+dx*i*22} {y-20-i*8} q{dx*16} {20+i*8} 0 {40+i*16}" stroke="#C2503A" stroke-width="4" fill="none" stroke-linecap="round" opacity="{1-i*.2}"/>' for i in range(n))


def pile(cx, y, n=7, spread=60):
    o = ""
    for i in range(n):
        x = cx - n*spread/2 + i*spread
        o += f'<rect x="{x}" y="{y - (i % 3)*16}" width="130" height="15" rx="7" fill="{PAL["bamboo"] if i % 2 else "#C8B06A"}" transform="rotate({-8 + i*3} {x} {y})"/>'
    return o


def shadow(cx, cy, rx):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx*0.12}" fill="{PAL["shadow"]}"/>'


def q(x, y, t="?", size=40, color="#C2503A"):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-family="Arial Black, Arial" font-weight="900" fill="{color}">{t}</text>'


def s1():
    b = sky(bamboo_forest=True) + workbench(30, 430, 220)
    b += shadow(400, 520, 120)
    r, _ = robot(400, 520, 0.95)
    b += r + girl(640, 505, 0.8, arms="present", holding="wrench")
    return svg(b)


def s2():
    b = sky(bamboo_forest=True) + shadow(400, 520, 110)
    r, (hx, hy, hs) = robot(400, 520, 0.9)
    b += r
    b += panda(130, 440, 0.62, mood="amazed", arms="open")
    b += girl(680, 505, 0.7, arms="present", holding="wrench")
    b += q(hx-22, hy+16, "?", 64) + q(220, 250, "!", 52)
    return svg(b)


def s3():
    b = sky(bamboo_forest=True) + shadow(470, 520, 110)
    r, (hx, hy, hs) = robot(470, 520, 0.9, eyes=True, look=-1)
    b += r
    b += panda(150, 440, 0.6, mood="happy", arms="down")
    b += girl(700, 505, 0.68, arms="present", holding="wrench")
    # sight lines
    b += f'<path d="M{hx-60} {hy-22} L250 330" stroke="#E5A93C" stroke-width="4" stroke-dasharray="10 8" opacity=".9"/>'
    return svg(b)


def s4():
    b = sky(bamboo_forest=True) + shadow(500, 520, 110)
    r, (hx, hy, hs) = robot(500, 520, 0.9, eyes=True, ears=True, look=-1)
    b += r
    b += panda(160, 440, 0.62, mood="amazed", arms="up")
    b += waves(270, 330, 1, 3)
    b += girl(720, 505, 0.62, arms="cheeks")
    return svg(b)


def s5():
    b = sky(bamboo_forest=True) + shadow(500, 520, 110)
    r, (hx, hy, hs) = robot(500, 520, 0.9, eyes=True, ears=True, nose=True, look=-1)
    b += r
    # bamboo stalks on the left, smell drifting toward the nose
    for x, h in [(150, 230), (200, 200), (250, 250)]:
        b += bamboo(x, 500, h, w=12)
    b += sniff(300, hy - 10, 3, 1)
    b += girl(720, 505, 0.62, arms="point")
    return svg(b)


def s6():
    b = sky(bamboo_forest=True)
    b += pile(220, 500, 7, 40)
    b += panda(210, 420, 0.75, mood="happy", arms="belly")
    b += shadow(560, 520, 110)
    r, (hx, hy, hs) = robot(560, 520, 0.9, eyes=True, ears=True, nose=True, look=-1)
    b += r
    b += sniff(400, hy + 6, 3, 1)
    b += f'<path d="M{hx-60} {hy-22} L330 420" stroke="#E5A93C" stroke-width="4" stroke-dasharray="10 8" opacity=".9"/>'
    return svg(b)


def s7():
    b = sky(bamboo_forest=True) + shadow(400, 520, 110)
    r, (hx, hy, hs) = robot(400, 520, 0.95, eyes=True, ears=True, nose=True, mouth="open")
    b += r
    b += girl(670, 505, 0.72, arms="present", holding="wrench")
    b += panda(120, 450, 0.55, mood="amazed", arms="open")
    # speech burst
    b += f'<path d="M{hx+90} {hy+60} l30 -18 -6 22 34 -6 -26 22" stroke="#C2503A" stroke-width="5" fill="none" stroke-linejoin="round"/>'
    return svg(b)


def s8():
    b = sky(bamboo_forest=True)
    b += pile(520, 505, 4, 45)
    b += shadow(470, 520, 120)
    r, (hx, hy, hs) = robot(470, 520, 0.95, eyes=True, ears=True, nose=True, mouth="chomp")
    b += r
    # stalks disappearing into the mouth
    for dx, ang in [(-20, 25), (10, -10), (40, 15)]:
        b += f'<rect x="{hx+dx-70}" y="{hy+64}" width="120" height="14" rx="7" fill="{PAL["bamboo"]}" transform="rotate({ang} {hx+dx} {hy+70})"/>'
    b += panda(140, 440, 0.62, mood="amazed", arms="open")
    b += q(240, 250, "!", 56) + q(270, 290, "!", 40)
    return svg(b)


def s9():
    b = sky(bamboo_forest=False) + shadow(560, 520, 130)
    r, (hx, hy, hs) = robot(560, 520, 0.95, eyes=True, ears=True, nose=True, mouth="smile", belly=1.35)
    b += r
    # a few leftover leaves
    for x, y in [(380, 530), (420, 548), (700, 540)]:
        b += f'<ellipse cx="{x}" cy="{y}" rx="12" ry="5" fill="{PAL["bamboo"]}" transform="rotate(20 {x} {y})"/>'
    b += panda(200, 440, 0.8, mood="sad", arms="belly")
    b += f'<path d="M280 330 q10 16 0 22 q-10 -6 0 -22" fill="#9CC8DE"/>'
    return svg(b)


def s10():
    b = sky(bamboo_forest=True)
    b += shadow(560, 520, 140)
    b += launcher(560, 480, 0.9, -30)
    b += missile(520, 312, 0.75, angle=-30)
    b += girl(370, 505, 0.72, arms="point")
    b += panda(130, 440, 0.6, mood="amazed", arms="up")
    r, (hx, hy, hs) = robot(740, 520, 0.5, eyes=True, ears=True, nose=True, mouth="open", look=-1)
    b += r
    b += q(200, 250, "?!", 48)
    return svg(b)


SCENES = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]

if __name__ == "__main__":
    d = pathlib.Path(sys.argv[1]) / "img"
    d.mkdir(parents=True, exist_ok=True)
    for i, fn in enumerate(SCENES, 1):
        (d / f"page{i}.svg").write_text(fn(), encoding="utf-8")
    grid = "".join(f'<div>{(d / f"page{i}.svg").read_text(encoding="utf-8")}</div>' for i in range(1, 11))
    (d / "_preview.html").write_text(f'<html><style>body{{margin:0;display:grid;grid-template-columns:repeat(5,400px)}}div{{width:400px;height:300px}}svg{{width:100%;height:100%}}</style><body>{grid}</body></html>', encoding="utf-8")
    print("ok", d)
