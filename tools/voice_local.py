"""Record an episode's narration on this PC (no credits): Qwen3-TTS CustomVoice through a local Voicebox server.

    python ../../tools/voice_local.py [--port 17599] [--voice Ryan] [--seed 7] [--only 3,5] [--out assets/takes/take-1.mp3]

Run from inside an episode folder. Reads SCRIPT.md's 8 indented lines and makes one take per line (each line gets the
same calm-teacher delivery instruction), trims each line's own leading and trailing silence, and joins them with a
short real pause, so voice_timing.py can snap line breaks to it and pace.py only has real silences to lengthen.
Words the voice gets wrong can be respelled for the voice only in say.json next to SCRIPT.md, for example
{"UDP": "U.D.P.", "retries": "re-tries", "JWT": "J.W.T."}; whole words, case-sensitive. SCRIPT.md (the captions and
the timing) keeps the real spelling. Only one recording runs at a time on this PC (a lock file in the temp dir), so
several episode sessions can call it at once and simply queue for the GPU.
Takes are cached per line in assets/takes/lines/ by a hash of text, voice, seed and instruction, so re-recording one
line (`--only 4`, or after editing it) costs seconds.

The server is Voicebox's CUDA backend, started with a scratch data dir (the user's own library stays untouched):
    cd "%APPDATA%/sh.voicebox.app/backends/cuda" && voicebox-server-cuda.exe --data-dir <scratch>/vbdata --port 17599
Models come from the shared Hugging Face cache (Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice).
"""
import argparse
import atexit
import hashlib
import json
import re
import subprocess
import time
import os
import tempfile
import urllib.request
from pathlib import Path

import numpy as np

SR = 44100
LINE_GAP = 0.30  # was 0.40 until 2026-11-28 (analytics: films had grown to 49-61 s)
INSTRUCT = ("A calm, clear and engaging male tech teacher explaining one idea to a friend. Steady medium pace, "
            "warm and confident, natural emphasis on key words, no shouting, no sing-song.")

ap = argparse.ArgumentParser()
ap.add_argument("--port", default="17599")
ap.add_argument("--voice", default="Ryan")
ap.add_argument("--seed", type=int, default=7)
ap.add_argument("--only", default="", help="comma-separated 1-based line numbers to regenerate")
ap.add_argument("--out", default="assets/takes/take-1.mp3")
ap.add_argument("--instruct", default=INSTRUCT)
ap.add_argument("--tempo", type=float, default=1.10,
                help="speed the joined take up without changing pitch (ffmpeg atempo); 1.0 = as recorded")
args = ap.parse_args()
BASE = f"http://127.0.0.1:{args.port}"
ENGINE = "qwen_custom_voice"
project = Path.cwd()


def call(method, path, body=None, timeout=900):
    req = urllib.request.Request(BASE + path, data=None if body is None else json.dumps(body).encode(), method=method,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        raw, ctype = r.read(), r.headers.get("Content-Type", "")
    if "json" in ctype:
        return json.loads(raw)
    if "event-stream" in ctype:
        for line in raw.decode("utf-8", "ignore").splitlines():
            if line.startswith("data:"):
                return json.loads(line[5:].strip())
    return raw


def profile():
    for p in call("GET", "/profiles"):
        if p.get("preset_voice_id") == args.voice and p.get("preset_engine") == ENGINE:
            return p["id"]
    return call("POST", "/profiles", {"name": f"{args.voice} ({ENGINE})", "language": "en", "voice_type": "preset",
                                      "preset_engine": ENGINE, "preset_voice_id": args.voice,
                                      "default_engine": ENGINE})["id"]


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


text = (project / "SCRIPT.md").read_text(encoding="utf-8")
lines = [re.sub(r"\[[^\]]*\]\s*", "", m.group(1)).strip() for m in re.finditer(r"^    (\S.*)$", text, re.M)]
if not lines:
    raise SystemExit("SCRIPT.md has no indented script lines")
say = json.loads((project / "say.json").read_text(encoding="utf-8")) if (project / "say.json").exists() else {}


def spoken(line):
    for k, v in say.items():
        line = re.sub(r"(?<![\w.])" + re.escape(k) + r"(?![\w])", v, line)
    return line


lock = Path(tempfile.gettempdir()) / "packetpath-voice.lock"


def release():
    for _ in range(10):  # Windows: another process may be reading the lock file for a moment
        try:
            lock.unlink(missing_ok=True)
            return
        except PermissionError:
            time.sleep(0.5)


waited = 0
while True:
    try:
        fd = os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        os.write(fd, str(project).encode())
        os.close(fd)
        atexit.register(lambda: release())
        break
    except FileExistsError:
        if time.time() - lock.stat().st_mtime > 1800:  # a crashed run's lock
            release()
            continue
        if waited % 60 == 0:
            print("waiting for the GPU (another episode is recording)", flush=True)
        time.sleep(5)
        waited += 5
only = {int(v) for v in args.only.split(",") if v.strip()}
cache = project / "assets" / "takes" / "lines"
cache.mkdir(parents=True, exist_ok=True)
pid = None
parts = []
for i, line in enumerate(lines, 1):
    say_line = spoken(line)
    sig = hashlib.sha1(json.dumps([say_line, args.voice, args.seed, args.instruct]).encode()).hexdigest()[:10]
    f = cache / f"l{i}-{sig}.wav"
    if i in only or not f.exists():
        pid = pid or profile()
        t0 = time.time()
        g = call("POST", "/generate", {"profile_id": pid, "text": say_line, "language": "en", "seed": args.seed,
                                       "model_size": "1.7B", "instruct": args.instruct, "engine": ENGINE,
                                       "normalize": True})
        st = g.get("status")
        while st not in ("completed", "failed", "error", "cancelled"):
            time.sleep(1.5)
            st = call("GET", f"/generate/{g['id']}/status", timeout=60).get("status", st)
        if st != "completed":
            raise SystemExit(f"line {i}: generation {st}")
        f.write_bytes(call("GET", f"/history/{g['id']}/export-audio"))
        print(f"line {i}: {time.time() - t0:.0f} s  {say_line[:60]}", flush=True)
        lock.touch()
    x = decode(f)
    nz = np.flatnonzero(np.abs(x) > 0.01)
    if len(nz):
        x = x[max(0, nz[0] - int(0.03 * SR)): nz[-1] + int(0.08 * SR)]
    fade = int(0.01 * SR)
    x[:fade] *= np.linspace(0, 1, fade)
    x[-fade:] *= np.linspace(1, 0, fade)
    parts += [x, np.zeros(int(LINE_GAP * SR), dtype=np.float32)]

release()
y = np.concatenate([np.zeros(int(0.15 * SR), dtype=np.float32)] + parts[:-1] + [np.zeros(int(0.3 * SR), dtype=np.float32)])
y = (y / max(1e-6, np.abs(y).max()) * 0.9).astype(np.float32)
out = project / args.out
out.parent.mkdir(parents=True, exist_ok=True)
af = ["-af", f"atempo={args.tempo:.3f}"] if abs(args.tempo - 1) > 1e-3 else []
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-"] + af +
               ["-c:a", "libmp3lame", "-b:a", "192k", str(out)], input=y.tobytes(), check=True)
print(f"{out.relative_to(project)}: {len(y) / SR / args.tempo:.1f} s from {len(lines)} lines "
      f"({args.voice}, Qwen3-TTS CustomVoice, local, tempo {args.tempo:g})")
