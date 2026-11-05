"""Generate the HyperFrames compositions from the narration timing.

    python tools/build.py

Reads assets/timing.json (tools/voice_timing.py) and the templates in src/, and writes
index.html plus compositions/*.html with every cue resolved to the spoken word it lands on.
Re-run it after changing the take or the script; nothing in compositions/ is edited by hand.
"""
import json
import re
import subprocess
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
SRC = PROJECT / "src"
OUT = PROJECT / "compositions"

VO_OFFSET = 0.2   # voice starts this long after frame 0 (frame 1 is the cover, already fully drawn)
LEAD = 0.28       # a frame's panel arrives this long before its line is spoken
XF = 0.1          # slot overlap; panels blur out just before the next blurs in
TAIL = 1.3        # hold after the last word
MUSIC_LUFS = -21  # constant beat under the voice (normalised to -16); the user asked for a clear voice
CARVE_STRENGTH = "0.5"  # v1 0.8 buried the bed; v2 0.45 competed with the voice
CARVE = PROJECT.parents[1] / "tools/vendor/hyperframes-audio/carve.mjs"  # packetpath/tools/vendor (hyperframes-audio)

# One frame per script line: composition id, template, spoken words the motion lands on (in the
# order they are spoken), and derived cues (name -> (base cue, offset)) for beats near a word.
FRAMES = [
    ("f01-hook", "01-hook.html", {"never": "never", "rank": "rank", "million": "million", "players": "players",
                                  "counting": "counting", "rows": "rows", "instead": "instead"}, {}),
    ("f02-table", "02-table.html", {"firstw": "first", "database": "database", "table": "table", "scores": "scores",
                                    "index": "index", "score": "score", "top": "top", "ten": "ten",
                                    "quick": "quick"}, {}),
    ("f03-count", "03-count.html", {"whats": "what's", "rank": "rank", "counting": "counting",
                                    "everyone": "everyone", "above": "above", "every": "every",
                                    "request": "request"}, {}),
    ("f04-zset", "04-zset.html", {"instead": "instead", "sorted": "sorted", "set": "set", "redis": "redis",
                                  "holds": "holds", "player": "player", "score": "score", "order": "order",
                                  "memory": "memory"}, {}),
    ("f05-cmds", "05-cmds.html", {"adding": "adding", "points": "points", "top": "top", "ten": "ten",
                                  "player": "player's", "rank": "rank", "fast": "fast", "command": "command"}, {}),
    ("f06-safe", "06-safe.html", {"still": "still", "write": "write", "scores": "scores", "database": "database",
                                  "rebuild": "rebuild", "set": "set", "redis": "redis", "loses": "loses"}, {}),
    ("f07-recap", "07-recap.html", {"sorted": "sorted", "ranks": "ranks", "database": "database",
                                    "safety": "safety", "counting": "counting", "million": "million"}, {}),
    ("f08-close", "08-close.html", {"save": "save", "interview": "interview", "follow": "follow",
                                    "n39": "thirty-nine"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"never", "rank", "million", "players", "counting", "rows"},
    {"database", "table", "index", "top", "ten", "quick"},
    {"rank", "counting", "everyone", "above", "every", "request"},
    {"sorted", "set", "redis", "order", "memory"},
    {"points", "top", "ten", "rank", "fast", "command"},
    {"write", "database", "rebuild", "redis", "loses"},
    {"sorted", "set", "ranks", "database", "safety", "counting"},
    {"save", "follow", "part", "thirty-nine"},
]

EPISODE = "38"
# Strip labels stay short (about 6 letters): the cubes sit ~136 px apart on screen.
STAGES = ["TABLE", "COUNT", "ZSET", "FAST", "SAFE"]
HOOK_STAGE = False  # the hook asks the question; stage 1 starts with frame 2
HIDE = False  # not a quiz: the strip names its stages from frame 1
# Step tag per frame (the recap and close share one); the tags spell the full names.
TAGS = ["THE QUESTION"] + ["STEP 0%d · %s" % (k + 1, s) for k, s in enumerate(
    ["A SQL TABLE", "WHAT'S MY RANK?", "REDIS SORTED SET", "ONE COMMAND EACH", "DATABASE TOO"])] + ["THE WHOLE IDEA"] * 2
RECAP_WORDS = [("ranks", 2), ("safety", 4)]  # spoken name -> stage


def load_beats():
    """Beat times of the music bed (assets/beats.json, a list of seconds), if there is one."""
    f = PROJECT / "assets" / "beats.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else []


def snap(t, beats, reach=0.18):
    """Move a panel change onto the nearest music beat when one is close enough."""
    near = min(beats, key=lambda b: abs(b - t), default=None)
    return round(near, 3) if near is not None and abs(near - t) <= reach else t


def norm(word):
    return re.sub(r"^[^\w]+|[^\w]+$", "", word.lower().replace("’", "'"))


def find(words, spec, after=0.0):
    for w in words:
        if norm(w["w"]) == spec and w["s"] >= after - 1e-6:
            return w
    raise SystemExit(f"cue word '{spec}' not found in: {' '.join(w['w'] for w in words)}")


def caption_groups(line_words, keys, max_chars=60):
    """Split a spoken line into on-screen groups: sentences, long ones halved at a comma or colon."""
    sentences, cur = [], []
    for w in line_words:
        cur.append(w)
        if re.search(r"[.?!]$", w["w"]):
            sentences.append(cur)
            cur = []
    if cur:
        sentences.append(cur)
    groups = []
    for s in sentences:
        text = " ".join(w["w"] for w in s)
        if len(text) <= max_chars:
            groups.append(s)
            continue
        mid, best, pos = len(text) / 2, None, 0
        for i, w in enumerate(s[:-1]):
            pos += len(w["w"]) + 1
            if re.search(r"[,:]$", w["w"]) and (best is None or abs(pos - mid) < abs(best[1] - mid)):
                best = (i, pos)
        cut = best[0] + 1 if best else len(s) // 2
        groups += [s[:cut], s[cut:]]
    return [[{"w": w["w"], "s": w["s"], "e": w["e"], "k": norm(w["w"]) in keys} for w in g] for g in groups]


def render(template, values):
    text = (SRC / template).with_suffix(".tpl").read_text(encoding="utf-8")
    for key, value in values.items():
        text = text.replace(key, value)
    leftover = re.findall(r"/\*__\w+__\*/|__[A-Z]+__", text)
    if leftover:
        raise SystemExit(f"{template}: unfilled placeholders {sorted(set(leftover))}")
    return text


def main():
    timing = json.loads((PROJECT / "assets" / "timing.json").read_text(encoding="utf-8"))
    lines = timing["lines"]
    if len(lines) != len(FRAMES):
        raise SystemExit(f"{len(lines)} script lines but {len(FRAMES)} frames")
    for line in lines:
        for w in line["words"]:
            w["s"] = round(w["s"] + VO_OFFSET, 3)
            w["e"] = round(w["e"] + VO_OFFSET, 3)
        line["start"], line["end"] = line["words"][0]["s"], line["words"][-1]["e"]

    total = round(lines[-1]["end"] + TAIL, 2)
    beats = load_beats()
    starts = [0.0] + [snap(round(line["start"] - LEAD, 3), beats) for line in lines[1:]]
    ends = starts[1:] + [total]

    css = (SRC / "base.css").read_text(encoding="utf-8")
    lib = " ".join(l.strip() for l in (SRC / "lib.js").read_text(encoding="utf-8").splitlines()
                   if l.strip() and not l.strip().startswith("//"))
    panel = (SRC / "panel.css").read_text(encoding="utf-8")
    scene = " ".join(l.strip() for l in (SRC / "scene.js").read_text(encoding="utf-8").splitlines()
                     if l.strip() and not l.strip().startswith("//"))
    OUT.mkdir(exist_ok=True)
    (OUT / "frames").mkdir(exist_ok=True)

    # Panels: one sub-composition per frame, cues in frame-local seconds.
    hosts = []
    for i, ((cid, template, specs, derived), line, start, end) in enumerate(zip(FRAMES, lines, starts, ends)):
        last = i == len(FRAMES) - 1
        slot = round(end - start + (0 if last else XF), 3)
        cues, after = {"in": 0.0, "out": round(end - start, 3), "dur": slot, "xf": XF, "last": last, "first": i == 0}, 0.0
        for name, spec in specs.items():
            w = find(line["words"], spec, after)
            cues[name] = round(w["s"] - start, 3)
            cues[name + "_e"] = round(w["e"] - start, 3)
            after = w["s"] + 0.001
        for name, (base, off) in derived.items():
            cues[name] = round(cues[base] + off, 3)
            cues[name + "_e"] = round(cues.get(base + "_e", cues[base]) + off, 3)
        cues["line_end"] = round(line["end"] - start, 3)
        (OUT / "frames" / template).write_text(render(f"frames/{template}", {
            "/*__CSS__*/": css, "/*__PANEL__*/": panel, "/*__LIB__*/": lib, "/*__SCENE__*/": scene,
            "/*__CUES__*/": "var CUES = " + json.dumps(cues) + ";", "__ID__": cid,
        }), encoding="utf-8")
        hosts.append(
            f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/frames/{template}" '
            f'data-start="{start}" data-duration="{slot}" data-track-index="{2 + i % 2}" data-track-kind="graphics" '
            f'data-width="1080" data-height="1920"></div>')

    # Chrome: header, progress, stage strip, panel frame and step tag (global time).
    # Stage 1 lights during the hook (on "server"); each later frame lights the next stage and the
    # one before it gets its check. The recap relights the stages it names.
    recap, r_after, recap_times = lines[6]["words"], 0.0, []
    for spec, _ in RECAP_WORDS:
        w = find(recap, spec, r_after)
        recap_times.append(w["s"])
        r_after = w["s"] + 0.001
    n = len(STAGES)
    chrome_cues = {
        "total": total,
        "frames": starts,
        "stageOn": starts[1:n + 1] if not HOOK_STAGE else [round(lines[0]["end"] - 1.0, 3)] + starts[1:n],
        "check": starts[2:n + 2] if not HOOK_STAGE else starts[1:n + 1],
        "recap": recap_times,
        "recapIdx": [k for _, k in RECAP_WORDS],
        "follow": find(lines[-1]["words"], "follow")["s"],
        "stages": STAGES,
        "tags": TAGS,
        "episode": EPISODE,
        "hide": HIDE,
    }
    (OUT / "chrome.html").write_text(render("chrome.html", {
        "/*__CSS__*/": css, "/*__LIB__*/": lib, "/*__CUES__*/": "var CUES = " + json.dumps(chrome_cues) + ";",
    }), encoding="utf-8")

    # Captions: every group on one track.
    groups = []
    for line, keys in zip(lines, KEYWORDS):
        groups += caption_groups(line["words"], keys)
    (OUT / "captions.html").write_text(render("captions.html", {
        "/*__CSS__*/": css, "/*__CUES__*/": "var CAPS = " + json.dumps({"total": total, "groups": groups}) + ";",
    }), encoding="utf-8")

    ticks = "\n".join(
        f'      <audio id="tick-{k + 1}" src="assets/tick.wav" data-start="{t}" data-duration="0.2" '
        f'data-track-index="6" data-volume="0.55"></audio>'
        for k, t in enumerate(chrome_cues["check"]))
    ticks += "\n" + "\n".join(
        f'      <audio id="whoosh-{k + 1}" src="assets/whoosh.wav" data-start="{max(0, t - 0.16):.3f}" '
        f'data-duration="0.45" data-track-index="8" data-volume="0.5"></audio>'
        for k, t in enumerate(starts[1:]))
    # Music bed (optional): trimmed to the film, levelled, faded, then carved under the voice.
    music, bed = PROJECT / "assets" / "music.mp3", ""
    if music.exists():
        level = (f"loudnorm=I={MUSIC_LUFS}:TP=-2:LRA=11,"
                 f"afade=t=in:d=0.12,afade=t=out:st={total - 1.6:.2f}:d=1.6")
        mlen = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                     str(music)], check=True, capture_output=True, text=True).stdout)
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(music)]
        if total > mlen and len(beats) > 40:
            # A film longer than the track: on a beat near its end, jump back 32 beats (8 bars) and play on, so
            # the bed never stops before the film does. The second piece starts 30 ms early for the crossfade.
            j = max(k for k, b in enumerate(beats) if b <= mlen - 2.0)
            cut, back = beats[j], beats[j - 32] - 0.03
            cmd += ["-filter_complex", f"[0:a]atrim=0:{cut},asetpts=N/SR/TB[a];[0:a]atrim={back:.3f},asetpts=N/SR/TB[b];"
                                       f"[a][b]acrossfade=d=0.03[m];[m]atrim=0:{total},{level}"]
        else:
            cmd += ["-af", f"atrim=0:{total},{level}"]
        subprocess.run(cmd + ["-ar", "44100", "-c:a", "libmp3lame", "-b:a", "192k",
                              str(PROJECT / "assets" / "music-bed.mp3")], check=True)
        bed = (f'      <audio id="bed" src="assets/music-bed.mp3" data-start="0" data-duration="{total}" '
               f'data-track-index="7" data-volume="1"></audio>')

    (PROJECT / "index.html").write_text(render("index.html", {
        "__TOTAL__": str(total), "__VO__": str(VO_OFFSET), "__VODUR__": str(round(timing["duration"], 3)),
        "/*__CSS__*/": css, "<!--__HOSTS__-->": "\n".join(hosts), "<!--__TICKS__-->": ticks,
        "<!--__BED__-->": bed,
    }), encoding="utf-8")
    if bed:
        subprocess.run(["node", str(CARVE), "--comp", "index.html", "--bed", "bed", "--voice", "vo", "--strength", CARVE_STRENGTH],
                       cwd=PROJECT, check=True)

    print(f"built {len(FRAMES)} frames, {len(groups)} caption groups, total {total}s")
    for (cid, _, _, _), s, e in zip(FRAMES, starts, ends):
        print(f"  {cid:12} {s:6.2f} - {e:6.2f}  ({e - s:4.2f}s)")


if __name__ == "__main__":
    main()
