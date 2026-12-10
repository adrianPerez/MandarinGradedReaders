"""Verify each line's TTS with Chinese ASR (Fun-ASR-Nano). Prints script vs heard, flags mismatches.

Usage: python -I tools/check_pron.py stories/001_panda_launcher/story.json
"""
import json, subprocess, sys, pathlib, re, difflib
sys.stdout.reconfigure(encoding="utf-8")

CLI = r"D:\audio.cpp\bin\audiocpp_cli.exe"
MODEL = r"D:\audio.cpp\models\Fun-ASR-Nano-2512-GGUF\fun-asr-nano-2512-q8_0.gguf"
p = pathlib.Path(sys.argv[1])
story = json.load(open(p, encoding="utf-8"))
norm = lambda s: re.sub(r"[^\u4e00-\u9fff]", "", s)

from pypinyin import lazy_pinyin, Style
# compare toned pinyin, not characters: homophones like 方方/芳芳 are not errors
_hz = norm
norm = lambda s: lazy_pinyin(_hz(s), style=Style.TONE3, neutral_tone_with_five=True)

bad = 0
for pi, page in enumerate(story["pages"], 1):
    for li, line in enumerate(page["lines"], 1):
        wav = p.parent / "audio" / f"p{pi}_l{li}.wav"
        if not wav.exists():
            print(f"p{pi}l{li} MISSING"); bad += 1; continue
        r = subprocess.run([CLI, "--task", "asr", "--family", "fun_asr_nano", "--model", MODEL, "--backend", "cuda",
                            "--audio", str(wav), "--language", "zh", "--request-option", "enable_itn=false"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        heard = ""
        for l in r.stdout.splitlines():
            if "text_output=" in l:
                heard = l.split("text_output=", 1)[1].strip()
        a, b = norm(line["zh"]), norm(heard)
        ratio = difflib.SequenceMatcher(None, a, b).ratio()
        flag = "OK " if ratio > 0.9 else "!! "
        if ratio <= 0.9:
            bad += 1
        print(f"{flag}p{pi}l{li} {ratio:.2f} | {line['zh']} | {heard}")
print(f"\n{bad} lines need a look")
