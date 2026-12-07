"""Hand-drawn SVG scenes for story 001 (Panda + missile launcher). One consistent character kit.

Output: img/page1.svg ... page10.svg, 800x600 viewBox.
Usage: python -I tools/make_scenes.py stories/001_panda_launcher
"""
import sys, pathlib

W, H = 800, 600
PAL = dict(
    sky1="#F6E7C6", sky2="#EBD3A6", mount="#8FAE86", mount2="#6E9468", hill="#4F7A55",
    bamboo="#96B45E", bamboo2="#7C9B4C", panda="#F8F4EA", black="#2B2A27", patch="#24231F",
    brass="#C8963E", launcher="#A97E4F", rope="#6B4E32", missile="#4E8A57", nose="#C2503A",
    smoke="#F1EDE3", flame="#E9A23B", shadow="#00000022",
)

def panda(cx, cy, s=1.0, mood="sad", arms="down", flip=False, helmet=False):
    """Giant panda, seated, facing viewer. s=1 -> ~230 px wide."""
    k = s
    if flip:
        g = f'transform="translate({2*cx},0) scale(-1,1)"'
    else:
        g = ""
    # ears
    out = f'<g {g}>'
    out += f'<ellipse cx="{cx-52*k}" cy="{cy-118*k}" rx="{26*k}" ry="{24*k}" fill="{PAL["black"]}"/>'
    out += f'<ellipse cx="{cx+52*k}" cy="{cy-118*k}" rx="{26*k}" ry="{24*k}" fill="{PAL["black"]}"/>'
    # body
    out += f'<ellipse cx="{cx}" cy="{cy}" rx="{92*k}" ry="{78*k}" fill="{PAL["panda"]}"/>'
    out += f'<ellipse cx="{cx}" cy="{cy+22*k}" rx="{62*k}" ry="{48*k}" fill="#EFE8D8"/>'
    # legs
    out += f'<ellipse cx="{cx-46*k}" cy="{cy+62*k}" rx="{30*k}" ry="{22*k}" fill="{PAL["black"]}"/>'
    out += f'<ellipse cx="{cx+46*k}" cy="{cy+62*k}" rx="{30*k}" ry="{22*k}" fill="{PAL["black"]}"/>'
    # head
    hx, hy = cx, cy - 96*k
    out += f'<circle cx="{hx}" cy="{hy}" r="{66*k}" fill="{PAL["panda"]}"/>'
    # eye patches
    for sx in (-1, 1):
        out += (f'<ellipse cx="{hx+sx*26*k}" cy="{hy-2*k}" rx="{15*k}" ry="{20*k}" fill="{PAL["patch"]}" '
                f'transform="rotate({sx*18} {hx+sx*26*k} {hy-2*k})"/>')
    # mouth
    if mood in ("sad", "hungry"):
        # droopy brows
        for sx in (-1, 1):
            out += (f'<path d="M{hx+sx*14*k} {hy-26*k} q{sx*12*k} {-8*k} {sx*24*k} {0}" stroke="{PAL["black"]}" '
                    f'stroke-width="{4*k}" fill="none" stroke-linecap="round" opacity="0"/>')
        out += f'<path d="M{hx-10*k} {hy+30*k} q{10*k} {-10*k} {20*k} {0}" stroke="{PAL["black"]}" stroke-width="{4*k}" fill="none" stroke-linecap="round"/>'
    elif mood == "happy":
        out += f'<path d="M{hx-12*k} {hy+22*k} q{12*k} {14*k} {24*k} {0}" stroke="{PAL["black"]}" stroke-width="{4*k}" fill="none" stroke-linecap="round"/>'
    elif mood == "amazed":
        out += f'<ellipse cx="{hx}" cy="{hy+30*k}" rx="{9*k}" ry="{11*k}" fill="{PAL["black"]}"/>'
    elif mood == "sleepy":
        out += f'<path d="M{hx-9*k} {hy+28*k} h{18*k}" stroke="{PAL["black"]}" stroke-width="{4*k}" stroke-linecap="round"/>'
    else:
        out += f'<path d="M{hx-9*k} {hy+26*k} h{18*k}" stroke="{PAL["black"]}" stroke-width="{4*k}" stroke-linecap="round"/>'
    # eyes
    for sx in (-1, 1):
        ex, ey = hx + sx*26*k, hy - 2*k
        if mood == "happy":
            out += f'<path d="M{ex-8*k} {ey+2*k} q{8*k} {-9*k} {16*k} {0}" stroke="#fff" stroke-width="{4*k}" fill="none" stroke-linecap="round"/>'
        elif mood == "sleepy":
            out += f'<path d="M{ex-8*k} {ey} q{8*k} {5*k} {16*k} {0}" stroke="#fff" stroke-width="{3.5*k}" fill="none" stroke-linecap="round"/>'
        else:
            r = 7*k if mood == "amazed" else 6*k
            out += f'<circle cx="{ex}" cy="{ey}" r="{r}" fill="#fff"/><circle cx="{ex+sx*1.5*k}" cy="{ey}" r="{3.2*k}" fill="#1A1917"/>'
    # nose
    out += f'<path d="M{hx-9*k} {hy+14*k} q{9*k} {8*k} {18*k} 0 q{-9*k} {4*k} {-18*k} 0" fill="{PAL["black"]}"/>'
    # arms
    if arms == "open":
        out += f'<ellipse cx="{cx-84*k}" cy="{cy-24*k}" rx="{22*k}" ry="{34*k}" fill="{PAL["black"]}" transform="rotate(35 {cx-84*k} {cy-24*k})"/>'
        out += f'<ellipse cx="{cx+84*k}" cy="{cy-24*k}" rx="{22*k}" ry="{34*k}" fill="{PAL["black"]}" transform="rotate(-35 {cx+84*k} {cy-24*k})"/>'
    elif arms == "belly":
        out += f'<ellipse cx="{cx-34*k}" cy="{cy+8*k}" rx="{20*k}" ry="{30*k}" fill="{PAL["black"]}" transform="rotate(20 {cx-34*k} {cy+8*k})"/>'
        out += f'<ellipse cx="{cx+34*k}" cy="{cy+8*k}" rx="{20*k}" ry="{30*k}" fill="{PAL["black"]}" transform="rotate(-20 {cx+34*k} {cy+8*k})"/>'
    elif arms == "up":
        out += f'<ellipse cx="{cx-70*k}" cy="{cy-60*k}" rx="{18*k}" ry="{30*k}" fill="{PAL["black"]}" transform="rotate(55 {cx-70*k} {cy-60*k})"/>'
        out += f'<ellipse cx="{cx+70*k}" cy="{cy-60*k}" rx="{18*k}" ry="{30*k}" fill="{PAL["black"]}" transform="rotate(-55 {cx+70*k} {cy-60*k})"/>'
    else:
        out += f'<ellipse cx="{cx-72*k}" cy="{cy+6*k}" rx="{22*k}" ry="{30*k}" fill="{PAL["black"]}" transform="rotate(12 {cx-72*k} {cy+6*k})"/>'
        out += f'<ellipse cx="{cx+72*k}" cy="{cy+6*k}" rx="{22*k}" ry="{30*k}" fill="{PAL["black"]}" transform="rotate(-12 {cx+72*k} {cy+6*k})"/>'
    if helmet:
        out += f'<path d="M{hx-52*k} {hy-34*k} a{52*k} {40*k} 0 0 1 {104*k} 0" fill="#7FB3C8" stroke="#3D6B7E" stroke-width="{4*k}"/>'
        out += f'<rect x="{hx-56*k}" y="{hy-38*k}" width="{112*k}" height="{10*k}" rx="{5*k}" fill="{PAL["brass"]}"/>'
        out += f'<ellipse cx="{hx-20*k}" cy="{hy-58*k}" rx="{12*k}" ry="{9*k}" fill="#BCE3F2" opacity=".8"/>'
        out += f'<ellipse cx="{hx+20*k}" cy="{hy-58*k}" rx="{12*k}" ry="{9*k}" fill="#BCE3F2" opacity=".8"/>'
    out += "</g>"
    return out

