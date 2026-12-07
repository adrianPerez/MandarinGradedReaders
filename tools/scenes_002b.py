"""SVG scenes for story 002b (方方的头, the slower retelling of 002).
Question pages show a dashed '?' marker exactly where the missing part will go (picture disambiguates the word).

Usage: python tools/scenes_002b.py stories/002b_robot_face_easy
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from make_scenes import PAL, panda, girl, sky, svg, launcher, missile
from scenes_002 import robot, workbench, sniff, waves, pile, shadow, q

RED = "#C2503A"


def where(part, hc, k):
    """Centre + radius of a face part, matching robot() geometry."""
    hcx, hcy, hs = hc
    hy = hcy - hs / 2
    return {"eyes": [(hcx - 40*k, hcy - 24*k, 26*k), (hcx + 40*k, hcy - 24*k, 26*k)],
            "ears": [(hcx - hs*0.40, hy + 6*k, 30*k), (hcx + hs*0.40, hy + 6*k, 30*k)],
            "nose": [(hcx, hcy + 16*k, 24*k)],
            "mouth": [(hcx, hcy + 62*k, 28*k)]}[part]


def missing(part, hc, k):
    o = ""
    for x, y, r in where(part, hc, k):
        o += f'<circle cx="{x}" cy="{y}" r="{r+6}" fill="#FFFFFF" fill-opacity=".55" stroke="{RED}" stroke-width="4" stroke-dasharray="9 7"/>'
        o += f'<text x="{x}" y="{y + r*0.45}" text-anchor="middle" font-size="{r*1.25}" font-family="Arial Black, Arial" font-weight="900" fill="{RED}">?</text>'
    return o


def glow(part, hc, k):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r+14}" fill="none" stroke="#E5A93C" stroke-width="6" opacity=".8"/>'
                   for x, y, r in where(part, hc, k))


def bot(cx, cy, k, **kw):
    r, hc = robot(cx, cy, k, **kw)
    return r, hc


K = 0.9


def p1():
    b = sky(bamboo_forest=True) + workbench(30, 430, 220) + shadow(400, 520, 120)
    r, _ = bot(400, 520, 0.95)
    return svg(b + r + girl(640, 505, 0.8, arms="present", holding="wrench"))


def p2():
    b = sky(bamboo_forest=True)
    k = 1.6
    r, hc = bot(400, 760, k)
    hcx, hcy, hs = hc
    b += r + f'<rect x="{hcx-hs/2-16}" y="{hcy-hs/2-16}" width="{hs+32}" height="{hs+32}" rx="34" fill="none" stroke="#E5A93C" stroke-width="7" opacity=".85"/>'
    return svg(b)


def p3():
    b = sky(bamboo_forest=True) + shadow(420, 520, 110)
    r, hc = bot(420, 520, K)
    b += r + missing("eyes", hc, K)
    b += panda(140, 440, 0.6, mood="amazed", arms="open") + girl(690, 505, 0.7, arms="point")
    return svg(b)


def p4():
    b = sky(bamboo_forest=True) + shadow(470, 520, 110)
    r, hc = bot(470, 520, K, eyes=True, look=-1)
    b += r + glow("eyes", hc, K)
    b += f'<path d="M{hc[0]-60} {hc[1]-22} L250 330" stroke="#E5A93C" stroke-width="4" stroke-dasharray="10 8"/>'
    b += panda(150, 440, 0.6, mood="happy") + girl(700, 505, 0.68, arms="present", holding="wrench")
    return svg(b)


def p5():
    b = sky(bamboo_forest=True) + shadow(500, 520, 110)
    r, hc = bot(500, 520, K, eyes=True, look=-1)
    b += r + missing("ears", hc, K)
    b += panda(160, 440, 0.62, mood="amazed", arms="up") + waves(270, 330, 1, 3)
    b += girl(720, 505, 0.62, arms="point")
    return svg(b)


def p6():
    b = sky(bamboo_forest=True) + shadow(500, 520, 110)
    r, hc = bot(500, 520, K, eyes=True, ears=True, look=-1)
    b += r + glow("ears", hc, K)
    b += panda(160, 440, 0.62, mood="happy", arms="up") + waves(270, 330, 1, 4)
    b += girl(720, 505, 0.62, arms="cheeks")
    return svg(b)


def p7():
    b = sky(bamboo_forest=True) + pile(220, 500, 7, 40)
    b += panda(210, 420, 0.75, mood="happy", arms="belly") + shadow(560, 520, 110)
    r, hc = bot(560, 520, K, eyes=True, ears=True, look=-1)
    b += r + missing("nose", hc, K)
    return svg(b)


def p8():
    b = sky(bamboo_forest=True) + pile(220, 500, 7, 40)
    b += panda(210, 420, 0.75, mood="happy", arms="belly") + shadow(560, 520, 110)
    r, hc = bot(560, 520, K, eyes=True, ears=True, nose=True, look=-1)
    b += r + glow("nose", hc, K) + sniff(400, hc[1] + 6, 3, 1)
    return svg(b)


def p9():
    b = sky(bamboo_forest=True) + shadow(400, 520, 110)
    r, hc = bot(400, 520, 0.95, eyes=True, ears=True, nose=True)
    b += r + missing("mouth", hc, 0.95)
    b += girl(670, 505, 0.72, arms="present", holding="wrench") + panda(120, 450, 0.55, mood="free")
    return svg(b)


def p10():
    b = sky(bamboo_forest=True) + shadow(400, 520, 110)
    r, hc = bot(400, 520, 0.95, eyes=True, ears=True, nose=True, mouth="open")
    b += r + glow("mouth", hc, 0.95)
    b += f'<path d="M{hc[0]+100} {hc[1]+60} l30 -18 -6 22 34 -6 -26 22" stroke="{RED}" stroke-width="5" fill="none" stroke-linejoin="round"/>'
    b += girl(670, 505, 0.72, arms="cheeks") + panda(120, 450, 0.55, mood="amazed", arms="open")
    return svg(b)


def p11():
    b = sky(bamboo_forest=True) + pile(520, 505, 4, 45) + shadow(470, 520, 120)
    r, hc = bot(470, 520, 0.95, eyes=True, ears=True, nose=True, mouth="chomp")
    b += r
    for dx, ang in [(-20, 25), (10, -10), (40, 15)]:
        b += f'<rect x="{hc[0]+dx-70}" y="{hc[1]+64}" width="120" height="14" rx="7" fill="{PAL["bamboo"]}" transform="rotate({ang} {hc[0]+dx} {hc[1]+70})"/>'
    b += panda(140, 440, 0.62, mood="amazed", arms="open") + q(240, 250, "!", 56)
    return svg(b)


def p12():
    b = sky(bamboo_forest=True) + shadow(600, 520, 140)
    b += launcher(600, 480, 0.8, -30) + missile(565, 330, 0.66, angle=-30)
    b += panda(120, 440, 0.62, mood="sad", arms="belly")
    r, hc = bot(300, 520, 0.6, eyes=True, ears=True, nose=True, mouth="smile", belly=1.35)
    b += r + girl(430, 505, 0.66, arms="point") + q(190, 250, "?!", 46)
    return svg(b)


SCENES = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11, p12]

if __name__ == "__main__":
    d = pathlib.Path(sys.argv[1]) / "img"
    d.mkdir(parents=True, exist_ok=True)
    for i, fn in enumerate(SCENES, 1):
        (d / f"page{i}.svg").write_text(fn(), encoding="utf-8")
    grid = "".join(f'<div>{(d / f"page{i}.svg").read_text(encoding="utf-8")}</div>' for i in range(1, len(SCENES) + 1))
    (d / "_preview.html").write_text(f'<html><style>body{{margin:0;display:grid;grid-template-columns:repeat(4,400px)}}div{{width:400px;height:300px}}svg{{width:100%;height:100%}}</style><body>{grid}</body></html>', encoding="utf-8")
    print("ok", d)
