"""Deterministic level verifier for a Mandarin story.json (the "check" half of the draft -> check -> rewrite loop).

Segments every line with jieba, then reports:
  - token coverage against: HSK list + learner's vocab.tsv + proper names  (targets counted separately)
  - every off-list word (rewrite these, or add them as targets / glossed words)
  - per-target occurrence count (goal: 8+ per story, 10-12 ideal), and first page
  - characters outside the known character set
  - sentence length in characters (max / mean) and new-target density per page

Usage:
  python tools/profile_text.py stories/002b_robot_face_easy/story.json [--hsk old:1] [--hsk new:2] [--min-cov 98]
HSK lists live in data/hsk_{old,new}_{N}.json (drkameleon/complete-hsk-vocabulary; old = HSK 2.0, new = 2021 GF 0025-2021).
Levels are cumulative: --hsk old:2 loads old_1 + old_2.
Exit code 1 if coverage (excluding targets) < --min-cov, so it can gate a pipeline.
"""
import sys, json, re, argparse, pathlib, collections, logging

import jieba
jieba.setLogLevel(logging.WARNING)

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUNCT = re.compile(r"^[\s\W…—，。！？、：；“”‘’（）《》·~]+$")
HAN = re.compile(r"[一-鿿]")
# Interjections / onomatopoeia that never count against the learner.
FREE = {"嗯", "啊", "哈", "哈哈", "呀", "哇", "呃", "哦", "嘿", "喂"}


def load_hsk(spec):
    ver, lvl = spec.split(":")
    words = set()
    for n in range(1, int(lvl) + 1):
        p = ROOT / "data" / f"hsk_{ver}_{n}.json"
        words |= {e["s"] for e in json.loads(p.read_text(encoding="utf-8"))}
    return words


def load_vocab():
    p = ROOT / "vocab.tsv"
    if not p.exists():
        return set()
    rows = p.read_text(encoding="utf-8").splitlines()[1:]
    return {r.split("\t")[0] for r in rows if r.strip()}


def splits(w, known):
    """True if w is a concatenation of known words (没有 = 没+有, 很大 = 很+大). jieba glues these;
    they are transparent. Non-compositional words (东西, 马上) usually fail this because their parts
    are not known *words*; 可是 / 问题 etc. still get flagged."""
    ok = [True] + [False] * len(w)
    for i in range(1, len(w) + 1):
        ok[i] = any(ok[j] and w[j:i] in known for j in range(i))
    return ok[-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("--hsk", default="old:1")
    ap.add_argument("--min-cov", type=float, default=98.0)
    a = ap.parse_args()

    story = json.loads(pathlib.Path(a.story).read_text(encoding="utf-8"))
    targets = [t["word"] for t in story.get("targets", [])]
    names = set(story.get("names", [])) | {"胖胖", "圆圆", "方方"}
    hsk, vocab = load_hsk(a.hsk), load_vocab()
    known = (hsk | vocab | names | FREE) - set(targets)
    for w in list(known) + targets:
        if len(w) > 1:
            jieba.add_word(w, freq=200000)
    known_chars = {c for w in known for c in w}

    tok_total = tok_known = 0
    off = collections.Counter()
    glued = collections.Counter()
    off_where = {}
    tcount = collections.Counter()
    tfirst = {}
    bad_chars = collections.Counter()
    sent_lens = []
    page_new = []

    for pi, page in enumerate(story["pages"], 1):
        introduced = set()
        for li, line in enumerate(page["lines"], 1):
            zh = line["zh"]
            for s in re.split(r"[。！？!?]", zh):
                n = len(HAN.findall(s))
                if n:
                    sent_lens.append(n)
            toks = []
            for w in jieba.lcut(zh):
                # un-glue words jieba merged out of known/target words (这是 -> 这 是), so targets get counted
                if w not in known and w not in targets and splits(w, known | set(targets)):
                    i, parts = 0, []
                    while i < len(w):
                        j = max(j for j in range(i + 1, len(w) + 1) if w[i:j] in known | set(targets) and splits(w[j:], known | set(targets)))
                        parts.append(w[i:j]); i = j
                    glued[w] += 1
                    toks += parts
                else:
                    toks.append(w)
            for w in toks:
                if PUNCT.match(w) or not HAN.search(w):
                    continue
                tok_total += 1
                if w in targets:
                    tcount[w] += 1
                    tfirst.setdefault(w, pi)
                    if tfirst[w] == pi:
                        introduced.add(w)
                elif w in known:
                    tok_known += 1

                else:
                    # a word made only of known words' characters may still be unknown (东西, 马上): report it
                    off[w] += 1
                    off_where.setdefault(w, f"p{pi}l{li}")
                for c in w:
                    if HAN.match(c) and c not in known_chars and not any(c in t for t in targets):
                        bad_chars[c] += 1
        page_new.append(len(introduced))

    tgt_tok = sum(tcount.values())
    cov_ex = 100 * tok_known / max(1, tok_total - tgt_tok)
    cov_in = 100 * tok_known / max(1, tok_total)
    print(f"list={a.hsk} (+vocab.tsv {len(vocab)}, names {len(names)})  tokens={tok_total}  targets={tgt_tok}")
    print(f"coverage excl. targets: {cov_ex:.1f}%   incl. targets as unknown: {cov_in:.1f}%   (ER goal >= 98%)")
    print(f"sentences: n={len(sent_lens)}  mean={sum(sent_lens)/max(1,len(sent_lens)):.1f}  max={max(sent_lens, default=0)} chars")
    print("new targets per page:", " ".join(str(n) for n in page_new))
    print("\ntarget          count  first  (goal 8+, ideal 10-12)")
    for t in targets:
        flag = "  <-- too few" if tcount[t] < 8 else ""
        print(f"  {t:<10}{tcount[t]:>6}  p{tfirst.get(t, '-')}{flag}")
    if off:
        print("\noff-list words (rewrite, gloss, or promote to target):")
        for w, n in off.most_common():
            print(f"  {w}  x{n}  first {off_where[w]}")
    if glued:
        print("\nun-glued (jieba merged known/target words; counted by parts):", " ".join(glued))
    if bad_chars:
        print("\nunknown characters:", " ".join(f"{c}x{n}" for c, n in bad_chars.most_common()))
    sys.exit(0 if cov_ex >= a.min_cov else 1)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