def girl(cx, cy, s=0.72, arms="point", holding=None):
    """Yuanyuan: slim panda girl with brass goggles. s=1 -> ~150 px tall head-to-toe."""
    k = s
    out = f'<g>'
    # ears
    out += f'<circle cx="{cx-30*k}" cy="{cy-150*k}" r="{15*k}" fill="{PAL["black"]}"/>'
    out += f'<circle cx="{cx+30*k}" cy="{cy-150*k}" r="{15*k}" fill="{PAL["black"]}"/>'
    # body (slim)
    out += f'<ellipse cx="{cx}" cy="{cy-56*k}" rx="{40*k}" ry="{52*k}" fill="{PAL["panda"]}"/>'
    # tabard
    out += f'<path d="M{cx-28*k} {cy-96*k} h{56*k} l{-8*k} {70*k} h{-40*k} z" fill="#3E7C63" opacity=".9"/>'
    # legs
    out += f'<rect x="{cx-24*k}" y="{cy-16*k}" width="{16*k}" height="{24*k}" rx="{8*k}" fill="{PAL["black"]}"/>'
    out += f'<rect x="{cx+8*k}" y="{cy-16*k}" width="{16*k}" height="{24*k}" rx="{8*k}" fill="{PAL["black"]}"/>'
    # head
    hx, hy = cx, cy - 128*k
    out += f'<circle cx="{hx}" cy="{hy}" r="{44*k}" fill="{PAL["panda"]}"/>'
    for sx in (-1, 1):
        out += (f'<ellipse cx="{hx+sx*17*k}" cy="{hy}" rx="{9*k}" ry="{12*k}" fill="{PAL["patch"]}" '
                f'transform="rotate({sx*18} {hx+sx*17*k} {hy})"/>')
        out += f'<circle cx="{hx+sx*17*k}" cy="{hy}" r="{4*k}" fill="#fff"/><circle cx="{hx+sx*17*k+sx*k}" cy="{hy}" r="{2.2*k}" fill="#1A1917"/>'
    out += f'<path d="M{hx-6*k} {hy+16*k} q{6*k} {7*k} {12*k} 0" stroke="{PAL["black"]}" stroke-width="{3*k}" fill="none" stroke-linecap="round"/>'
    out += f'<ellipse cx="{hx}" cy="{hy+9*k}" rx="{5*k}" ry="{4*k}" fill="{PAL["black"]}"/>'
    # goggles on forehead
    out += f'<rect x="{hx-42*k}" y="{hy-40*k}" width="{84*k}" height="{8*k}" rx="{4*k}" fill="{PAL["rope"]}"/>'
    out += f'<circle cx="{hx-16*k}" cy="{hy-44*k}" r="{13*k}" fill="{PAL["brass"]}" stroke="#8F6A2B" stroke-width="{3*k}"/>'
    out += f'<circle cx="{hx+16*k}" cy="{hy-44*k}" r="{13*k}" fill="{PAL["brass"]}" stroke="#8F6A2B" stroke-width="{3*k}"/>'
    out += f'<circle cx="{hx-16*k}" cy="{hy-44*k}" r="{7*k}" fill="#BCE3F2"/><circle cx="{hx+16*k}" cy="{hy-44*k}" r="{7*k}" fill="#BCE3F2"/>'
    # arms
    if arms == "point":
        out += f'<path d="M{cx+22*k} {cy-86*k} L{cx+58*k} {cy-128*k}" stroke="{PAL["black"]}" stroke-width="{14*k}" stroke-linecap="round"/>'
        out += f'<circle cx="{cx+60*k}" cy="{cy-130*k}" r="{8*k}" fill="{PAL["black"]}"/>'
        out += f'<path d="M{cx-22*k} {cy-86*k} q{-12*k} {30*k} {-4*k} {48*k}" stroke="{PAL["black"]}" stroke-width="{14*k}" fill="none" stroke-linecap="round"/>'
    elif arms == "present":
        out += f'<path d="M{cx+22*k} {cy-86*k} L{cx+52*k} {cy-66*k}" stroke="{PAL["black"]}" stroke-width="{14*k}" stroke-linecap="round"/>'
        out += f'<path d="M{cx-22*k} {cy-86*k} L{cx-56*k} {cy-96*k}" stroke="{PAL["black"]}" stroke-width="{14*k}" stroke-linecap="round"/>'
    elif arms == "cheeks":
        out += f'<path d="M{cx+22*k} {cy-86*k} L{cx+38*k} {cy-126*k}" stroke="{PAL["black"]}" stroke-width="{14*k}" stroke-linecap="round"/>'
        out += f'<path d="M{cx-22*k} {cy-86*k} L{cx-38*k} {cy-126*k}" stroke="{PAL["black"]}" stroke-width="{14*k}" stroke-linecap="round"/>'
        out += f'<circle cx="{cx+40*k}" cy="{cy-128*k}" r="{7*k}" fill="{PAL["black"]}"/><circle cx="{cx-40*k}" cy="{cy-128*k}" r="{7*k}" fill="{PAL["black"]}"/>'
    if holding == "wrench":
        out += (f'<g transform="translate({cx+56*k},{cy-70*k}) rotate(20)"><rect x="0" y="-4" width="{46*k}" height="{9*k}" rx="4" fill="#B9BEC4"/>'
                f'<path d="M{44*k} -10 l12 6 -12 6" fill="none" stroke="#B9BEC4" stroke-width="{8*k}" stroke-linejoin="round"/></g>')
    out += "</g>"
    return out

