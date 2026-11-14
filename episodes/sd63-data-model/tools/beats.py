"""Beat grid of the music bed, for snapping panel changes onto the beat.

    python tools/beats.py [assets/music.mp3]

Spectral-flux onsets, tempo from their autocorrelation (90-150 BPM), then the grid phase that
lands on the most onset energy. Writes assets/beats.json (a list of seconds) and prints the BPM.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

PROJECT = Path(__file__).resolve().parent.parent
SR, HOP, WIN = 22050, 256, 1024


def onsets(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    frames = np.lib.stride_tricks.sliding_window_view(x, WIN)[::HOP] * np.hanning(WIN)
    mag = np.log1p(np.abs(np.fft.rfft(frames, axis=1)))
    flux = np.maximum(np.diff(mag, axis=0), 0).sum(axis=1)
    flux = flux - np.convolve(flux, np.ones(16) / 16, mode="same")
    return np.maximum(flux, 0), len(x) / SR


def main(path):
    env, dur = onsets(path)
    fps = SR / HOP
    ac = np.correlate(env, env, mode="full")[len(env) - 1:]
    lags = np.arange(len(ac))
    lo, hi = int(fps * 60 / 150), int(fps * 60 / 90)
    lag = lo + int(np.argmax(ac[lo:hi]))
    period = lag / fps
    phases = np.arange(lag)
    score = [env[p::lag].sum() for p in phases]
    phase = phases[int(np.argmax(score))] / fps
    beats = [round(float(t), 3) for t in np.arange(phase, dur, period)]
    (PROJECT / "assets" / "beats.json").write_text(json.dumps(beats), encoding="utf-8")
    print(f"{60 / period:.1f} BPM, {len(beats)} beats, first at {beats[0]:.3f}s")
    # steadiness: loudness of every 2 s window, so a quiet breakdown shows up as a dip
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    win = 2 * SR
    db = [20 * np.log10(np.sqrt(np.mean(x[i:i + win] ** 2)) + 1e-9) for i in range(0, len(x) - win, win)]
    body = db[1:-1] if len(db) > 3 else db
    print(f"loudness per 2 s: min {min(body):.1f} dB, max {max(body):.1f} dB, spread {max(body) - min(body):.1f} dB")
    print("  " + " ".join(f"{v:.0f}" for v in db))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else PROJECT / "assets" / "music.mp3")
