# Graded Readers: Mandarin & Italian

Illustrated graded readers for one learner, starting from zero. Each new word is shown in a picture first and repeated
8+ times; stories are leveled against the learner's `vocab.tsv` (and HSK lists for Mandarin). Each story becomes:

- `reader.html`: a self-contained illustrated reader (audio per line, pinyin / say-it respellings on tap, lesson sidebar)
- `<story>.mp4`: a watch-and-listen video with subtitles

**Live site:** https://adrianperez.github.io/MandarinGradedReaders/

## Layout

```
index.html            landing page: lists both series (reads */stories/lessons.js)
.nojekyll             serve files as-is on GitHub Pages
Mandarin/             see Mandarin/README.md
  profile.md vocab.tsv data/ tools/
  stories/lessons.js  lesson list for the sidebars + landing page (written by tools/build_reader.py)
  stories/NNN_slug/   story.json, img/, audio/, reader.html, *.mp4
Italian/              same shape; tools/reader_template.html and tools/make_video.py are generated from the
                      Mandarin versions by tools/make_template.py and tools/make_make_video.py
```

## Publishing a new lesson

1. Build it: `python tools/build_reader.py stories/NNN_slug/story.json` (from the language folder), then `make_video.py`.
   This also rewrites `stories/lessons.js`, so the new lesson shows up in every sidebar and on the landing page.
2. `git add -A && git commit -m "Add <language> NNN" && git push`. GitHub Pages redeploys in about a minute.

Video build intermediates (`stories/*/video/`) are gitignored; `make_video.py` regenerates them.
