"""Word timings for a finished narration take, matched line by line to SCRIPT.md.

    python tools/voice_timing.py assets/takes/take-b.mp3

Local whisper.cpp transcript (packetpath/tools/shared.py), script-align to the exact script
words, then word times taken from the take's real silences. Writes assets/voice.mp3
(loudness-normalised) and assets/timing.json:

    {"voice_end": 58.9, "duration": 60.4, "lines": [{"start", "end", "words": [{"w", "s", "e"}]}]}
"""
import json
import re
import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT.parent.parent / "tools"))  # packetpath/tools

from shared import SCRIPT_ALIGN, media_duration, transcribe  # noqa: E402

VOICE_LUFS = -16


def script_lines():
    text = (PROJECT / "SCRIPT.md").read_text(encoding="utf-8")
    # [bracketed] delivery tags steer eleven_v3 and are never spoken
    return [re.sub(r"\[[^\]]*\]\s*", "", m.group(1)).strip() for m in re.finditer(r"^    (\S.*)$", text, re.M)]


def silence_list(take, db=-38, min_dur=0.08):
    log = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(take), "-af", f"silencedetect=noise={db}dB:d={min_dur}",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(v) for v in re.findall(r"silence_start: (-?[\d.]+)", log)]
    en = [float(v) for v in re.findall(r"silence_end: ([\d.]+)", log)]
    return list(zip(st, en))


def letters(word):
    """Rough spoken length. Acronyms are spelled out (U-R-L), so each letter is a syllable."""
    core = re.sub(r"[^A-Za-z0-9]", "", word)
    if core.isupper() and 2 <= len(core) <= 5:
        return len(core) * 2.4 + 1.5
    return len(core) + 1.5


def align_by_silence(lines, heard, take, duration):
    """Word times from the take's real silences (TTS audio is clean), using whisper only to find
    roughly where each script line ends. Line breaks snap to the longest nearby silence; inside a
    line, words are split across its speech stretches by dynamic programming (breaks preferred at
    punctuation, stretch lengths matched to word lengths)."""
    sil = silence_list(take)
    speech_start = sil[0][1] if sil and sil[0][0] <= 0.05 else 0.0
    speech_end = sil[-1][0] if sil and sil[-1][1] >= duration - 0.05 else duration
    inner = [(a, b) for a, b in sil if a > speech_start + 0.01 and b < speech_end - 0.01]

    counts = [len(l.split()) for l in lines]
    # Each line break snaps to a real pause near whisper's rough line end: long and close wins.
    # A break the speaker ran straight through stays at whisper's estimate.
    bounds, k = [], 0
    for n in counts[:-1]:
        k += n
        est = (heard[k - 1]["end"] + heard[k]["start"]) / 2
        after = bounds[-1][1] if bounds else speech_start
        near = [x for x in inner if x[0] > after and abs((x[0] + x[1]) / 2 - est) <= 1.6]
        long_ = [x for x in near if x[1] - x[0] >= 0.2]
        pool = long_ or [x for x in near if abs((x[0] + x[1]) / 2 - est) <= 0.8]
        if pool:
            bounds.append(max(pool, key=lambda x: (x[1] - x[0]) - 0.5 * abs((x[0] + x[1]) / 2 - est)))
        else:
            bounds.append((max(est, after + 0.05), max(est, after + 0.05)))

    out, k = [], 0
    edges = [speech_start] + [x for b in bounds for x in b] + [speech_end]
    for li, n in enumerate(counts):
        t0, t1 = edges[2 * li], edges[2 * li + 1]
        words = [heard[j]["text"] for j in range(k, k + n)]
        k += n
        pauses = sorted([s for s in inner if s[0] > t0 + 0.02 and s[1] < t1 - 0.02], key=lambda s: s[1] - s[0])
        while len(pauses) > n - 1:
            pauses.pop(0)  # drop the shortest pauses until each stretch can hold a word
        pauses.sort()
        segs, prev = [], t0
        for a, b in pauses:
            segs.append((prev, a))
            prev = b
        segs.append((prev, t1))
        w_len = [letters(w) for w in words]
        talk = sum(b - a for a, b in segs)
        rate = talk / sum(w_len)
        pre = [0.0]
        for v in w_len:
            pre.append(pre[-1] + v)
        m, INF = len(segs), float("inf")
        # dp[s][j]: best cost with the first s stretches holding the first j words
        dp = [[INF] * (n + 1) for _ in range(m + 1)]
        back = [[0] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = 0.0
        for s_i in range(1, m + 1):
            a, b = segs[s_i - 1]
            for j in range(s_i, n - (m - s_i) + 1):
                for i in range(s_i - 1, j):
                    if dp[s_i - 1][i] == INF:
                        continue
                    c = dp[s_i - 1][i] + abs((b - a) - rate * (pre[j] - pre[i]))
                    if s_i < m and not re.search(r"[,.?!:;]$", words[j - 1]):
                        c += 0.35
                    if c < dp[s_i][j]:
                        dp[s_i][j], back[s_i][j] = c, i
        cuts, j = [], n
        for s_i in range(m, 0, -1):
            i = back[s_i][j]
            cuts.append((i, j))
            j = i
        cuts.reverse()
        for (i, j), (a, b) in zip(cuts, segs):
            t, tot = a, pre[j] - pre[i]
            for q in range(i, j):
                d = (b - a) * w_len[q] / tot
                out.append({"text": words[q], "start": round(t, 3), "end": round(t + d, 3)})
                t += d
    return out, len(bounds), len(inner)


def main(take):
    take = Path(take).resolve()
    work = PROJECT / "assets" / "align" / take.stem
    work.mkdir(parents=True, exist_ok=True)
    lines = script_lines()
    (work / "script.txt").write_text("\n\n".join(lines), encoding="utf-8")

    transcript = transcribe(take, work)
    aligned = work / "aligned.json"
    subprocess.run([sys.executable, str(SCRIPT_ALIGN), "--words", str(transcript), "--script",
                    str(work / "script.txt"), "--out", str(aligned), "--report", str(work / "report.json")],
                   check=True)
    heard = json.loads(aligned.read_text(encoding="utf-8"))["words"]
    expected = sum(len(line.split()) for line in lines)
    if len(heard) != expected:
        raise SystemExit(f"Aligned {len(heard)} words but the script has {expected}; see {work / 'report.json'}")

    duration = media_duration(take)
    words, used, found = align_by_silence(lines, heard, take, duration)
    print(f"  {take.name}: {duration:.2f}s, {used} line breaks snapped to real silences ({found} pauses in the take)")

    out_lines, k = [], 0
    for line in lines:
        n = len(line.split())
        chunk = [{"w": w["text"], "s": w["start"], "e": w["end"]} for w in words[k:k + n]]
        out_lines.append({"text": line, "start": chunk[0]["s"], "end": chunk[-1]["e"], "words": chunk})
        k += n

    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(take), "-af",
                    f"loudnorm=I={VOICE_LUFS}:TP=-1.5:LRA=11", "-ar", "44100", "-ac", "1",
                    "-c:a", "libmp3lame", "-b:a", "192k", str(PROJECT / "assets" / "voice.mp3")], check=True)
    result = {"take": take.name, "voice_end": out_lines[-1]["end"], "duration": duration, "lines": out_lines}
    (PROJECT / "assets" / "timing.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    for i, line in enumerate(out_lines, 1):
        print(f"  {i:02d}  {line['start']:6.2f}-{line['end']:6.2f}  {line['text'][:60]}")


if __name__ == "__main__":
    main(sys.argv[1])
