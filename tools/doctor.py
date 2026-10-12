"""Check that this machine has everything the Packet Path channel needs (step 2 of SETUP.md).

    python tools/doctor.py          # read-only report; exit 1 if anything is missing
    python tools/doctor.py --fix    # also install what can be installed locally (ask the user first, see SETUP.md)

--fix installs: the Python packages (requirements.txt) and Playwright's Chromium, the npm packages from each
episode's package-lock.json (npm ci), the vendored GSAP into each episode, and the HyperFrames skills from
setup/claude-skills into ~/.claude/skills (only missing ones, never overwriting). It never installs ffmpeg, Node,
whisper.cpp or browsers; for those it prints the commands, because they are bigger installs the user approves.
"""
import filecmp
import importlib.metadata as meta
import re
import shutil
import socket
import subprocess
import sys
from pathlib import Path

import machine

ROOT = Path(__file__).resolve().parent.parent
SKILLS_SRC = ROOT / "setup/claude-skills"
SKILLS_DST = Path.home() / ".claude/skills"
REPO = "https://github.com/pranjal-agarwal01/packetpath.git"
results = []


def report(ok, name, detail="", fix=""):
    results.append(ok)
    print(f"[{'ok' if ok else '!!'}] {name}" + (f": {detail}" if detail else ""))
    if not ok and fix:
        for line in fix.splitlines():
            print(f"       {line}")


def run(cmd, cwd=None, timeout=600):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout, encoding="utf-8",
                           errors="replace", shell=(sys.platform == "win32" and cmd[0] in ("npm", "npx")))
        return r.returncode, (r.stdout + r.stderr).strip()
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, str(e)


def requirements():
    pins = {}
    for line in (ROOT / "requirements.txt").read_text().splitlines():
        m = re.match(r"([A-Za-z0-9_.-]+)==([\w.]+)", line.strip())
        if m:
            pins[m.group(1)] = m.group(2)
    return pins


def _installed(name):
    try:
        meta.version(name)
        return True
    except meta.PackageNotFoundError:
        return False


def check_python(fix):
    report(sys.version_info >= (3, 10), "Python 3.10+", sys.version.split()[0])
    pins = requirements()
    missing = []
    for name, want in pins.items():
        try:
            have = meta.version(name)
            report(True, f"{name}", have + ("" if have == want else f" (first PC used {want}; fine unless a check fails)"))
        except meta.PackageNotFoundError:
            missing.append(name)
    if missing and fix:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(ROOT / "requirements.txt")])
        missing = [n for n in missing if not _installed(n)]
    for name in missing:
        report(False, name, "not installed", "python -m pip install -r requirements.txt")
    if not _installed("playwright"):
        return
    probe = [sys.executable, "-c", "from playwright.sync_api import sync_playwright as s\n"
             "with s() as p: p.chromium.launch().close()"]
    code, out = run(probe, timeout=120)
    if code and fix:
        subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"])
        code, out = run(probe, timeout=120)
    report(code == 0, "Playwright Chromium (brand/render.py stills)", "" if code == 0 else out.splitlines()[-1][:120],
           "python -m playwright install chromium")


def check_programs():
    code, out = run(["node", "--version"])
    found = re.findall(r"v(\d+)", out) if code == 0 else []
    report(bool(found) and int(found[0]) >= 20, "Node.js 20+", out if code == 0 else "not found",
           "Install Node.js 22 LTS from nodejs.org (the first PC uses v22.18.0)")
    code, out = run(["npm", "--version"])
    report(code == 0, "npm", out if code == 0 else "not found", "Comes with Node.js")
    for tool in ("ffmpeg", "ffprobe"):
        code, out = run([tool, "-version"])
        report(code == 0, tool, out.splitlines()[0][:70] if code == 0 else "not found",
               "Windows: winget install Gyan.FFmpeg | macOS: brew install ffmpeg | Linux: apt install ffmpeg\n"
               "(the first PC uses ffmpeg 8.1.1)")
    code, out = run(["git", "--version"])
    report(code == 0, "git", out if code == 0 else "not found", "Install git from git-scm.com")


def check_hyperframes():
    code, out = run(machine.hyperframes("--version"), cwd=ROOT, timeout=600)
    ok = code == 0 and "0.8.112" in out
    report(ok, "HyperFrames CLI 0.8.112 (node tools/hf.mjs)", out.splitlines()[-1][:80] if out else "",
           "Needs Node.js and internet once (npx downloads hyperframes@0.8.112 into the npm cache)")


