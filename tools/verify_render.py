"""Prove this machine makes the same video: re-render a posted episode from its sources and compare it with what
was posted (the last step of SETUP.md, and after any change to tools/hf.mjs's version).

    python tools/verify_render.py              # sd06 (Token bucket, 44 s), a few minutes
    python tools/verify_render.py sd03         # any posted episode: sdNN

Renders with the posting settings (delivery quality, 30 fps) into the episode's renders/sdNN-verify.mp4 (not in git)
and compares it with posts/sdNN/packet-path-sdNN.mp4: picture SSIM, length and loudness. PASS means SSIM 0.985+,
length within one frame and loudness within 0.5 LU. Small GPU or ffmpeg differences between machines stay well
inside that.
"""
import re
import subprocess
import sys
from pathlib import Path

from machine import hyperframes

ROOT = Path(__file__).resolve().parent.parent


def seconds(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def ssim(a, b):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(a), "-i", str(b), "-lavfi", "[0:v][1:v]ssim",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.search(r"All:([0-9.]+)", err).group(1))


def lufs(path):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", err)[-1])


def main(key="sd06"):
    key = key.lower()
    folders = sorted((ROOT / "episodes").glob(f"{key}-*"))
    ref = ROOT / "posts" / key / f"packet-path-{key}.mp4"
    if not folders or not ref.is_file():
        raise SystemExit(f"{key}: needs episodes/{key}-*/ and {ref.relative_to(ROOT)}")
    ep = folders[0]
    out = ep / "renders" / f"{key}-verify.mp4"
    out.parent.mkdir(exist_ok=True)
    subprocess.run(hyperframes("render", "--quality", "delivery", "--fps", 30, "--workers", 4, "--output", out),
                   cwd=ep, check=True)
    s = ssim(out, ref)
    d_new, d_ref = seconds(out), seconds(ref)
    l_new, l_ref = lufs(out), lufs(ref)
    ok = s >= 0.985 and abs(d_new - d_ref) <= 1 / 30 + 0.01 and abs(l_new - l_ref) <= 0.5
    print(f"{key}: SSIM {s:.4f} vs the posted copy, length {d_new:.2f}s (posted {d_ref:.2f}s), "
          f"loudness {l_new:.1f} LUFS (posted {l_ref:.1f}): {'PASS' if ok else 'FAIL'}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main(*(sys.argv[1:2] or ["sd06"]))
