"""SVG scenes for story 003 (我的竹子呢？ Where's My Bamboo). One character: Pangpang, indoors.

Usage: python tools/scenes_003.py stories/003_where_is_my_bamboo
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from make_scenes import PAL, panda, svg, bamboo
from scenes_002 import pile, shadow, q

RED = "#C2503A"
WOOD, WOOD2 = "#A8784A", "#8A5E36"


def room(night=False):
    o = f'<rect width="800" height="600" fill="#F1E2C2"/>'
    for x in range(0, 800, 80):  # wallpaper stripes
        o += f'<rect x="{x}" y="0" width="40" height="430" fill="#EBD8B2" opacity=".6"/>'
    sky = "#2E3A5C" if night else "#CFE3EA"
    o += f'<rect x="560" y="70" width="180" height="150" rx="8" fill="{sky}" stroke="{WOOD2}" stroke-width="10"/>'
    if night:
        o += '<circle cx="700" cy="110" r="22" fill="#F7DE9E"/>'
    else:
        o += f'<path d="M565 215 L620 140 L660 185 L700 130 L735 215 Z" fill="{PAL["mount"]}"/>'
    o += f'<path d="M650 75 V215 M565 145 H735" stroke="{WOOD2}" stroke-width="6"/>'
    o += f'<rect x="0" y="430" width="800" height="170" fill="#C9A27A"/>'
    for x in range(0, 800, 120):
        o += f'<path d="M{x} 430 V600" stroke="#B48C64" stroke-width="3"/>'
    o += f'<rect x="0" y="422" width="800" height="12" fill="{WOOD2}"/>'
    return o


def cup(x, y, s=1.0):
    k = s
    o = f'<path d="M{x-50*k} {y-150*k} L{x+50*k} {y-150*k} L{x+40*k} {y} L{x-40*k} {y} Z" fill="#E8F4F8" fill-opacity=".7" stroke="#7FA9B8" stroke-width="{4*k}"/>'
    o += f'<path d="M{x-45*k} {y-100*k} L{x+45*k} {y-100*k} L{x+40*k} {y} L{x-40*k} {y} Z" fill="#7FC3DE" opacity=".8"/>'
    o += f'<path d="M{x+50*k} {y-120*k} q{40*k} {10*k} 0 {70*k}" stroke="#7FA9B8" stroke-width="{8*k}" fill="none"/>'
    o += f'<ellipse cx="{x-20*k}" cy="{y-80*k}" rx="{6*k}" ry="{20*k}" fill="#fff" opacity=".6"/>'
    return o


def tv(x, y):
    o = f'<rect x="{x-20}" y="{y-20}" width="40" height="40" fill="#555"/><rect x="{x-60}" y="{y+16}" width="120" height="10" rx="5" fill="#444"/>'
    o += f'<rect x="{x-140}" y="{y-200}" width="280" height="185" rx="14" fill="#333"/>'
    o += f'<rect x="{x-126}" y="{y-186}" width="252" height="157" rx="6" fill="#3A5873"/>'
    o += f'<path d="M{x-110} {y-170} l60 0" stroke="#fff" stroke-width="6" opacity=".25" stroke-linecap="round"/>'
    return o


def apple(x, y, r=24):
    return (f'<circle cx="{x-r*0.35}" cy="{y}" r="{r}" fill="#D2483A"/><circle cx="{x+r*0.35}" cy="{y}" r="{r}" fill="#C23E31"/>'
            f'<path d="M{x} {y-r} q2 -14 8 -18" stroke="#6B4E32" stroke-width="4" fill="none"/>'
            f'<ellipse cx="{x+14}" cy="{y-r-10}" rx="12" ry="6" fill="{PAL["bamboo"]}" transform="rotate(-25 {x+14} {y-r-10})"/>')


def clothes(x, y):
    cols = ["#5D8FB8", "#E0A84B", "#B5655B", "#8DB37A"]
    o = ""
    for i, c in enumerate(cols):
        dx, dy = (i - 1.5) * 70, -(i % 2) * 30
        o += (f'<path d="M{x+dx-60} {y+dy} q10 -60 40 -70 l20 12 l20 -12 q30 10 40 70 z" fill="{c}" '
              f'transform="rotate({(i-1.5)*14} {x+dx} {y+dy})"/>')
    return o


def book(x, y, s=1.0, pic=True):
    k = s
    o = f'<path d="M{x} {y} L{x-170*k} {y-20*k} L{x-170*k} {y-200*k} L{x} {y-180*k} Z" fill="#FBF7EC" stroke="#8C7A57" stroke-width="4"/>'
    o += f'<path d="M{x} {y} L{x+170*k} {y-20*k} L{x+170*k} {y-200*k} L{x} {y-180*k} Z" fill="#FBF7EC" stroke="#8C7A57" stroke-width="4"/>'
    o += f'<path d="M{x} {y-180*k} V{y}" stroke="#8C7A57" stroke-width="5"/>'
    for i in range(5):
        o += f'<path d="M{x-150*k} {y-160*k+i*26*k} L{x-30*k} {y-150*k+i*26*k}" stroke="#BBB" stroke-width="4"/>'
    if pic:
        o += f'<g transform="translate({x+40*k},{y-30*k}) scale({0.42*k})">{bamboo(0, 0, 300)}{bamboo(130, 20, 260)}</g>'
    return o


def chair(x, y, bamboo_on=True, peek=False):
    o = f'<rect x="{x-110}" y="{y-260}" width="22" height="260" fill="{WOOD2}"/><rect x="{x+88}" y="{y-260}" width="22" height="260" fill="{WOOD2}"/>'
    o += f'<rect x="{x-110}" y="{y-260}" width="220" height="24" rx="8" fill="{WOOD}"/><rect x="{x-110}" y="{y-200}" width="220" height="16" rx="6" fill="{WOOD}"/>'
    o += f'<rect x="{x-80}" y="{y-120}" width="18" height="120" fill="{WOOD2}"/><rect x="{x+62}" y="{y-120}" width="18" height="120" fill="{WOOD2}"/>'
    seat = f'<rect x="{x-125}" y="{y-135}" width="250" height="26" rx="8" fill="{WOOD}"/>'
    if bamboo_on and not peek:
        seat += pile(x - 10, y - 150, 4, 40)
    return o + seat


def ends(x, y):
    """Bamboo tips poking out from under a seated panda (the visual clue)."""
    return (f'<rect x="{x-150}" y="{y}" width="50" height="14" rx="7" fill="{PAL["bamboo"]}" transform="rotate(-6 {x-150} {y})"/>'
            f'<rect x="{x+100}" y="{y-4}" width="56" height="14" rx="7" fill="#C8B06A" transform="rotate(8 {x+100} {y})"/>')


def thought(x, y, inner):
    return (f'<circle cx="{x-90}" cy="{y+90}" r="10" fill="#fff"/><circle cx="{x-60}" cy="{y+60}" r="16" fill="#fff"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="110" ry="70" fill="#fff"/>{inner}')


def p1():
    return svg(room() + shadow(400, 545, 110) + panda(400, 470, 0.85, mood="happy"))


def p2():
    b = room() + shadow(330, 545, 110) + panda(330, 470, 0.85, mood="sad", arms="belly")
    b += thought(560, 300, pile(560, 300, 4, 30) + q(640, 300, "?", 50))
    return svg(b)


def p3():
    b = room() + shadow(400, 545, 110) + panda(400, 470, 0.85, mood="amazed", arms="up")
    for x, y, s in [(200, 260, 60), (580, 230, 70), (650, 380, 46), (150, 400, 44)]:
        b += q(x, y, "?", s)
    for dx in (-1, 1):
        b += f'<path d="M{400+dx*130} 360 q{dx*20} -20 {dx*40} 0 M{400+dx*140} 400 q{dx*20} -20 {dx*40} 0" stroke="{WOOD2}" stroke-width="5" fill="none"/>'
    return svg(b)


def p4():
    b = room() + shadow(560, 545, 100) + panda(560, 470, 0.8, mood="amazed", arms="open")
    b += shadow(290, 545, 90) + cup(290, 540, 1.5) + q(240, 230, "?", 60)
    return svg(b)


def p5():
    b = room() + shadow(470, 545, 100) + panda(470, 470, 0.8, mood="sad", arms="up")
    b += tv(300, 520) + q(560, 220, "!", 60) + q(610, 260, "!", 46)
    return svg(b)


def p6():
    b = room() + shadow(260, 545, 100) + clothes(270, 560)
    b += shadow(560, 545, 100) + panda(560, 470, 0.8, mood="free", arms="open") + apple(420, 260, 30)
    b += f'<path d="M430 300 L470 370" stroke="{RED}" stroke-width="4" stroke-dasharray="8 6"/>'
    return svg(b)


def p7():
    b = room() + shadow(560, 545, 100) + panda(570, 470, 0.8, mood="amazed", arms="open")
    b += book(280, 520, 1.1) + q(450, 220, "!", 60)
    return svg(b)


def p8():
    b = room(night=False) + shadow(400, 560, 140) + chair(400, 560, peek=True)
    b += panda(400, 345, 0.8, mood="sleepy", arms="belly") + ends(400, 418)
    return svg(b)


def p9():
    b = room() + shadow(400, 560, 140) + chair(400, 560)
    b += f'<ellipse cx="400" cy="415" rx="150" ry="40" fill="none" stroke="#E5A93C" stroke-width="7" opacity=".9"/>'
    b += panda(620, 300, 0.6, mood="amazed", arms="up") + q(520, 160, "!", 64)
    return svg(b)


def p10():
    b = room() + shadow(400, 545, 110) + pile(570, 535, 4, 40) + panda(400, 470, 0.85, mood="happy", arms="belly")
    b += f'<rect x="330" y="400" width="140" height="16" rx="8" fill="{PAL["bamboo"]}" transform="rotate(-12 400 408)"/>'
    return svg(b)


def p11():
    b = room(night=True) + '<rect width="800" height="600" fill="#1A1917" opacity=".25"/>'
    b += shadow(400, 545, 110) + panda(400, 470, 0.85, mood="sleepy", arms="belly")
    for i, (x, y, s) in enumerate([(500, 300, 30), (540, 255, 40), (590, 200, 52)]):
        b += q(x, y, "Z", s, "#F7DE9E")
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
