"""Build a self-contained HTML graded reader from story.json + audio/*.wav + img/*.png|jpg.

Usage: python -I tools/build_reader.py stories/001_panda_launcher/story.json [-o out.html]
- pinyin per character (pypinyin, tone marks, sandhi off so the written form stays canonical)
- each line's WAV -> mp3 base64 (64 kbps mono)
- page image -> base64
- missing audio/image: placeholder, page still works
"""
import json, sys, pathlib, subprocess, tempfile, base64, re, argparse
sys.stdout.reconfigure(encoding="utf-8")
from pypinyin import pinyin, Style

ap = argparse.ArgumentParser()
ap.add_argument("story")
ap.add_argument("-o", "--out", default=None)
ap.add_argument("--no-audio", action="store_true")
a = ap.parse_args()
p = pathlib.Path(a.story)
story = json.load(open(p, encoding="utf-8"))
out = pathlib.Path(a.out or (p.parent / "reader.html"))

CJK = re.compile(r"[\u3400-\u9fff]")

# pypinyin misses neutral tones in common words and reads measure-word 只 as zhǐ. Fix by phrase.
from pypinyin import load_phrases_dict
PHRASES = {"眼睛": "yǎn jing", "耳朵": "ěr duo", "嘴巴": "zuǐ ba", "一只": "yì zhī", "两只": "liǎng zhī",
           "一张": "yì zhāng", "一个": "yí gè", "东西": "dōng xi", "朋友": "péng you", "聪明": "cōng ming",
           "什么": "shén me", "竹子": "zhú zi", "鼻子": "bí zi"}
PHRASES.update(story.get("pinyin_phrases", {}))
load_phrases_dict({k: [[s] for s in v.split()] for k, v in PHRASES.items()})

def rubify(text):
    """Return HTML with <ruby>char<rt>pinyin</rt></ruby> for hanzi, plain for punctuation."""
    chars = [c for c in text if CJK.match(c)]
    py = pinyin("".join(chars), style=Style.TONE, heteronym=False, errors="default")
    it = iter(py)
    html = []
    for c in text:
        if CJK.match(c):
            syll = next(it, [""])[0]
            html.append(f"<ruby>{c}<rt>{syll}</rt></ruby>")
        else:
            html.append(f'<span class="punct">{c}</span>')
    return "".join(html)

def wav_mp3_b64(wav):
    if not pathlib.Path(wav).exists():
        return None
    tmp = pathlib.Path(tempfile.gettempdir()) / "rd.mp3"
    subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", wav,
                    # TTS WAVs end the instant the voice stops; browsers clip the last ~0.3-0.5 s of an MP3,
                    # so pad 0.6 s of silence to keep the final syllable (also gives a breath between lines).
                    "-af", "apad=pad_dur=0.6",
                    "-ac", "1", "-ar", "24000", "-b:a", "64k", "-f", "mp3", str(tmp)], check=True)
    data = base64.b64encode(tmp.read_bytes()).decode()
    return "data:audio/mpeg;base64," + data

def img_b64(page):
    for ext in (".png", ".jpg", ".jpeg", ".webp"):
        f = p.parent / "img" / f"page{page}{ext}"
        if f.exists():
            mime = "image/png" if ext == ".png" else "image/jpeg"
            return f"data:{mime};base64," + base64.b64encode(f.read_bytes()).decode()
    f = p.parent / "img" / f"page{page}.svg"
    if f.exists():
        return f.read_text(encoding="utf-8")   # inline SVG: keeps it vector + animatable
    return None

pages = []
for pi, page in enumerate(story["pages"], 1):
    lines = []
    for li, line in enumerate(page["lines"], 1):
        lines.append({"zh": rubify(line["zh"]), "plain": line["zh"], "en": line["en"],
                      "sp": line["s"], "audio": None if a.no_audio else wav_mp3_b64(p.parent / "audio" / f"p{pi}_l{li}.wav")})
    pages.append({"img": img_b64(pi), "anim": page.get("anim", "breathe"), "lines": lines})

targets = [{"w": t["word"], "py": t["pinyin"], "en": t["en"]} for t in story["targets"]]
data = {"title": story["title"], "title_en": story["title_en"], "level": story["level"], "blurb": story.get("blurb", ""),
        "targets": targets, "patterns": story["patterns"], "pages": pages, "questions": story["questions"],
        "speakers": {k: v["name"] for k, v in story["speakers"].items()}}

html = (pathlib.Path(__file__).parent / "reader_template.html").read_text(encoding="utf-8")
html = html.replace("__DATA__", json.dumps(data, ensure_ascii=False))
out.write_text(html, encoding="utf-8")
print(f"{out}  {out.stat().st_size/1e6:.1f} MB  pages={len(pages)} audio={sum(1 for pg in pages for l in pg['lines'] if l['audio'])} imgs={sum(1 for pg in pages if pg['img'])}")
