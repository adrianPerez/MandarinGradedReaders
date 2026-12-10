"""Italian TTS for a story.json with Qwen3-TTS (audio.cpp), plus a Parakeet ASR check.

Voice consistency: the first line of each speaker is DESIGNED (VoiceDesign model + speaker "instruct");
every later line CLONES that WAV with the Base model. If the Base GGUF is missing, every line is designed
with the same seed instead (voice may drift a little).

Usage:
  python tools/tts_all.py stories/001_il_gatto/story.json            # all lines + check
  python tools/tts_all.py stories/001_il_gatto/story.json --only p6l2 p7l1 --seed 3   # re-roll lines
  python tools/tts_all.py stories/001_il_gatto/story.json --check    # ASR check only
Writes audio/p<page>_l<line>.wav, audio/manifest.json, audio/check.json
"""
import json, subprocess, sys, pathlib, time, re, argparse, unicodedata, difflib
sys.stdout.reconfigure(encoding="utf-8")

CLI = r"D:\audio.cpp\bin\audiocpp_cli.exe"
VD = r"D:\audio.cpp\models\Qwen3-TTS-12Hz-1.7B-VoiceDesign-GGUF\qwen3-tts-12hz-1.7b-voicedesign-q8_0.gguf"
BASE = r"D:\audio.cpp\models\Qwen3-TTS-12Hz-1.7B-Base-GGUF\qwen3-tts-12hz-1.7b-base-q8_0_v2.gguf"
ASR = r"D:\audio.cpp\models\Parakeet-TDT-0.6B-v3-GGUF\parakeet-tdt-0.6b-v3-q8_0.gguf"


def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print(r.stdout[-1500:], r.stderr[-1500:])
        raise SystemExit("audiocpp failed")
    return r.stdout + r.stderr


def speak(text):
    return text.replace("…", ", ").replace("  ", " ").strip()


def norm(t):
    t = unicodedata.normalize("NFC", t.lower().replace("’", "'"))
    return re.findall(r"[a-zà-öø-ÿ']+", t)


def asr(wav):
    out = run([CLI, "--task", "asr", "--family", "parakeet_tdt", "--model", ASR, "--backend", "cuda", "--audio", str(wav)])
    m = re.findall(r"text_output=(.*)", out)
    return m[-1].strip() if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("story")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    sp_path = pathlib.Path(a.story)
    story = json.load(open(sp_path, encoding="utf-8"))
    outdir = sp_path.parent / "audio"
    outdir.mkdir(exist_ok=True)
    lang = story.get("lang", "it-IT")[:2]
    have_base = pathlib.Path(BASE).exists()
    refs_f = outdir / "refs.json"
    refs = json.load(open(refs_f, encoding="utf-8")) if refs_f.exists() else {}
    lines = [(pi, li, ln) for pi, pg in enumerate(story["pages"], 1) for li, ln in enumerate(pg["lines"], 1)]

    if not a.check:
        t0 = time.time()
        for pi, li, ln in lines:
            key = f"p{pi}l{li}"
            if a.only and key not in a.only:
                continue
            sp, text, out = ln["s"], speak(ln["it"]), outdir / f"p{pi}_l{li}.wav"
            clone = have_base and sp in refs and refs[sp]["wav"] != str(out)
            if clone:
                args = [CLI, "--task", "clon", "--family", "qwen3_tts", "--model", BASE, "--voice-ref", refs[sp]["wav"],
                        "--reference-text", refs[sp]["text"]]
            else:
                args = [CLI, "--task", "tts", "--family", "qwen3_tts", "--model", VD,
                        "--instruct", story["speakers"][sp]["instruct"]]
            run(args + ["--backend", "cuda", "--text", text, "--language", lang, "--seed", str(a.seed), "--out", str(out)])
            if sp not in refs:
                refs[sp] = {"wav": str(out), "text": text}
                json.dump(refs, open(refs_f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
            print(f"{key} {'clon' if clone else 'tts '} {time.time()-t0:6.1f}s {text}", flush=True)
        manifest = [{"page": pi, "line": li, "speaker": ln["s"], "it": ln["it"], "en": ln["en"],
                     "wav": str(outdir / f"p{pi}_l{li}.wav")} for pi, li, ln in lines]
        json.dump(manifest, open(outdir / "manifest.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    # ---- ASR check: does the clip say exactly the words on the page? ----
    report, bad = [], 0
    for pi, li, ln in lines:
        wav = outdir / f"p{pi}_l{li}.wav"
        heard = asr(wav)
        want, got = norm(ln["it"]), norm(heard)
        ratio = difflib.SequenceMatcher(None, want, got).ratio()
        ok = ratio >= 0.85
        bad += not ok
        report.append({"line": f"p{pi}l{li}", "want": ln["it"], "heard": heard, "match": round(ratio, 2), "ok": ok})
        print(f"{'OK ' if ok else 'BAD'} p{pi}l{li} {ratio:.2f}  want: {ln['it']}  |  heard: {heard}", flush=True)
    json.dump(report, open(outdir / "check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"\n{len(lines)-bad}/{len(lines)} lines match (>=0.85 word-level)")


if __name__ == "__main__":
    main()
