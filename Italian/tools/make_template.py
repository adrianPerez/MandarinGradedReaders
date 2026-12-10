"""Copy ../Mandarin/tools/reader_template.html -> tools/reader_template.html with Italian labels/fonts.
Re-run after improving the Mandarin reader to pull the changes over. Fails loudly if an anchor moved."""
import pathlib, sys
here = pathlib.Path(__file__).resolve().parent
src = (here.parent.parent / "Mandarin" / "tools" / "reader_template.html").read_text(encoding="utf-8")
SUBS = [
    ('<html lang="zh-CN">', '<html lang="it">'),
    (".zh{font-family:var(--han);font-size:clamp(1.3rem,4.2vh,2.2rem);line-height:1.75;letter-spacing:.04em}",
     ".zh{font-family:var(--font);font-size:clamp(1.3rem,4.2vh,2.2rem);line-height:1.9;letter-spacing:.01em}"),
    (".punct{font-family:var(--han)}", ".punct{font-family:var(--font);white-space:pre-wrap}"),
    ("rt{font-family:var(--font);font-size:.48em;", "rt{font-family:var(--font);font-size:.42em;"),
    ('title="Show all pinyin (hover or tap a word to peek)">Pinyin</button>',
     'title="Show how to say every word (hover or tap a word to peek)">Say it</button>'),
    ("· Mandarin reader`", "· Italian reader`"),
    ("const doneKey = 'mzh-done';", "const doneKey = 'mit-done';"),   # same origin on GitHub Pages: keep ✓s apart
    ("· Mandarin A1</small>", "· Italian A1</small>"),
    ("--han:\"Microsoft YaHei\",\"PingFang SC\",\"Noto Sans SC\",var(--font);", "--han:var(--font);"),
]
for old, new in SUBS:
    if old not in src:
        sys.exit(f"anchor not found: {old[:70]}")
    src = src.replace(old, new)
(here / "reader_template.html").write_text(src, encoding="utf-8")
print("ok", here / "reader_template.html")
