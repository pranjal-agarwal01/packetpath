"""Make an Instagram carousel (eight 1080x1350 slides) from a finished episode.

    python tools/carousel.py sd28
    python tools/carousel.py sd28 --fresh    # take the panel snapshots again

The slides are stills of the reel: the cover, the five steps (each with its spoken line in full, keywords
underlined as in the captions), a cheat sheet, and a close with the recap line, save and follow. The
pictures are the reel's own strip and panels, snapshotted with the pinned HyperFrames CLI (--describe false)
just before each panel fades out, so they are fully drawn. The words come from SCRIPT.md, the keywords and
step tags from the episode's tools/build.py, and the cheat sheet from the episode's carousel.json:

    {"cover": "Your design needs two kinds of requirements.",        (optional; default: script line 1)
     "lines": {"5": "*200* means *OK.* *404*, not *found.*"},          (optional: script lines 2-7 as read, not
                                                                     spoken; *word* marks a keyword)
     "title": "GET vs POST",                                         (optional cheat sheet title; default: the
                                                                     YouTube title)
     "sheet": ["What the system does: ...", ... five rows ...],      (a row may be ["LABEL", "text"])
     "takeaway": "WRITE BOTH LISTS FIRST"}                           (optional pill under the rows)

A script spells numbers out for the voice ("four oh four"); give those lines in "lines" with digits. Keep the
cheat sheet's title to one line and its rows to about 50 characters, or its text shrinks below 30 px.

Writes posts/sdNN/carousel/01.png .. 08.png. Snapshots and the slide page go to the episode's
snapshots/carousel/ (not in git).
"""
import argparse
import importlib.util
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
W, H = 1080, 1350
STRIP = (585, 781)    # reel rows that hold the stage strip, checks included
PANEL = (862, 1546)   # reel rows that hold the panel, brackets included
SETTLE = 0.45         # a panel starts to fade 0.32 s before the next one; snapshot just before that
HANDLE = "@packetpath1210"
MORE = "A new system design question every day."


def episode_dir(ep):
    found = sorted((ROOT / "episodes").glob(f"{ep}-*"))
    if not found:
        raise SystemExit(f"no episodes/{ep}-* folder")
    return found[0]


