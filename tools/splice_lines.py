"""Replace whole script lines in a narration take with re-recorded lines (same voice and model).

    python ../../tools/splice_lines.py assets/takes/take-1.mp3 assets/takes/take-2.mp3         <prev_end> <line_start> <line_end> <next_start> <new_line.mp3> [...]

Use it when one line of a take is mispronounced (Episode 21's "read-heavy" came out as "red-heavy") and a whole new
take would cost too many credits: re-record just that line, splice it in, update SCRIPT.md if the words changed, then
run tools/voice_timing.py and tools/pace.py on the new take. The line times come from voice_timing.py's printout for
the old take (the first block, before pace.py).

Each replacement is 5 values: where the line before ends, where the old line starts and ends, where the next line
starts (seconds in the take), and the new line's audio. The cut sits in the middle of each pause, the new line's own
leading/trailing silence is trimmed, the old pause lengths are kept, and the new line is matched to the old line's
loudness.
"""
import json
import re
import subprocess
import sys

import numpy as np

SR = 44100


def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                         check=True, capture_output=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def loudness(x):
    """Integrated loudness (LUFS) via ffmpeg's ebur128 on raw float audio."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                        "-af", "ebur128", "-f", "null", "-"], input=x.astype(np.float32).tobytes(),
                       capture_output=True)
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", p.stderr.decode("utf-8", "replace"))
    return float(m[-1])


def voiced(x, thr_db=-38):
    """Trim leading/trailing silence (frames below thr_db)."""
    thr = 10 ** (thr_db / 20)
    win = int(0.01 * SR)
    env = np.array([np.abs(x[i:i + win]).max() for i in range(0, len(x), win)])
    on = np.where(env > thr)[0]
    a, b = on[0] * win, min(len(x), (on[-1] + 1) * win)
    return x[max(0, a - int(0.03 * SR)):min(len(x), b + int(0.05 * SR))]


def main():
    take, out, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    x = decode(take)
    reps = [rest[i:i + 5] for i in range(0, len(rest), 5)]
    pieces, pos = [], 0
    for prev_end, start, end, nxt, new in reps:
        prev_end, start, end, nxt = map(float, (prev_end, start, end, nxt))
        c1, c2 = (prev_end + start) / 2, (end + nxt) / 2
        i1, i2 = int(c1 * SR), int(c2 * SR)
        old = x[int(start * SR):int(end * SR)]
        line = voiced(decode(new))
        gain = 10 ** ((loudness(old) - loudness(line)) / 20)
        line = line * gain
        lead, tail = np.zeros(int((start - c1) * SR), np.float32), np.zeros(int((c2 - end) * SR), np.float32)
        pieces += [x[pos:i1], lead, line.astype(np.float32), tail]
        pos = i2
        print(f"  replaced {start:.2f}-{end:.2f} ({end - start:.2f}s) with {len(line) / SR:.2f}s, gain {20 * np.log10(gain):+.1f} dB")
    pieces.append(x[pos:])
    y = np.concatenate(pieces)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-",
                    "-c:a", "libmp3lame", "-b:a", "192k", out], input=y.tobytes(), check=True)
    print(f"  wrote {out}: {len(y) / SR:.2f}s")


if __name__ == "__main__":
    main()
