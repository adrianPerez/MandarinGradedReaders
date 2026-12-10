"""Deterministic level verifier for an Italian story.json (the "check" half of draft -> check -> rewrite).

Tokenizes every line (elisions split: l'acqua -> l' + acqua), lowercases, then reports:
  - token coverage against known forms (vocab.tsv `forms` column + story "free" words + names); targets counted separately
  - every off-list word with its first location
  - per-target occurrence count, matched on any of the target's forms (goal 8+, ideal 10-12), and first page
  - new targets introduced per page, sentence length in words

Usage: python tools/profile_text.py stories/001_il_gatto/story.json [--min-cov 98]
Exit code 1 if coverage (excluding targets) < --min-cov.
No lemmatizer yet: inflected forms must be listed (vocab.tsv `forms`, target "forms"). Add spaCy it_core_news_sm once
stories outgrow hand-listed forms.
"""
import sys, json, re, argparse, pathlib, collections

ROOT = pathlib.Path(__file__).resolve().parent.parent
WORD = re.compile(r"[a-zà-öø-ÿ]+'?", re.I)
FREE = {"ciao", "oh", "ah", "eh", "uh", "wow", "ok", "mmm"}


def tokens(text):
    return [m.group(0).lower() for m in WORD.finditer(text.replace("’", "'"))]


def load_vocab():
    """vocab.tsv: word, forms (comma-separated), en, say, first_seen, encounters, status -> {form: word}."""
    p = ROOT / "vocab.tsv"
    out = {}
    if p.exists():
        for r in p.read_text(encoding="utf-8").splitlines()[1:]:
            c = r.split("\t")
            if len(c) > 1 and c[0].strip():
                for f in [c[0]] + c[1].split(","):
                    if f.strip():
                        out[f.strip().lower()] = c[0]
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("--min-cov", type=float, default=98.0)
    a = ap.parse_args()
    story = json.loads(pathlib.Path(a.story).read_text(encoding="utf-8"))
    tform = {}
    for t in story.get("targets", []):
        for f in [t["word"]] + t.get("forms", []):
            tform[f.lower()] = t["word"]
    vocab = load_vocab()
    free = FREE | {w.lower() for w in story.get("free", [])} | {n.lower() for n in story.get("names", [])}
    known = {f for f in vocab if f not in tform} | free

    total = kn = 0
    tcount, tfirst, off, off_where = collections.Counter(), {}, collections.Counter(), {}
    sent_lens, page_new = [], []
    for pi, page in enumerate(story["pages"], 1):
        intro = set()
        for li, line in enumerate(page["lines"], 1):
            for s in re.split(r"[.!?…]+", line["it"]):
                n = len(tokens(s))
                if n:
                    sent_lens.append(n)
            for w in tokens(line["it"]):
                total += 1
                if w in tform:
                    t = tform[w]
                    tcount[t] += 1
                    if tfirst.setdefault(t, pi) == pi:
                        intro.add(t)
                elif w in known:
                    kn += 1
                else:
                    off[w] += 1
                    off_where.setdefault(w, f"p{pi}l{li}")
        page_new.append(len(intro))

    tgt = sum(tcount.values())
    print(f"vocab.tsv forms {len(vocab)}, free {len(free)}  tokens={total}  targets={tgt}")
    print(f"coverage excl. targets: {100*kn/max(1,total-tgt):.1f}%   incl. targets as unknown: {100*kn/max(1,total):.1f}%   (ER goal >= 98%)")
    print(f"sentences: n={len(sent_lens)}  mean={sum(sent_lens)/max(1,len(sent_lens)):.1f}  max={max(sent_lens, default=0)} words")
    print("new targets per page:", " ".join(map(str, page_new)))
    print("\ntarget          count  first  (goal 8+, ideal 10-12)")
    for t in story.get("targets", []):
        w = t["word"]
        print(f"  {w:<12}{tcount[w]:>5}  p{tfirst.get(w, '-')}{'  <-- too few' if tcount[w] < 8 else ''}")
    if off:
        print("\noff-list words (rewrite, gloss, or promote to target):")
        for w, n in off.most_common():
            print(f"  {w}  x{n}  first {off_where[w]}")
    sys.exit(0 if 100 * kn / max(1, total - tgt) >= a.min_cov else 1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