def bamboo(x, y, h, w=14, sway=0):
    seg = 26
    out = ""
    for yy in range(0, h, seg):
        out += f'<rect x="{x}" y="{y-h+yy}" width="{w}" height="{seg-2}" rx="4" fill="{PAL["bamboo"] if (yy//seg)%2 else PAL["bamboo2"]}"/>'
    for i in range(3):
        ly = y - h + 20 + i*34
        side = -1 if i % 2 else 1
        out += (f'<path d="M{x+w/2} {ly} q{side*40} {-8} {side*62} {10}" stroke="{PAL["bamboo2"]}" stroke-width="3" fill="none"/>')
        for j in range(3):
            out += f'<ellipse cx="{x+w/2+side*(26+j*16)}" cy="{ly-6+j*2}" rx="14" ry="5" fill="{PAL["bamboo"]}" transform="rotate({side*-20} {x+w/2+side*(26+j*16)} {ly-6+j*2})"/>'
    return out

def stump(x, y, h=26):
    return (f'<ellipse cx="{x}" cy="{y}" rx="18" ry="7" fill="#8C7A57"/>'
            f'<path d="M{x-16} {y} v{-h} a16 7 0 0 1 32 0 v{h}" fill="#A48C63"/>'
            f'<ellipse cx="{x}" cy="{y-h}" rx="16" ry="7" fill="#C9B589"/>')

