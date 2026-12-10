"""Build an MP4 'watch-and-listen' version of a story: scenes + narration + bilingual subtitles.

Prereq: audio/pN_lM.wav (tts_all.py) and img/pageN.svg (make_scenes.py).
Usage: python -I tools/make_video.py stories/001_panda_launcher
"""
import json, sys, pathlib, subprocess, re, wave, shutil
sys.stdout.reconfigure(encoding="utf-8")
from PIL import Image, ImageDraw, ImageFont
from pypinyin import pinyin, Style

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
FONT_ZH = r"C:\Windows\Fonts\msyhbd.ttc"
FONT_EN = r"C:\Windows\Fonts\msyh.ttc"
W, H, FPS = 1280, 960, 30
p = pathlib.Path(sys.argv[1])
story = json.load(open(p, encoding="utf-8"))
audio = p.parent / "audio"
build = p.parent / "video"
build.mkdir(exist_ok=True)

def run(a, **kw):
    r = subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace", **kw)
    if r.returncode:
        print(" ".join(map(str, a))[:400]); print(r.stderr[-2500:]); raise SystemExit("failed")
    return r.stdout

def dur(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]).strip())

# ---------- 1. rasterize the 10 scenes in one Edge call ----------
pages_html = (build / "scenes.html").resolve()
body = "".join(f'<div style="width:{W}px;height:{H}px;overflow:hidden">{ (p.parent/"img"/f"page{i}.svg").read_text(encoding="utf-8") }</div>'
               for i in range(1, len(story["pages"]) + 1))
pages_html.write_text(f"<html><head><style>html,body{{margin:0}}div{{width:{W}px;height:{H}px;overflow:hidden}}svg{{width:100%!important;height:100%!important;display:block}}</style></head><body>{body}</body></html>", encoding="utf-8")
sheet = (build / "scenes.png").resolve()
run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--window-size={W},{H*len(story['pages'])}",
     f"--screenshot={sheet}", f"file:///{pages_html.as_posix()}"])
im = Image.open(sheet).convert("RGB")
bg = []
for i in range(len(story["pages"])):
    crop = im.crop((0, i * H, W, (i + 1) * H))
    f = build / f"bg{i+1}.png"; crop.save(f); bg.append(f)

# ---------- 2. subtitles ----------
fz = ImageFont.truetype(FONT_ZH, 54)
fp = ImageFont.truetype(FONT_EN, 27)
fe = ImageFont.truetype(FONT_EN, 26)

from pypinyin import load_phrases_dict
_PH = {"眼睛": "yǎn jing", "耳朵": "ěr duo", "嘴巴": "zuǐ ba", "一只": "yì zhī", "两只": "liǎng zhī",
       "一张": "yì zhāng", "一个": "yí gè", "东西": "dōng xi", "朋友": "péng you", "聪明": "cōng ming",
       "什么": "shén me", "竹子": "zhú zi", "鼻子": "bí zi", **story.get("pinyin_phrases", {})}
load_phrases_dict({k: [[s] for s in v.split()] for k, v in _PH.items()})

def rubypinyin(text):
    return " ".join(s[0] for s in pinyin(text, style=Style.TONE, errors=lambda x: [""]))

def subtitle(text_zh, text_en, out):
    py = rubypinyin(text_zh)
    probe = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    wzh = probe.textlength(text_zh, font=fz); wpy = probe.textlength(py, font=fp); wen = probe.textlength(text_en, font=fe)
    boxw = int(max(wzh, wpy, wen)) + 76
    boxh = 150
    img = Image.new("RGBA", (boxw, boxh), (250, 247, 238, 232))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, boxw - 1, boxh - 1], 26, fill=(250, 247, 238, 232), outline=(210, 200, 180, 255), width=2)
    d.text((boxw / 2, 30), py, font=fp, fill=(138, 106, 46), anchor="mm")
    d.text((boxw / 2, 76), text_zh, font=fz, fill=(26, 25, 23), anchor="mm")
    d.text((boxw / 2, 122), text_en, font=fe, fill=(107, 102, 92), anchor="mm")
    img.save(out)

# ---------- 3. per-page clips ----------
GAP = 0.35       # between lines
PAD = 0.9        # before first / after last line of a page
total = 0.0
clips = []
for pi, page in enumerate(story["pages"], 1):
    # narration for the page: silence + lines (gap) + silence
    parts, timeline, t = [], [], PAD
    for li, line in enumerate(page["lines"], 1):
        wav = audio / f"p{pi}_l{li}.wav"
        d = dur(wav)
        parts.append(wav); timeline.append((t, t + d, line))
        t += d + GAP
    page_dur = t - GAP + PAD
    sil = build / "sil.wav"
    if not sil.exists():
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "1", str(sil)])
    sil_pad = build / "sil_pad.wav"
    if not sil_pad.exists():
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(PAD), str(sil_pad)])
    sil_gap = build / "sil_gap.wav"
    if not sil_gap.exists():
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", str(GAP), str(sil_gap)])
    lst = build / f"a{pi}.txt"
    lines = [str(sil_pad)] + [x for w in parts for x in (str(w), str(sil_gap))] + [str(sil_pad)]
    lst.write_text("".join(f"file '{pathlib.Path(x).resolve().as_posix()}'\n" for x in lines), encoding="utf-8")
    pagewav = build / f"page{pi}.wav"
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(pagewav)])
    if abs(dur(pagewav) - page_dur) > 0.4:
        page_dur = dur(pagewav)

    # subtitle overlays for this page
    overlays = []
    for k, (a, b, line) in enumerate(timeline):
        sub = build / f"s{pi}_{k}.png"
        subtitle(line["zh"], line["en"], sub)
        overlays.append((sub, a, b))

    # video: slow zoom on the still, then the subtitle pngs
    frames = int(page_dur * FPS) + 2
    z = "min(1+0.0006*on,1.10)" if page["anim"] in ("zoomin", "panup", "breathe") else "max(1.10-0.0006*on,1.0)"
    vf = (f"[0:v]zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{H}:fps={FPS},"
          f"setsar=1,format=rgba[v0]")
    last = "v0"
    for k, (sub, a, b) in enumerate(overlays):
        vf += f";[{k+1}:v]format=rgba[o{k}];[{last}][o{k}]overlay=x=(W-w)/2:y=H-h-46:enable='between(t,{a:.2f},{b:.2f})'[v{k+1}]"
        last = f"v{k+1}"
    clip = build / f"clip{pi}.mp4"
    cmd = ["ffmpeg", "-y", "-loop", "1", "-framerate", str(FPS), "-i", str(bg[pi-1])]
    for sub, a, b in overlays:
        cmd += ["-loop", "1", "-framerate", str(FPS), "-i", str(sub)]
    cmd += ["-i", str(pagewav), "-filter_complex", vf, "-map", f"[{last}]", "-map", f"{len(overlays)+1}:a",
            "-t", f"{page_dur:.2f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k", "-ar", "44100", str(clip)]
    run(cmd)
    clips.append(clip)
    print(f"page {pi}: {page_dur:.1f}s, {len(overlays)} subtitles", flush=True)

# ---------- 4. concat ----------
cat = build / "clips.txt"
cat.write_text("".join(f"file '{c.resolve().as_posix()}'\n" for c in clips), encoding="utf-8")
out = p.parent / (re.sub(r"[^a-z0-9]+", "_", story["title_en"].lower()).strip("_") + ".mp4")
run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(cat), "-c", "copy", "-movflags", "+faststart", str(out)])
print(f"\n{out}  {out.stat().st_size/1e6:.1f} MB  {sum(dur(c) for c in clips):.0f}s")
