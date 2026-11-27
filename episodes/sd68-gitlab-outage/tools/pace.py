"""Give a narration take human pauses: longer gaps between lines and sentences, a breath at commas.

    python tools/pace.py assets/takes/v3-take-1.mp3

Run after tools/voice_timing.py. Reads assets/timing.json (word times for that take), widens every
gap that is shorter than its target by inserting silence at the quietest point near the word
boundary (with short fades so there are no clicks), then writes assets/voice.mp3 and the shifted
assets/timing.json. Gaps are only ever lengthened, never shortened.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

PROJECT = Path(__file__).resolve().parent.parent
SR = 44100
LINE_GAP = 0.45      # between script lines (a new step); 0.65 until 2026-11-28
SENTENCE_GAP = 0.30  # after . ? ! inside a line; 0.45 until 2026-11-28
COMMA_GAP = 0.12     # after , : ;  0.2 until 2026-11-28
SILENCE_DB = -38     # what counts as a real pause in the take
FADE = 0.008
VOICE_LUFS = -16


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def silences(path, min_dur=0.05):
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(path), "-af",
                          f"silencedetect=noise={SILENCE_DB}dB:d={min_dur}", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(v) for v in re.findall(r"silence_start: (-?[\d.]+)", log)]
    en = [float(v) for v in re.findall(r"silence_end: ([\d.]+)", log)]
    return list(zip(st, en))


def quietest(x, t0, t1):
    """Time of the quietest 10 ms window between t0 and t1."""
    a, b = max(0, int(t0 * SR)), min(len(x), int(t1 * SR))
    win = int(0.01 * SR)
    if b - a <= win:
        return (t0 + t1) / 2
    e = np.convolve(x[a:b] ** 2, np.ones(win), mode="valid")
    return (a + int(np.argmin(e)) + win // 2) / SR


def main(take):
    timing_file = PROJECT / "assets" / "timing.json"
    timing = json.loads(timing_file.read_text(encoding="utf-8"))
    x = decode(take)
    words = [(li, w) for li, line in enumerate(timing["lines"]) for w in line["words"]]

    # Only lengthen pauses the speaker actually took: a cut inside continuous speech sounds like
    # the voice is stuttering, so a boundary with no real silence is left exactly as spoken.
    sil = silences(take)
    cuts = []  # (audio cut time, extra seconds, index of the word the pause comes before)
    for k in range(len(words) - 1):
        (li, w), (lj, nxt) = words[k], words[k + 1]
        if lj != li:
            target = LINE_GAP
        elif re.search(r"[.?!]$", w["w"]):
            target = SENTENCE_GAP
        elif re.search(r"[,:;]$", w["w"]):
            target = COMMA_GAP
        else:
            continue
        near = [(a, b) for a, b in sil if b >= w["e"] - 0.15 and a <= nxt["s"] + 0.15]
        if not near:
            continue
        a, b = max(near, key=lambda ab: ab[1] - ab[0])
        if b - a >= target:
            continue
        cuts.append(((a + b) / 2, target - (b - a), k + 1))

    pieces, last, fade = [], 0, int(FADE * SR)
    for t, extra, _ in cuts:
        i = int(t * SR)
        seg = x[last:i].copy()
        if len(seg) > 2 * fade:
            seg[-fade:] *= np.linspace(1, 0, fade)
            if last:
                seg[:fade] *= np.linspace(0, 1, fade)
        pieces += [seg, np.zeros(int(extra * SR), dtype=np.float32)]
        last = i
    tail = x[last:].copy()
    if len(tail) > fade and last:
        tail[:fade] *= np.linspace(0, 1, fade)
    pieces.append(tail)
    y = np.concatenate(pieces)

    # shift each word by the silence inserted before it (by word order, not by time)
    j = 0
    for line in timing["lines"]:
        for w in line["words"]:
            shift = sum(extra for _, extra, before in cuts if before <= j)
            j += 1
            w["s"] = round(w["s"] + shift, 3)
            w["e"] = round(w["e"] + shift, 3)
        line["start"], line["end"] = line["words"][0]["s"], line["words"][-1]["e"]
    timing["voice_end"] = timing["lines"][-1]["end"]
    timing["duration"] = round(len(y) / SR, 3)
    timing["paced"] = {"cuts": len(cuts), "added": round(sum(e for _, e, _ in cuts), 2)}

    wav = PROJECT / "assets" / "voice-paced.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    str(wav)], input=y.astype(np.float32).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(wav), "-af", f"loudnorm=I={VOICE_LUFS}:TP=-1.5:LRA=11",
                    "-ar", "44100", "-ac", "1", "-c:a", "libmp3lame", "-b:a", "192k",
                    str(PROJECT / "assets" / "voice.mp3")], check=True)
    timing_file.write_text(json.dumps(timing, indent=2), encoding="utf-8")
    print(f"  paced: {len(cuts)} gaps widened, +{timing['paced']['added']}s, voice now {timing['duration']}s")
    for i, line in enumerate(timing["lines"], 1):
        print(f"  {i:02d}  {line['start']:6.2f}-{line['end']:6.2f}  {line['text'][:55]}")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
