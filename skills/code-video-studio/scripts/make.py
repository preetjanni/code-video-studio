#!/usr/bin/env python3
"""script.json -> voices -> timeline -> render -> music + mix -> checks. Usage: make.py script.json outdir"""
import json, os, re, subprocess as sp, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M = os.environ.get("CVS_MODELS", os.path.expanduser("~/.cache/cvs"))
SR, FPS = 48000, 30
VOICES = {"n": ("hm_omega", 1.0), "sher": ("hm_psi", 0.88), "chuha": ("hf_beta", 1.12)}  # voice, pitch
script, out = sys.argv[1], sys.argv[2]
os.makedirs(out + "/seg", exist_ok=True)

def run(*a):
    r = sp.run(a, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"{a[0]} failed: {r.stderr[-800:]}")
    return r.stderr + r.stdout

def load(p):
    return sf.read(p, dtype="float32")[0]

sc = json.load(open(script, encoding="utf-8"))
tts = Kokoro(f"{M}/kokoro-v1.0.onnx", f"{M}/voices-v1.0.bin")
t, k, lines, scenes = 0.3, 0, [], []
for s in sc["scenes"]:
    phr = []
    for who, text, action in s["lines"]:
        if re.search(r"[A-Za-z0-9]", text):
            sys.exit("narration must be Devanagari only: " + text)
        voice, pitch = VOICES[who]
        audio, rate = tts.create(text, voice=voice, speed=1.0 / pitch * 0.96, lang="hi")
        sf.write(f"{out}/seg/raw.wav", audio, rate)
        f = f"{out}/seg/{k:02d}.wav"
        run("ffmpeg", "-y", "-i", f"{out}/seg/raw.wav", "-af",
            f"asetrate={int(rate * pitch)},aresample={SR},silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.08,areverse",
            "silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.12,areverse,loudnorm=I=-17:TP=-2", "-ar", str(SR), "-ac", "1", f)
        d = len(load(f)) / SR
        p = {"who": who, "txt": text, "a": action, "t0": round(t, 3), "dur": round(d, 3), "file": f}
        phr.append(p); lines.append(p)
        t += d + 0.35; k += 1
    scenes.append({"set": s["set"], "mood": s.get("mood", 0.5), "camera": s.get("camera", "static"), "phr": phr})
total = round((t + 0.6) * FPS) / FPS
for i, s in enumerate(scenes):
    s["t0"] = 0 if i == 0 else s["phr"][0]["t0"] - 0.2
for i, s in enumerate(scenes):
    s["t1"] = scenes[i + 1]["t0"] if i + 1 < len(scenes) else total
    for j, p in enumerate(s["phr"]):
        p["t1"] = s["phr"][j + 1]["t0"] if j + 1 < len(s["phr"]) else s["t1"]
json.dump({"fps": FPS, "total": total, "scenes": scenes}, open(out + "/timeline.json", "w"), ensure_ascii=False)

N = int(total * SR)
voice = np.zeros(N, np.float32)
for p in lines:
    a = load(p["file"]); i = int(p["t0"] * SR); voice[i:i + len(a)] += a[:N - i]
hop = SR // FPS
rms = np.array([np.sqrt(np.mean(voice[i:i + hop] ** 2)) for i in range(0, N, hop)])
json.dump([round(float(min(1, v / 0.18)), 3) for v in rms], open(out + "/mouth.json", "w"))

