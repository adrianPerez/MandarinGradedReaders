"""Re-roll flagged lines across seeds and keep the take the ASR hears best.

Usage: python -I tools/fix_lines.py stories/001_panda_launcher/story.json p6l1 p6l3
"""
import json, subprocess, sys, pathlib, re, difflib
sys.stdout.reconfigure(encoding="utf-8")

CLI = r"D:\audio.cpp\bin\audiocpp_cli.exe"
TTS = r"D:\audio.cpp\models\Breeze-TTS-2-GGUF\breeze-tts-2-q8_0.gguf"
ASR = r"D:\audio.cpp\models\Fun-ASR-Nano-2512-GGUF\fun-asr-nano-2512-q8_0.gguf"
p = pathlib.Path(sys.argv[1]); targets = sys.argv[2:]
story = json.load(open(p, encoding="utf-8"))
audio = p.parent / "audio"
norm = lambda s: re.sub(r"[^\u4e00-\u9fff]", "", s)

from pypinyin import lazy_pinyin, Style
# compare toned pinyin, not characters: homophones like 方方/芳芳 are not errors
_hz = norm
norm = lambda s: lazy_pinyin(_hz(s), style=Style.TONE3, neutral_tone_with_five=True)
speak = lambda t: re.sub(r"[…\.]{2,}", "，", t).strip()

def speaker_ref(sp):
    """First line of this speaker in the story = the voice every later line clones (same as tts_all.py)."""
    for i, pg in enumerate(story["pages"], 1):
        for j, ln in enumerate(pg["lines"], 1):
            if ln["s"] == sp:
                return audio / f"p{i}_l{j}.wav", speak(ln["zh"])

def asr(wav):
    r = subprocess.run([CLI, "--task", "asr", "--family", "fun_asr_nano", "--model", ASR, "--backend", "cuda",
                        "--audio", str(wav), "--language", "zh"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    for l in r.stdout.splitlines():
        if "text_output=" in l:
            return l.split("text_output=", 1)[1].strip()
    return ""

def score(a, b):
    return difflib.SequenceMatcher(None, norm(a), norm(b)).ratio()

for tag in targets:
    m = re.match(r"p(\d+)l(\d+)", tag)
    pi, li = int(m[1]), int(m[2])
    page = story["pages"][pi - 1]; line = page["lines"][li - 1]
    sp = line["s"]
    ref, ref_text = speaker_ref(sp)
    out = audio / f"p{pi}_l{li}.wav"
    best, best_s, best_seed = None, -1, None
    for seed in (1, 2, 3, 4):
        cand = audio / f"try_{tag}_{seed}.wav"
        cmd = [CLI, "--task", "clon", "--family", "breeze_tts", "--model", TTS, "--backend", "cuda",
               "--text", speak(line["zh"]), "--request-option", f"instruct={story['speakers'][sp]['instruct']}",
               "--request-option", f"seed={seed}", "--out", str(cand),
               "--voice-ref", str(ref), "--reference-text", ref_text]
        if ref == out:  # speaker's first line is its own reference: pure tts (drop the trailing ref args)
            cmd[2] = "tts"; cmd = cmd[:-4]
        subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        heard = asr(cand); s = score(line["zh"], heard)
        print(f"{tag} seed{seed}: {s:.2f} | {heard}", flush=True)
        if s > best_s:
            best, best_s, best_seed = cand, s, seed
    if best and best_s >= 0.9:
        best.replace(out)
        print(f"{tag}: kept seed {best_seed} ({best_s:.2f})")
    else:
        print(f"{tag}: no better take; left original in place")
