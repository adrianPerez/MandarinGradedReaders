"""Voice-design test: one line per speaker -> audio/cast_<speaker>.wav, then Fun-ASR-Nano transcript."""
import json, subprocess, sys, pathlib, time
sys.stdout.reconfigure(encoding="utf-8")

CLI = r"D:\audio.cpp\bin\audiocpp_cli.exe"
BREEZE = r"D:\audio.cpp\models\Breeze-TTS-2-GGUF\breeze-tts-2-q8_0.gguf"
FUNASR = r"D:\audio.cpp\models\Fun-ASR-Nano-2512-GGUF\fun-asr-nano-2512-q8_0.gguf"

def tts(text, instruct, out, seed=0, ref=None, ref_text=None):
    a = [CLI, "--task", "clon" if ref else "tts", "--family", "breeze_tts", "--model", BREEZE, "--backend", "cuda",
         "--text", text, "--request-option", f"instruct={instruct}", "--request-option", f"seed={seed}", "--out", str(out)]
    if ref:
        a += ["--voice-ref", str(ref), "--reference-text", ref_text]
    t = time.time()
    r = subprocess.run(a, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode or not pathlib.Path(out).exists():
        print(r.stdout[-2000:], r.stderr[-2000:]); raise SystemExit(f"tts failed: {out}")
    return time.time() - t

def asr(wav):
    r = subprocess.run([CLI, "--task", "asr", "--family", "fun_asr_nano", "--model", FUNASR, "--backend", "cuda",
                        "--audio", str(wav), "--language", "zh", "--request-option", "enable_itn=false"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = [l for l in r.stdout.splitlines() if l.strip()]
    return out[-1] if out else "(no output) " + r.stderr[-500:]

if __name__ == "__main__":
    story = json.load(open(sys.argv[1], encoding="utf-8"))
    outdir = pathlib.Path(sys.argv[1]).parent / "audio"
    tests = {"narrator": "这是胖胖。胖胖是一只熊猫。胖胖很饿。",
             "pangpang": "没有竹子！我很饿！我想吃竹子！",
             "yuanyuan": "三，二，一……发射！这是导弹发射器！"}
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    for sp, text in tests.items():
        out = outdir / f"cast_{sp}_s{seed}.wav"
        dt = tts(text, story["speakers"][sp]["instruct"], out, seed)
        print(f"{sp}: {dt:.1f}s  script={text}  asr={asr(out)}")
