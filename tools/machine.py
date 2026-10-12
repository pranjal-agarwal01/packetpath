"""Where this machine's shared tools are, so the channel's scripts run on any PC (see SETUP.md).

    from machine import hyperframes, whisper_cli, whisper_model, SCRIPT_ALIGN, CARVE

    subprocess.run(hyperframes("check"), cwd=episode)                    # the pinned HyperFrames CLI (tools/hf.mjs)
    env["HYPERFRAMES_WHISPER_PATH"] = whisper_cli()                      # whisper.cpp v1.9.5, small.en

Everything else (ffmpeg, node, python packages) is found on PATH. `python tools/doctor.py` checks it all.
"""
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT_ALIGN = ROOT / "tools/vendor/script-align/script_align.py"
CARVE = ROOT / "tools/vendor/hyperframes-audio/carve.mjs"
WHISPER_TAG = "v1.9.5"
WHISPER_MODEL_NAME = "ggml-small.en.bin"
WHISPER_MODEL_BYTES = 487614201          # the model the first PC used; doctor.py compares sizes
WHISPER_HOME = Path.home() / ".cache/hyperframes/whisper"


def hyperframes(*args):
    """The command line for the pinned HyperFrames CLI (tools/hf.mjs) with these arguments."""
    return ["node", str(ROOT / "tools/hf.mjs"), *map(str, args)]


def whisper_cli():
    """whisper.cpp's CLI: $HYPERFRAMES_WHISPER_PATH, the local build, then PATH. None if missing."""
    env = os.environ.get("HYPERFRAMES_WHISPER_PATH")
    if env and Path(env).is_file():
        return env
    exe = "whisper-cli.exe" if os.name == "nt" else "whisper-cli"
    build = WHISPER_HOME / f"whisper.cpp-{WHISPER_TAG}" / "build" / "bin"
    for p in (build / exe, build / "Release" / exe):
        if p.is_file():
            return str(p)
    return shutil.which("whisper-cli")


def whisper_model():
    """The small.en model in HyperFrames' cache, where `hyperframes transcribe --model small.en` reads it."""
    p = WHISPER_HOME / "models" / WHISPER_MODEL_NAME
    return str(p) if p.is_file() else None
