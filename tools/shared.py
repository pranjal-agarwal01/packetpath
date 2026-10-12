"""Shared helpers for every Packet Path episode (each episode's tools/ add this folder to sys.path).

Kept here so the channel does not depend on the recipe series' pipeline/ folder. Machine paths
(HyperFrames CLI, whisper.cpp, the vendored script-align) come from tools/machine.py.
"""
import hashlib
import os
import subprocess
from pathlib import Path

from machine import SCRIPT_ALIGN, hyperframes, whisper_cli  # noqa: F401  (SCRIPT_ALIGN is re-exported)


def file_hash(path):
    return hashlib.sha1(Path(path).read_bytes()).hexdigest()[:16]


def media_duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         check=True, capture_output=True, text=True)
    return float(out.stdout.strip())


def transcribe(audio, workdir):
    """Local whisper.cpp transcript through HyperFrames (cached per take)."""
    workdir = Path(workdir)
    marker, transcript = workdir / "transcript.source", workdir / "transcript.json"
    digest = file_hash(audio)
    if transcript.exists() and marker.exists() and marker.read_text() == digest:
        return transcript
    cli = whisper_cli()
    if not cli:
        # Without it the HyperFrames CLI would clone and compile whisper.cpp's latest commit on its own.
        raise SystemExit("whisper.cpp v1.9.5 is not built on this machine; run python tools/doctor.py (SETUP.md step 3)")
    env = dict(os.environ, HYPERFRAMES_WHISPER_PATH=cli)
    subprocess.run(hyperframes("transcribe", audio, "--dir", workdir, "--model", "small.en", "--language", "en"),
                   check=True, env=env)
    marker.write_text(digest)
    return transcript
