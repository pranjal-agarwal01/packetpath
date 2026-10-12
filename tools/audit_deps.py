"""Audit the Packet Path folder for anything it depends on outside itself (run by tools/doctor.py).

    python tools/audit_deps.py            # report; exit 1 if anything outside the folder is still needed

Scans the code the channel runs (.py .js .mjs .html .tpl .css .json), skipping node_modules, renders, snapshots,
HyperFrames' preview cache, _archive/ and setup/claude-skills, and sorts every outside reference into:

  MACHINE   tools installed once per machine: the whisper.cpp build and model (~/.cache/hyperframes/whisper, found
            by tools/machine.py) and Claude's skills folder. HyperFrames itself is pinned in tools/hf.mjs.
            Listed, not copied; `python tools/doctor.py` checks them.
  OUTSIDE   files elsewhere on this PC (another channel's folder, a skill's script, Downloads/...). Fix: copy them
            into this folder (tools/vendor/, reference/, ...) and point the code at the copy. Never move the original.
  NETWORK   libraries loaded from a CDN at render time. Fix: keep a pinned copy in vendor/ and copy it into each
            episode's assets/vendor/ (HyperFrames serves only files inside the project).
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"node_modules", "renders", "snapshots", ".git", "__pycache__", ".hyperframes", "_archive", "align",
             "takes", "claude-skills"}
EXTS = {".py", ".js", ".mjs", ".html", ".tpl", ".css", ".json"}

MACHINE = [
    (re.compile(r"\.claude[/\\]vendor[/\\]hyperframes"), "the first PC's HyperFrames launcher (named in a comment; tools/hf.mjs pins the same CLI)"),
    (re.compile(r"\.cache[/\\]hyperframes[/\\]whisper"), "whisper.cpp build and model"),
    (re.compile(r"\.claude[/\\]skills"), "Claude's skills folder (doctor.py --fix copies setup/claude-skills there)"),
]
OUTSIDE = [
    re.compile(r"[A-Za-z]:[/\\]{1,2}Users[/\\]{1,2}[^\"'\s]+"),          # absolute Windows paths
    re.compile(r"Path\.home\(\)\s*/\s*\"[^\"]+\""),                       # Path.home() / "..."
    re.compile(r"~/[A-Za-z.][^\"'\s)]*"),                                  # ~/...
    re.compile(r"(?:\.\./){3,}[^\"'\s)]*"),                                # ../../../ climbing out of an episode
]
NETWORK = re.compile(r"https?://(?:cdn\.jsdelivr\.net|unpkg\.com|cdnjs\.cloudflare\.com|fonts\.googleapis\.com|fonts\.gstatic\.com)[^\"'\s)]*")


def files():
    for p in ROOT.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue
        rel = p.relative_to(ROOT)
        if any(part in SKIP_DIRS for part in rel.parts):
            continue
        if p == Path(__file__).resolve() or p.name in ("package-lock.json", "timing.json", "beats.json"):
            continue
        yield p


def inside(ref, path):
    """True when a relative ../ reference still resolves inside the folder."""
    if not ref.startswith("../"):
        return False
    target = (path.parent / ref.split("?")[0]).resolve()
    try:
        target.relative_to(ROOT)
        return True
    except ValueError:
        return False


def main():
    found = {"MACHINE": {}, "OUTSIDE": {}, "NETWORK": {}}
    for p in files():
        text = p.read_text(encoding="utf-8", errors="replace")
        rel = str(p.relative_to(ROOT))
        for line in text.splitlines():
            machine_hit = False
            for rx, label in MACHINE:
                if rx.search(line):
                    found["MACHINE"].setdefault(label, set()).add(rel)
                    machine_hit = True
            if not machine_hit:
                for rx in OUTSIDE:
                    for m in rx.findall(line):
                        if inside(m, p):
                            continue
                        found["OUTSIDE"].setdefault(m.strip(), set()).add(rel)
            for m in NETWORK.findall(line):
                found["NETWORK"].setdefault(m, set()).add(rel)
    for kind in ("OUTSIDE", "NETWORK", "MACHINE"):
        items = found[kind]
        print(f"\n{kind} ({len(items)})")
        for ref, where in sorted(items.items()):
            print(f"  {ref}\n      used in: {', '.join(sorted(where))}")
    bad = len(found["OUTSIDE"]) + len(found["NETWORK"])
    print(f"\n{'SELF-CONTAINED' if not bad else f'{bad} outside dependencies to bring in'} "
          f"(machine-level tools listed above are allowed)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
