# Packet Path

Faceless system-design reels for Instagram (@packetpath1210) and YouTube Shorts. Everything for
this channel lives in this folder, which is the private repo `github.com/pranjal-agarwal01/packetpath`.
It shares nothing with the other channels except the machine-level tools (ffmpeg, Node, Python,
whisper.cpp). On a new machine, clone it and say **"setup"** (see `SETUP.md`).

Read `CHANNEL.md` first: format rules, the calm-visual rules, content pillars, the episode list
and the profile copy.

## Folder map

| Path | What it is |
|---|---|
| `CHANNEL.md` | The plan: format, voice, music, visual rules, pillars, episode list, profile |
| `TOPICS.md` | The next 300 episodes in posting order, with target dates and where to check facts |
| `episodes/sdNN-<slug>/` | One HyperFrames project per episode (script, voice takes, music, templates, compositions) |
| `posts/sdNN/` | What went up: the final video, the cover, the caption and the links (`POSTED.md`), plus `carousel/` when the episode has one |
| `brand/` | Profile picture, reel cover template, fonts, `render.py` for stills |
| `SCHEDULE.md` | Every episode's date, links and status, plus the last scheduled day |
| `CLAUDE.md` | How Claude works here: the "packetpath" / "GO" / "setup" triggers, the full episode flow, posting steps, machines |
| `SETUP.md` | Setting up a new machine, and what "the same results" means |
| `tools/hf.mjs` | The HyperFrames CLI pinned to 0.8.112 (`node ../../tools/hf.mjs check` from an episode) |
| `tools/machine.py` | Where this machine's tools are (HyperFrames, whisper.cpp, the vendored script-align and carve) |
| `tools/doctor.py` | Checks the machine (`--fix` installs what's missing, after the user's OK) |
| `tools/verify_render.py` | Re-renders a posted episode and compares it with what was posted |
| `tools/audit_deps.py` | Checks that nothing in the folder points outside it |
| `tools/shared.py` | Helpers every episode's tools import (whisper transcript, media length) |
| `tools/epkit.py`, `tools/templates/` | Writes a new episode's panel templates, recap/close panels and build config |
| `tools/generators/` | The generators that made Episodes 03–06, as worked examples |
| `tools/carousel.py` | Turns a finished episode into an 8-slide Instagram carousel (template: `tools/templates/carousel.html`) |
| `tools/ig/` | Quality checks: hook score, caption lint, human-tone score (vendored, MIT) |
| `tools/vendor/` | Copied tools: script-align (word timings to the script), the audio carve (HyperFrames, Apache-2.0) |
| `tools/mbs_file_input.js` | Lets the browser tools upload a video in Meta Business Suite |
| `tools/mbs_carousel_batch.py` | Prints the browser steps that schedule one carousel in Business Suite's post composer |
| `vendor/gsap/` | GSAP 3.14.2, copied into each episode's `assets/vendor/` (renders don't touch the network) |
| `setup/claude-skills/` | The HyperFrames skills (0.8.112) that `doctor.py --fix` installs on a new machine |
| `reference/` | The reel the format was modelled on (another creator's; for reference only) |
| `_archive/` | Earlier template versions of Episode 01 (v1, v3) |

## Make the next episode

The full flow, with every command and quality gate, is in `CLAUDE.md` ("The flow for one episode"). In short:
copy the latest episode, write an 8-line script, record one Todd take, run `voice_timing.py` and `pace.py`,
write the panels with a generator, `build.py`, `hf check`, look at the snapshots, render, caption, schedule.