def launcher(x, y, s=1.0, angle=-18):
    k = s
    out = f'<g transform="translate({x},{y}) scale({k})">'
    # wheels
    out += f'<circle cx="-70" cy="26" r="26" fill="none" stroke="#7C5C38" stroke-width="10"/><circle cx="90" cy="26" r="26" fill="none" stroke="#7C5C38" stroke-width="10"/>'
    # base
    out += f'<rect x="-90" y="-6" width="190" height="26" rx="8" fill="{PAL["launcher"]}"/>'
    # bamboo rafters
    out += f'<path d="M-60 0 L0 -80 L60 0" stroke="{PAL["launcher"]}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    # rope
    out += f'<path d="M-60 0 L0 -80 M60 0 L0 -80" stroke="{PAL["rope"]}" stroke-width="3" stroke-dasharray="6 5"/>'
    out += f'<rect x="-18" y="-96" width="36" height="18" rx="6" fill="{PAL["rope"]}"/>'
    # rail
    out += f'<g transform="rotate({angle} 0 -96)">'
    out += f'<rect x="-16" y="-190" width="32" height="100" rx="10" fill="#8C6B45"/>'
    out += "</g>"
    out += "</g>"
    return out

def missile(x, y, s=1.0, angle=0, flame=False):
    k = s
    out = f'<g transform="translate({x},{y}) rotate({angle}) scale({k})">'
    if flame:
        out += f'<path d="M0 24 l-12 24 q12 10 24 0 z" fill="{PAL["flame"]}"/><path d="M0 34 l-6 14 q6 6 12 0 z" fill="#F6D37A"/>'
    out += f'<rect x="-16" y="-70" width="32" height="100" rx="14" fill="{PAL["missile"]}"/>'
    out += f'<path d="M-16 -60 q16 -34 32 0 z" fill="{PAL["nose"]}"/>'
    out += f'<path d="M-16 6 l-16 22 v-22 z" fill="#3E7248"/><path d="M16 6 l16 22 v-22 z" fill="#3E7248"/>'
    out += f'<rect x="-16" y="-30" width="32" height="7" fill="#3E7248" opacity=".8"/>'
    out += f'<circle cx="0" cy="-46" r="6" fill="#CFE7D3" stroke="#3E7248" stroke-width="2"/>'
    out += "</g>"
    return out

