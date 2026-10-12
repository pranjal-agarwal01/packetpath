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

VO_OFFSET = 0.3   # voice starts this long after frame 0, so the strip can draw in first
LEAD = 0.28       # a frame's panel arrives this long before its line is spoken
XF = 0.1          # slot overlap; panels blur out just before the next blurs in
TAIL = 1.3        # hold after the last word
MUSIC_LUFS = -21  # constant beat under the voice (normalised to -16); the user asked for a clear voice
CARVE_STRENGTH = "0.5"  # v1 0.8 buried the bed; v2 0.45 competed with the voice
CARVE = PROJECT.parents[1] / "tools/vendor/hyperframes-audio/carve.mjs"  # packetpath/tools/vendor (hyperframes-audio)

# One frame per script line: composition id, template, spoken words the motion lands on, and
# derived cues (name -> (base cue, offset)) for beats that hang off a nearby word.
FRAMES = [
    ("f01-hook", "01-hook.html", {"type": "type", "google": "google.com", "enter": "enter", "there": "there",
                                  "seven": "seven", "happened": "happened"},
     {"name": ("happened", 0.0)}),
    ("f02-url", "02-url.html", {"first": "first", "browser": "browser", "checks": "checks", "knows": "knows",
                                "address": "address"},
     {"reads": ("browser", 0.0), "url": ("browser", 0.1), "memory": ("checks", 0.0), "recently": ("knows", 0.0)}),
    ("f03-dns", "03-dns.html", {"asks": "asks", "dns": "dns", "phone": "phone", "ip": "ip", "address": "address"},
     {"hey": ("asks", 0.2), "where": ("phone", 0.1), "replies": ("ip", -0.15), "number": ("ip", 0.0)}),
    ("f04-tcp", "04-tcp.html", {"knocks": "knocks", "door": "door", "thats": "that's", "tcp": "tcp",
                                "handshake": "handshake"},
     {"hello1": ("thats", 0.0), "hello2": ("tcp", 0.0), "great": ("handshake", 0.0), "talk": ("handshake_e", 0.1)}),
    ("f05-tls", "05-tls.html", {"next": "next", "tls": "tls", "locks": "locks", "connection": "connection",
                                "nobody": "nobody", "snoop": "snoop"},
     {"snoops": ("in", 0.3), "id": ("tls", 0.0), "certificate": ("tls", 0.0), "both": ("tls_e", 0.1),
      "key": ("locks", 0.0), "encrypted": ("nobody", -0.1)}),
    ("f06-http", "06-http.html", {"now": "now", "asks": "asks", "page": "page"},
     {"get": ("asks", 0.3), "home": ("page", 0.0)}),
    ("f07-server", "07-server.html", {"server": "server", "builds": "builds", "sends": "sends", "back": "back"},
     {"load": ("in", 0.2), "servers": ("server", 0.0), "grabbing": ("builds", 0.0), "cache": ("builds", 0.25),
      "database": ("builds", 0.55), "database_e": ("sends", -0.1)}),
    ("f08-render", "08-render.html", {"finally": "finally", "paints": "paints", "screen": "screen"},
     {"html": ("finally", 0.0), "flies": ("finally", 0.25), "reads": ("finally", 0.4), "css": ("finally", 0.75),
      "javascript": ("finally", 0.75), "pixel": ("screen", 0.0)}),
    ("f09-recap", "09-recap.html", {"url": "url", "dns": "dns", "tcp": "tcp", "tls": "tls", "http": "http",
                                    "server": "server", "render": "render", "all": "all", "second": "second"},
     {"seven": ("all", 0.0)}),
    ("f10-close", "10-close.html", {"save": "save", "interview": "interview", "follow": "follow", "two": "two"}, {}),
]

# Words shown white and underlined in the captions, per line.
KEYWORDS = [
    {"google.com", "enter", "seven", "things"},
    {"knows", "address"},
    {"dns", "phone", "book", "ip", "address"},
    {"knocks", "door", "tcp", "handshake"},
    {"tls", "locks", "snoop"},
    {"asks", "page"},
    {"server", "builds", "sends"},
    {"paints", "screen"},
    {"url", "dns", "tcp", "tls", "http", "server", "render", "second"},
    {"save", "follow", "part", "two"},
]

STAGES = ["URL", "DNS", "TCP", "TLS", "HTTP", "SERVER", "RENDER"]
ELAPSED = [0, 30, 60, 90, 120, 220, 450]  # typical cumulative ms, labelled as typical on screen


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
    OUT.mkdir(exist_ok=True)
    (OUT / "frames").mkdir(exist_ok=True)

    # Panels: one sub-composition per frame, cues in frame-local seconds.
    hosts = []
    for i, ((cid, template, specs, derived), line, start, end) in enumerate(zip(FRAMES, lines, starts, ends)):
        last = i == len(FRAMES) - 1
        slot = round(end - start + (0 if last else XF), 3)
        cues, after = {"in": 0.0, "out": round(end - start, 3), "dur": slot, "xf": XF, "last": last}, 0.0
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
            "/*__CSS__*/": css, "/*__PANEL__*/": panel, "/*__LIB__*/": lib,
            "/*__CUES__*/": "var CUES = " + json.dumps(cues) + ";", "__ID__": cid,
        }), encoding="utf-8")
        hosts.append(
            f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/frames/{template}" '
            f'data-start="{start}" data-duration="{slot}" data-track-index="{2 + i % 2}" data-track-kind="graphics" '
            f'data-width="1080" data-height="1920"></div>')

    # Chrome: header, progress, stage strip, panel frame, tag and elapsed readout (global time).
    recap = lines[8]["words"]
    r_after, recap_times = 0.0, []
    for spec in ["url", "dns", "tcp", "tls", "http", "server", "render"]:
        w = find(recap, spec, r_after)
        recap_times.append(w["s"])
        r_after = w["s"] + 0.001
    chrome_cues = {
        "total": total,
        "frames": starts,
        "stageOn": starts[1:8],
        "check": starts[2:9],
        "seven": find(lines[0]["words"], "seven")["s"],
        "recap": recap_times,
        "follow": find(lines[9]["words"], "follow")["s"],
        "stages": STAGES,
        "elapsed": ELAPSED,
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
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(music), "-af",
                        f"atrim=0:{total},loudnorm=I={MUSIC_LUFS}:TP=-2:LRA=11,"
                        f"afade=t=in:d=0.12,afade=t=out:st={total - 1.6:.2f}:d=1.6",
                        "-ar", "44100", "-c:a", "libmp3lame", "-b:a", "192k",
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