# Original music written by code: soft chord pad plus a plucked arpeggio (Am F C G).
chords = [[220, 261.63, 329.63], [174.61, 220, 261.63], [261.63, 329.63, 392], [196, 246.94, 293.66]]
music = np.zeros(N, np.float32)
x = np.arange(int(4 * SR)) / SR
env = np.minimum(1, np.minimum(x / 0.8, (4 - x) / 0.8))
for b in range(int(total // 4) + 1):
    ch = chords[b % 4]; bar = sum(np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x) for f in ch) * env * 0.05
    for n in range(8):
        y = x[:int(0.5 * SR)]; f = ch[n % 3] * 2
        j = int(n * 0.5 * SR)
        bar[j:j + len(y)] += 0.09 * np.sin(2 * np.pi * f * y) * np.exp(-7 * y) * np.minimum(1, y / 0.01)
    i = b * 4 * SR
    if i < N:
        music[i:i + len(bar)] += bar[:N - i]
gain = np.interp(np.arange(N) / SR, [(s["t0"] + s["t1"]) / 2 for s in scenes], [0.55 + 0.45 * s["mood"] for s in scenes])
music *= gain.astype(np.float32) * np.clip((total - np.arange(N) / SR) / 2, 0, 1).astype(np.float32)
music *= 0.08 / np.sqrt(np.mean(music ** 2))
sf.write(out + "/voice.wav", voice, SR)
sf.write(out + "/music.wav", music, SR)
run("ffmpeg", "-y", "-i", out + "/music.wav", "-i", out + "/voice.wav", "-filter_complex",
    "[0][1]sidechaincompress=threshold=0.03:ratio=5:attack=20:release=400", out + "/duck.wav")
sf.write(out + "/mix.wav", voice + load(out + "/duck.wav")[:N], SR, subtype="FLOAT")
ln = "loudnorm=I=-14:TP=-1.5:LRA=11"
m = json.loads(re.findall(r"\{[^{}]+\}", run("ffmpeg", "-i", out + "/mix.wav", "-af", ln + ":print_format=json", "-f", "null", "-"))[-1])
ln2 = (f"{ln}:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
       f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")

run("node", ROOT + "/scripts/render.mjs", out)
final = out + "/final.mp4"
run("ffmpeg", "-y", "-i", out + "/silent.mp4", "-i", out + "/mix.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
    "-af", ln2, "-ar", str(SR), "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-t", str(total), "-movflags", "+faststart", final)

probe = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", final).strip())
v = next(s for s in probe["streams"] if s["codec_type"] == "video")
a = next(s for s in probe["streams"] if s["codec_type"] == "audio")
dur = float(probe["format"]["duration"])
e = run("ffmpeg", "-i", final, "-af", "ebur128=peak=true", "-f", "null", "-").split("Summary:")[-1]
lufs = float(re.search(r"I:\s+(-?[\d.]+)", e).group(1)); peak = float(re.search(r"Peak:\s+(-?[\d.]+)", e).group(1))
duck = load(out + "/duck.wav")
db = lambda z: 20 * np.log10(np.sqrt(np.mean(z ** 2)) + 1e-9)
gaps = [db(voice[int(p["t0"] * SR):int((p["t0"] + p["dur"]) * SR)]) - db(duck[int(p["t0"] * SR):int((p["t0"] + p["dur"]) * SR)]) for p in lines]
quiet = voice == 0
checks = {
    "1080x1920": (v["width"], v["height"]) == (1080, 1920), "fps>=30": eval(v["r_frame_rate"]) >= 30,
    "h264+aac": (v["codec_name"], a["codec_name"]) == ("h264", "aac"), "duration 45-95s": 45 <= dur <= 95,
    "loudness -14 +/-1": abs(lufs + 14) <= 1, "true peak <=-1": peak <= -1,
    "voice >=8dB over music": min(gaps) >= 8, "music audible in pauses": db(duck[quiet]) > -45,
}
step = max(1, len(lines))
for i, p in enumerate(lines):
    run("ffmpeg", "-y", "-ss", str(p["t0"] + p["dur"] * 0.6), "-i", final, "-frames:v", "1", "-vf", "scale=270:480", f"{out}/seg/f{i:02d}.png")
run("ffmpeg", "-y", "-framerate", "1", "-i", out + "/seg/f%02d.png", "-vf", f"tile=5x{(step + 4) // 5}", "-frames:v", "1", out + "/contact.png")
report = {"duration": round(dur, 2), "size": f"{v['width']}x{v['height']}", "fps": v["r_frame_rate"], "lufs": lufs,
          "true_peak": peak, "min_voice_over_music_db": round(float(min(gaps)), 1),
          "music_in_pauses_dbfs": round(float(db(duck[quiet])), 1), "checks": {k: bool(x) for k, x in checks.items()}}
json.dump(report, open(out + "/report.json", "w"), indent=1)
print(json.dumps(report))
sys.exit(0 if all(checks.values()) else 1)
