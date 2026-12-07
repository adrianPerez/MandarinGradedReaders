"""Generate one WAV per story line, with per-speaker voice cloning for consistency.

First line of each speaker = designed voice (tts). Later lines = clon against that WAV.
Usage: python -I tts_all.py stories/001_panda_launcher/story.json [seed]
Writes audio/p<page>_l<line>.wav + audio/manifest.json
"""
import json, subprocess, sys, pathlib, time, re
sys.stdout.reconfigure(encoding="utf-8")

CLI = r"D:\audio.cpp\bin\audiocpp_cli.exe"
MODEL = r"D:\audio.cpp\models\Breeze-TTS-2-GGUF\breeze-tts-2-q8_0.gguf"
story_path = pathlib.Path(sys.argv[1])
seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
story = json.load(open(story_path, encoding="utf-8"))
outdir = story_path.parent / "audio"

def speak(text):
    # TTS-friendly: ellipsis -> comma pause, keep sentence punctuation
    return re.sub(r"[…\.]{2,}", "，", text).strip()

def run(a):
    r = subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode:
        print(r.stdout[-1500:], r.stderr[-1500:]); raise SystemExit("tts failed")

manifest, refs, t0 = [], {}, time.time()
for pi, page in enumerate(story["pages"], 1):
    for li, line in enumerate(page["lines"], 1):
        sp = line["s"]
        out = outdir / f"p{pi}_l{li}.wav"
        text = speak(line["zh"])
        clone = sp in refs
        a = [CLI, "--task", "clon" if clone else "tts", "--family", "breeze_tts", "--model", MODEL,
             "--backend", "cuda", "--text", text,
             "--request-option", f"instruct={story['speakers'][sp]['instruct']}",
             "--request-option", f"seed={seed}", "--out", str(out)]
        if clone:
            a += ["--voice-ref", str(refs[sp]), "--reference-text", refs[sp + "_text"]]
        run(a)
        if not clone:
            refs[sp], refs[sp + "_text"] = out, text
        manifest.append({"page": pi, "line": li, "speaker": sp, "zh": line["zh"], "en": line["en"],
                         "wav": str(out), "clone": clone})
        print(f"p{pi}l{li} {sp} {time.time()-t0:6.1f}s {text}", flush=True)

json.dump(manifest, open(outdir / "manifest.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done", time.time() - t0)