def sky(mount=True, bamboo_forest=True, mist=True):
    out = (f'<rect width="{W}" height="{H}" fill="url(#skyg)"/>'
           f'<circle cx="640" cy="110" r="54" fill="#F7DE9E" opacity=".9"/>')
    if mount:
        out += f'<path d="M0 380 L140 190 L230 300 L330 150 L470 360 Z" fill="{PAL["mount2"]}" opacity=".85"/>'
        out += f'<path d="M300 400 L470 210 L600 330 L720 180 L800 300 L800 460 L300 460 Z" fill="{PAL["mount"]}" opacity=".9"/>'
    out += f'<rect x="0" y="400" width="{W}" height="200" fill="{PAL["hill"]}"/>'
    out += f'<ellipse cx="200" cy="410" rx="300" ry="40" fill="#5A8760" opacity=".7"/>'
    if bamboo_forest:
        for i, (x, h) in enumerate([(40, 300), (110, 260), (700, 320), (760, 270), (660, 240)]):
            out += bamboo(x, 470, h)
    if mist:
        out += f'<ellipse cx="400" cy="430" rx="460" ry="46" fill="#F6EFD9" opacity=".35"/>'
    return out

def svg(body, extra_defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<defs><linearGradient id="skyg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{PAL["sky1"]}"/><stop offset="1" stop-color="{PAL["sky2"]}"/></linearGradient>{extra_defs}</defs>'
            f'{body}</svg>')

def scene1():
    b = sky(bamboo_forest=False)
    for x in (90, 200, 330, 470, 600, 720):
        b += stump(x, 490 + (x % 3) * 10)
    b += f'<ellipse cx="400" cy="520" rx="150" ry="20" fill="{PAL["shadow"]}"/>'
    b += panda(400, 420, 1.15, mood="sad", arms="belly")
    return svg(b)

def scene2():
    b = sky(bamboo_forest=False)
    for x in (90, 200, 330, 470, 600, 720):
        b += stump(x, 490 + (x % 3) * 10)
    b += f'<ellipse cx="400" cy="520" rx="150" ry="20" fill="{PAL["shadow"]}"/>'
    b += panda(400, 420, 1.15, mood="free", arms="open")
    b += f'<path d="M400 300 q0 -40 0 -60" stroke="#7A6A4A" stroke-width="3" fill="none" stroke-dasharray="6 6"/>'
    return svg(b)

def scene3():
    b = (f'<rect width="{W}" height="{H}" fill="url(#skyg)"/>'
         f'<circle cx="120" cy="90" r="40" fill="#F7DE9E" opacity=".9"/>')
    # big mountain
    b += f'<path d="M60 600 L400 120 L740 600 Z" fill="#7C9A74"/>'
    b += f'<path d="M400 120 L520 300 L400 600 L300 300 Z" fill="#6E8C68" opacity=".65"/>'
    # bamboo on the summit, standing on the upper slopes
    summit = lambda x: 120 + abs(x - 400) * (480 / 340)  # y on the mountain edge
    for x, h in [(330, 110), (365, 140), (400, 150), (435, 140), (470, 110), (300, 80), (500, 80)]:
        b += bamboo(x, summit(x) + 6, h, w=9)
    b += f'<ellipse cx="400" cy="200" rx="150" ry="18" fill="{PAL["bamboo"]}" opacity=".35"/>'
    # panda at foot
    b += panda(400, 545, 0.42, mood="sad", arms="down")
    b += f'<ellipse cx="400" cy="580" rx="60" ry="10" fill="{PAL["shadow"]}"/>'
    # sweat drop
    b += f'<path d="M470 470 q10 16 0 22 q-10 -6 0 -22" fill="#9CC8DE"/>'
    return svg(b)