def check_whisper():
    cli, model = machine.whisper_cli(), machine.whisper_model()
    d = machine.WHISPER_HOME / f"whisper.cpp-{machine.WHISPER_TAG}"
    report(bool(cli), f"whisper.cpp {machine.WHISPER_TAG} (word timings for new voice takes)", cli or "not found",
           f"Ask the user first (a compiler build, about 5 minutes). Needs cmake and a C++ compiler:\n"
           f"git clone --depth 1 --branch {machine.WHISPER_TAG} https://github.com/ggml-org/whisper.cpp \"{d}\"\n"
           f"cmake -S \"{d}\" -B \"{d}/build\" -DCMAKE_BUILD_TYPE=Release\n"
           f"cmake --build \"{d}/build\" --config Release -j\n"
           f"Or point HYPERFRAMES_WHISPER_PATH at an existing whisper-cli built from {machine.WHISPER_TAG}.")
    size_ok = bool(model) and Path(model).stat().st_size == machine.WHISPER_MODEL_BYTES
    report(size_ok, f"whisper model {machine.WHISPER_MODEL_NAME}",
           (model + ("" if size_ok else " (size differs from the first PC's)")) if model else "not found",
           f"Ask the user first (488 MB). Download\n"
           f"https://huggingface.co/ggerganov/whisper.cpp/resolve/main/{machine.WHISPER_MODEL_NAME}\n"
           f"to \"{machine.WHISPER_HOME / 'models' / machine.WHISPER_MODEL_NAME}\"")


def check_npm(fix):
    for lock in sorted((ROOT / "episodes").glob("*/package-lock.json")):
        folder = lock.parent
        rel = folder.relative_to(ROOT).as_posix()
        ok = (folder / "node_modules/hyperframes").is_dir() and (folder / "node_modules/@hyperframes/core").is_dir()
        if not ok and fix:
            code, out = run(["npm", "ci", "--no-audit", "--no-fund"], cwd=folder, timeout=900)
            ok = code == 0
        report(ok, f"npm packages in {rel}", "" if ok else "not installed", f"cd {rel} && npm ci")


def _differs(a, b):
    c = filecmp.dircmp(a, b)
    if c.left_only or c.diff_files or c.funny_files:
        return True
    return any(_differs(Path(a) / d, Path(b) / d) for d in c.common_dirs)


def check_episode_vendor(fix):
    src = ROOT / "vendor"
    for ep in sorted((ROOT / "episodes").iterdir()):
        if not (ep / "src").is_dir():
            continue
        dst = ep / "assets/vendor"
        ok = dst.is_dir() and not _differs(src, dst)
        if not ok and fix:
            shutil.copytree(src, dst, dirs_exist_ok=True)
            ok = not _differs(src, dst)
        report(ok, f"vendored GSAP in {ep.name}", "" if ok else "missing or different from vendor/",
               f"copy vendor/ to episodes/{ep.name}/assets/vendor/")


def check_skills(fix):
    for skill in sorted(p for p in SKILLS_SRC.iterdir() if p.is_dir()):
        dst = SKILLS_DST / skill.name
        ok = (dst / "SKILL.md").is_file()
        if not ok and fix:
            shutil.copytree(skill, dst)
            ok = True
        report(ok, f"Claude skill {skill.name}", "" if ok else "not in ~/.claude/skills",
               f"copy setup/claude-skills/{skill.name} to ~/.claude/skills/ (then restart Claude Code)")


def check_audit():
    code, out = run([sys.executable, str(ROOT / "tools/audit_deps.py")])
    report(code == 0, "folder self-contained (tools/audit_deps.py)", out.splitlines()[-1] if out else "")


def check_git():
    code, out = run(["git", "remote", "get-url", "origin"], cwd=ROOT)
    report(code == 0, "git remote origin", out if code == 0 else "not set", f"git remote add origin {REPO}")


def check_machine_row():
    host = socket.gethostname()
    text = (ROOT / "CLAUDE.md").read_text(encoding="utf-8")
    ok = f"| `{host}` |" in text
    report(ok, f"this machine ({host}) in CLAUDE.md's Machines table", "",
           "Claude does this with the user (SETUP.md step 4): find the Chrome profiles logged in to Business Suite\n"
           "and YouTube Studio, check the names on screen, add the row.")


def main():
    fix = "--fix" in sys.argv[1:]
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    print(f"Packet Path doctor on {socket.gethostname()} ({sys.platform}){' with --fix' if fix else ''}\n")
    check_programs()
    check_python(fix)
    check_hyperframes()
    check_whisper()
    check_npm(fix)
    check_episode_vendor(fix)
    check_skills(fix)
    check_audit()
    check_git()
    check_machine_row()
    bad = results.count(False)
    print(f"\n{'READY' if not bad else f'{bad} to fix'}"
          + ("" if bad else ". Last step: python tools/verify_render.py (proves the same video comes out)."))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