def load_build(ep_dir):
    spec = importlib.util.spec_from_file_location(f"build_{ep_dir.name.replace('-', '_')}", ep_dir / "tools/build.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def script_lines(ep_dir):
    text = (ep_dir / "SCRIPT.md").read_text(encoding="utf-8")
    blocks = re.findall(r"^## Line \d+\s*\n+((?: {4}.*(?:\n|$))+)", text, re.M)
    return [" ".join(l.strip() for l in b.splitlines() if l.strip()) for b in blocks]


def chrome_cues(ep_dir):
    html = (ep_dir / "compositions/chrome.html").read_text(encoding="utf-8")
    return json.loads(re.search(r"var CUES = (\{.*?\});", html).group(1))


def snapshot(ep_dir, times, out, fresh):
    """Full 1080x1920 frames of the reel at the given times, as out/frame-NN.png."""
    want = [out / f"frame-{i:02d}.png" for i in range(len(times))]
    stamp = out / "times.json"
    if not fresh and all(p.exists() for p in want) and stamp.exists() and json.loads(stamp.read_text()) == times:
        return want
    raw = out / "raw"
    shutil.rmtree(raw, ignore_errors=True)
    cmd = ["node", str(ROOT / "tools/hf.mjs"), "snapshot", "--describe", "false", "--no-end",
           "--at", ",".join(f"{t:.3f}" for t in times), "-o", str(raw)]
    subprocess.run(cmd, cwd=ep_dir, check=True, stdout=subprocess.DEVNULL)
    shots = sorted(raw.glob("frame-*.png"))
    if len(shots) != len(times):
        raise SystemExit(f"expected {len(times)} snapshots, got {len(shots)}")
    for src, dst in zip(shots, want):
        shutil.copyfile(src, dst)
    stamp.write_text(json.dumps(times))
    return want


def crop(frame, rows, dst):
    Image.open(frame).convert("RGB").crop((0, rows[0], 1080, rows[1])).save(dst)
    return dst.as_uri()


def words(text, keys, norm):
    return [{"w": w, "k": norm(w) in keys} for w in text.split()]


def marked(text):
    """An override line: *word* is a keyword. Only plain spaces split words, so "1 KB" stays one."""
    return [{"w": w.replace("*", ""), "k": w.startswith("*") and "*" in w[1:]} for w in text.split(" ") if w]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ep", help="episode, e.g. sd28")
    ap.add_argument("--fresh", action="store_true", help="take the snapshots again")
    args = ap.parse_args()

    ep_dir = episode_dir(args.ep)
    spec = json.loads((ep_dir / "carousel.json").read_text(encoding="utf-8"))
    build = load_build(ep_dir)
    lines = script_lines(ep_dir)
    cues = chrome_cues(ep_dir)
    frames = cues["frames"]
    if len(lines) != 8 or len(frames) != 8:
        raise SystemExit(f"expected 8 script lines and 8 panels, got {len(lines)} and {len(frames)}")

    work = ep_dir / "snapshots/carousel"
    work.mkdir(parents=True, exist_ok=True)
    # cover (frame 1 is already fully drawn), the five steps, and the end of the recap for the finished strip
    times = [0.0] + [round(frames[k + 1] - SETTLE, 3) for k in range(1, 6)] + [round(frames[7] - SETTLE, 3)]
    shots = snapshot(ep_dir, times, work, args.fresh)

    title = spec.get("title") or (ROOT / "posts" / args.ep / "youtube-title.txt").read_text(
        encoding="utf-8").split(" | ")[0].strip()
    names = [t.split(" · ", 1)[-1] for t in build.TAGS[1:6]]
    over = spec.get("lines", {})

    def line_words(k):
        return marked(over[str(k + 1)]) if str(k + 1) in over else words(lines[k], build.KEYWORDS[k], build.norm)
    rows = [r if isinstance(r, list) else [names[k], r] for k, r in enumerate(spec["sheet"])]
    if len(rows) != 5:
        raise SystemExit("carousel.json: the cheat sheet needs five rows")

    slides = [{"kind": "cover", "title": spec.get("cover", lines[0]),
               "strip": crop(shots[0], STRIP, work / "strip-0.png"), "panel": crop(shots[0], PANEL, work / "panel-0.png")}]
    for k in range(1, 6):
        slides.append({"kind": "step", "words": line_words(k),
                       "strip": crop(shots[k], STRIP, work / f"strip-{k}.png"),
                       "panel": crop(shots[k], PANEL, work / f"panel-{k}.png")})
    slides.append({"kind": "sheet", "tag": "CHEAT SHEET", "title": title, "rows": rows, "takeaway": spec.get("takeaway")})
    slides.append({"kind": "close", "words": line_words(6),
                   "strip": crop(shots[6], STRIP, work / "strip-6.png"), "more": MORE})

    fonts = ROOT / "brand/fonts"
    faces = "\n".join(
        f'@font-face {{ font-family: "{fam}"; src: url("{(fonts / f"{file}-{wt}.woff2").as_uri()}") format("woff2"); '
        f"font-weight: {wt}; }}"
        for fam, file, wts in [("Geist", "Geist", (400, 500, 600, 700)), ("Geist Mono", "GeistMono", (400, 500, 600))]
        for wt in wts)
    data = {"episode": build.EPISODE, "handle": HANDLE, "slides": slides}
    page = (ROOT / "tools/templates/carousel.html").read_text(encoding="utf-8")
    page = page.replace("/*__FONTS__*/", faces).replace("/*__DATA__*/", "var DATA = " + json.dumps(data) + ";")
    page_file = work / "slides.html"
    page_file.write_text(page, encoding="utf-8")

    out = ROOT / "posts" / args.ep / "carousel"
    out.mkdir(parents=True, exist_ok=True)
    for old in out.glob("[0-9][0-9].png"):
        old.unlink()
    with sync_playwright() as p:
        browser = p.chromium.launch()
        tab = browser.new_page(viewport={"width": W, "height": H * len(slides)}, device_scale_factor=1)
        tab.goto(page_file.as_uri())
        tab.wait_for_function("window.__ready === true")
        overflow = tab.evaluate("window.__overflow")
        sheet_size = tab.evaluate("window.__sheetSize")
        for i in range(len(slides)):
            tab.screenshot(path=str(out / f"{i + 1:02d}.png"), clip={"x": 0, "y": i * H, "width": W, "height": H})
        browser.close()

    sheet = Image.new("RGB", (4 * 270 + 5 * 12, 2 * 338 + 3 * 12), (40, 40, 38))
    for i in range(len(slides)):
        im = Image.open(out / f"{i + 1:02d}.png").resize((270, 338), Image.LANCZOS)
        sheet.paste(im, (12 + (i % 4) * 282, 12 + (i // 4) * 350))
    sheet.save(work / "contact.png")
    print(f"wrote {len(slides)} slides to {out}  (contact sheet: {work / 'contact.png'}, cheat sheet text {sheet_size} px)")
    if sheet_size < 30:
        print("NOTE: the cheat sheet text shrank below 30 px; shorten its title or rows")
    if overflow:
        print(f"WARNING: {overflow} text block(s) still overflow at the smallest size; shorten them")
        sys.exit(1)


if __name__ == "__main__":
    main()