def tarp(cx, cy, s=1.0):
    k = s
    return (f'<path d="M{cx-120*k} {cy} q{30*k} {-110*k} {120*k} {-118*k} q{90*k} {8*k} {120*k} {118*k} z" fill="#7FA88A"/>'
            f'<path d="M{cx-60*k} {cy} q{10*k} {-80*k} {60*k} {-88*k}" stroke="#6B9276" stroke-width="{3*k}" fill="none"/>'
            f'<path d="M{cx+50*k} {cy} q{5*k} {-70*k} {-10*k} {-84*k}" stroke="#6B9276" stroke-width="{3*k}" fill="none"/>')

def scene4():
    b = sky(bamboo_forest=True)
    b += tarp(250, 470, 0.8)
    b += f'<ellipse cx="250" cy="500" rx="130" ry="18" fill="{PAL["shadow"]}"/>'
    b += girl(600, 500, 0.9, arms="present", holding="wrench")
    b += panda(160, 430, 0.8, mood="free", arms="down")
    b += f'<text x="640" y="300" font-size="26" fill="#C2503A">? ? ?</text>'
    return svg(b)

def scene5():
    b = sky(bamboo_forest=False)
    b += f'<ellipse cx="420" cy="500" rx="200" ry="24" fill="{PAL["shadow"]}"/>'
    b += launcher(400, 470, 1.0, -22)
    b += missile(356, 288, 0.85, angle=-22)
    b += girl(650, 495, 0.78, arms="present")
    b += panda(120, 430, 0.78, mood="amazed", arms="up")
    return svg(b)

