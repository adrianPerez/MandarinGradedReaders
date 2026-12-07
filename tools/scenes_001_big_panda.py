"""SVG scenes for 001 大熊猫 Big Panda (zero-knowledge reader, narrator only).
Pictures carry the meaning: arrow = 这 (this), red X = 不 (no), size contrast = 大/小.

Usage: python tools/scenes_001_big_panda.py stories/001_big_panda
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from make_scenes import PAL, panda, sky, svg, bamboo
from scenes_002 import shadow, q

RED = "#C2503A"


def arrow(x, y, ang=0):
    """Red pointing arrow, tip at (x, y); ang=0 points down."""
    return (f'<g transform="rotate({ang} {x} {y})"><path d="M{x} {y} l-26 -40 h16 v-60 h20 v60 h16 z" fill="{RED}" '
            f'stroke="#fff" stroke-width="4" stroke-linejoin="round"/></g>')


def ring(x, y, rx, ry):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="#E5A93C" stroke-width="7" opacity=".9"/>'


def nope(x, y, s=60):
    return (f'<circle cx="{x}" cy="{y}" r="{s}" fill="#fff" opacity=".85"/>'
            f'<path d="M{x-s*0.55} {y-s*0.55} L{x+s*0.55} {y+s*0.55} M{x+s*0.55} {y-s*0.55} L{x-s*0.55} {y+s*0.55}" '
            f'stroke="{RED}" stroke-width="{s*0.28}" stroke-linecap="round"/>')


def stick(x, y, ang=0, L=90, c=None):
    return (f'<rect x="{x-L/2}" y="{y-7}" width="{L}" height="14" rx="7" fill="{c or PAL["bamboo"]}" '
            f'transform="rotate({ang} {x} {y})"/><rect x="{x-3}" y="{y-7}" width="6" height="14" fill="{PAL["bamboo2"]}" transform="rotate({ang} {x} {y})"/>')


def chomp(cx, cy, k, L=150):
    """Bamboo across the panda's mouth (matches panda() head geometry)."""
    return stick(cx, cy - 96 * k + 28 * k, -10, L * k)


def bg():
    return sky(bamboo_forest=False)


def big_bamboo(x):
    return bamboo(x, 560, 540, w=56)


def p1():
    return svg(bg() + shadow(400, 530, 120) + panda(400, 450, 1.0, mood="happy") + arrow(400, 222))


def p2():
    return svg(bg() + bamboo(390, 540, 300, w=20) + arrow(400, 222))


def p3():
    b = bg() + shadow(400, 530, 120) + panda(400, 450, 1.0, mood="happy", arms="belly") + chomp(400, 450, 1.0)
    for i, (x, y) in enumerate([(520, 250), (560, 300), (270, 270)]):
        b += q(x, y, "~", 50, PAL["bamboo2"])
    return svg(b)


def p4():
    b = bg() + big_bamboo(470) + shadow(260, 540, 80) + panda(260, 490, 0.55, mood="amazed", arms="up")
    b += arrow(455, 300, -90) + ring(498, 330, 70, 250)
    return svg(b)


def p5():
    b = bg() + big_bamboo(470) + shadow(380, 540, 80) + panda(380, 490, 0.55, mood="sad", arms="open")
    b += nope(200, 220, 70)
    return svg(b)


def p6():
    b = bg() + big_bamboo(640) + shadow(260, 540, 80) + panda(260, 490, 0.55, mood="happy")
    b += stick(450, 480, -10, 100) + arrow(450, 450) + ring(450, 480, 80, 38)
    return svg(b)


def p7():
    b = bg() + big_bamboo(640) + shadow(330, 540, 80) + panda(330, 490, 0.55, mood="happy", arms="belly")
    b += chomp(330, 490, 0.55, 140)
    return svg(b)


def p8():
    b = bg() + big_bamboo(660) + shadow(330, 540, 80) + panda(330, 490, 0.6, mood="happy", arms="belly") + chomp(330, 490, 0.6, 130)
    for i, (x, y, a) in enumerate([(120, 540, 10), (470, 545, -15), (540, 520, 25), (160, 500, -20), (480, 495, 5)]):
        b += stick(x, y, a, 70, "#C8B06A" if i % 2 else None)
    return svg(b)


def p9():
    b = bg() + big_bamboo(660)
    for cx, s in [(90, 0.35), (230, 0.6), (450, 0.95)]:
        b += shadow(cx, 560, 90 * s) + panda(cx, 560 - 84*s, s, mood="amazed", arms="up")
    for x in (150, 320):
        b += f'<path d="M{x} 470 h30" stroke="{RED}" stroke-width="8" stroke-linecap="round"/><path d="M{x+44} 470 l-18 -14 v28 z" fill="{RED}"/>'
    return svg(b)


def p10():
    b = bg() + big_bamboo(660) + shadow(330, 560, 200) + panda(330, 400, 1.55, mood="happy", arms="open")
    return svg(b)


def p11():
    b = bg() + big_bamboo(600) + shadow(330, 560, 200) + panda(330, 400, 1.55, mood="happy", arms="belly")
    b += f'<rect x="200" y="{400-96*1.55+28*1.55-16}" width="500" height="34" rx="16" fill="{PAL["bamboo"]}" transform="rotate(-8 330 {400-96*1.55+28*1.55})"/>'
    return svg(b)


SCENES = [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10, p11]

if __name__ == "__main__":
    d = pathlib.Path(sys.argv[1]) / "img"
    d.mkdir(parents=True, exist_ok=True)
    for i, fn in enumerate(SCENES, 1):
        (d / f"page{i}.svg").write_text(fn(), encoding="utf-8")
    grid = "".join(f'<div>{(d / f"page{i}.svg").read_text(encoding="utf-8")}</div>' for i in range(1, len(SCENES) + 1))
    (d / "_preview.html").write_text(f'<html><style>body{{margin:0;display:grid;grid-template-columns:repeat(4,400px)}}div{{width:400px;height:300px}}svg{{width:100%;height:100%}}</style><body>{grid}</body></html>', encoding="utf-8")
    print("ok", d)