def scene6():
    b = sky(bamboo_forest=True)
    # distant mountain with bamboo
    b += f'<path d="M420 430 L640 170 L800 430 Z" fill="#7C9A74" opacity=".9"/>'
    for x, h in [(600, 70), (640, 90), (680, 66)]:
        b += bamboo(x, 300 + (700 - x) // 6, h, w=8)
    b += girl(300, 500, 0.95, arms="point")
    # blueprint
    b += f'<g transform="translate(120,250) rotate(-6)"><rect width="180" height="130" rx="6" fill="#DDE9F2" stroke="#8FA9BC" stroke-width="2"/>'
    b += f'<path d="M20 100 q50 -60 90 -10" stroke="#6E8FA6" stroke-width="2" fill="none" stroke-dasharray="5 4"/>'
    b += f'<path d="M110 90 l14 -6 -4 15 z" fill="#6E8FA6"/></g>'
    b += panda(600, 500, 0.72, mood="happy", arms="up")
    return svg(b)

def scene7():
    b = sky(bamboo_forest=False)
    b += f'<rect width="{W}" height="{H}" fill="#E9DCC0" opacity=".35"/>'
    b += launcher(300, 480, 1.0, -55)
    # smoke burst
    for dx, dy, r in [(-20, -10, 46), (30, -30, 34), (-60, -40, 30), (70, 0, 28), (10, 10, 40)]:
        b += f'<circle cx="{300+dx}" cy="{470+dy}" r="{r}" fill="#F3EEE1" opacity=".92"/>'
    b += f'<circle cx="300" cy="465" r="22" fill="{PAL["flame"]}"/><circle cx="300" cy="465" r="12" fill="#F6D37A"/>'
    b += missile(560, 200, 1.05, angle=28, flame=True)
    b += girl(120, 505, 0.75, arms="cheeks")
    b += panda(680, 470, 0.65, mood="amazed", arms="up")
    # motion streaks
    for i, (x, y) in enumerate([(430, 340), (470, 300), (410, 390)]):
        b += f'<path d="M{x} {y} l60 -24" stroke="#fff" stroke-width="5" opacity=".7" stroke-linecap="round"/>'
    return svg(b)

def scene8():
    b = sky(bamboo_forest=True)
    b += f'<ellipse cx="430" cy="520" rx="260" ry="26" fill="{PAL["shadow"]}"/>'
    # missile lying on its side, nose left, hatch open on top
    b += f'<g transform="translate(420,455) rotate(-8)">'
    b += f'<rect x="-140" y="-38" width="280" height="76" rx="38" fill="{PAL["missile"]}"/>'
    b += f'<path d="M-140 -38 q-52 38 0 76 z" fill="{PAL["nose"]}"/>'
    b += f'<path d="M140 -30 l34 -26 v56 l-34 -30 z" fill="#3E7248"/>'
    b += f'<rect x="-60" y="-38" width="24" height="12" rx="6" fill="#3E7248"/>'
    b += f'<rect x="60" y="-38" width="24" height="12" rx="6" fill="#3E7248"/>'
    # open hatch
    b += f'<path d="M-40 -38 l10 -34 h90 l10 34 z" fill="#2F4F3A"/>'
    b += "</g>"
    # bamboo bursting out of the hatch
    for dx, ang, h in [(-10, -28, 150), (20, -8, 170), (55, 14, 150), (85, 34, 130)]:
        b += f'<g transform="translate({420+dx},{420}) rotate({ang})">'
        b += f'<rect x="-8" y="{-h}" width="16" height="{h}" rx="6" fill="{PAL["bamboo"]}"/>'
        b += f'<rect x="-8" y="{-h}" width="16" height="10" rx="4" fill="{PAL["bamboo2"]}"/>'
        b += f'<path d="M0 {-h+20} q34 -10 54 4" stroke="{PAL["bamboo2"]}" stroke-width="3" fill="none"/>'
        b += f'<ellipse cx="34" cy="{-h+14}" rx="16" ry="6" fill="{PAL["bamboo"]}" transform="rotate(-25 34 {-h+14})"/>'
        b += f'<path d="M0 {-h+70} q-34 -10 -54 4" stroke="{PAL["bamboo2"]}" stroke-width="3" fill="none"/>'
        b += f'<ellipse cx="-34" cy="{-h+64}" rx="16" ry="6" fill="{PAL["bamboo"]}" transform="rotate(25 -34 {-h+64})"/>'
        b += "</g>"
    # loose stalks on the ground
    for x, y, ang in [(250, 520, 4), (620, 528, -6), (540, 540, 12)]:
        b += f'<rect x="{x}" y="{y}" width="150" height="14" rx="7" fill="{PAL["bamboo"]}" transform="rotate({ang} {x} {y})"/>'
    b += girl(710, 500, 0.62, arms="up")
    b += panda(110, 455, 0.55, mood="amazed", arms="up")
    return svg(b)

def scene9():
    b = sky(bamboo_forest=True)
    # pile
    for i in range(7):
        x = 220 + i * 60
        b += f'<rect x="{x}" y="{480 - (i % 3) * 18}" width="140" height="16" rx="8" fill="{PAL["bamboo"] if i%2 else "#C8B06A"}" transform="rotate({-8 + i*3} {x} 480)"/>'
    b += f'<ellipse cx="400" cy="530" rx="220" ry="26" fill="{PAL["shadow"]}"/>'
    b += panda(400, 430, 1.0, mood="happy", arms="belly")
    # bamboo in hand
    b += f'<rect x="300" y="430" width="150" height="18" rx="9" fill="{PAL["bamboo"]}" transform="rotate(-30 300 430)"/>'
    b += girl(680, 500, 0.66, arms="present")
    return svg(b)

def scene10():
    b = sky(bamboo_forest=True)
    b += f'<ellipse cx="400" cy="520" rx="210" ry="24" fill="{PAL["shadow"]}"/>'
    b += launcher(400, 480, 1.0, -70)
    # panda sitting on the rail
    b += panda(400, 300, 0.62, mood="happy", arms="up", helmet=True)
    b += girl(640, 505, 0.72, arms="cheeks")
    # countdown numbers
    b += f'<g font-family="Arial Black, Arial" font-weight="900">'
    b += f'<text x="120" y="180" font-size="58" fill="#C2503A">3</text>'
    b += f'<text x="120" y="260" font-size="58" fill="#C2503A" opacity=".85">2</text>'
    b += f'<text x="120" y="340" font-size="58" fill="#C2503A" opacity=".6">1</text></g>'
    return svg(b)

SCENES = [scene1, scene2, scene3, scene4, scene5, scene6, scene7, scene8, scene9, scene10]

if __name__ == "__main__":
    d = pathlib.Path(sys.argv[1]) / "img"
    d.mkdir(parents=True, exist_ok=True)
    for i, fn in enumerate(SCENES, 1):
        f = d / f"page{i}.svg"
        f.write_text(fn(), encoding="utf-8")
        print(f)
