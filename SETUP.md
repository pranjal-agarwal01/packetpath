# Setting up Packet Path on a new machine

The whole channel is in this repo: rules, the topic list, brand, fonts, music, sound effects, every voice take,
every episode's sources, the posted videos, the tools and the pinned libraries. A new machine needs its programs,
its logins, and one check that it makes the same video. Saying **"setup"** to Claude Code in this folder runs
all of it.

## You do first (about 15 minutes)

1. Install the programs:
   - **Windows:** `winget install Git.Git OpenJS.NodeJS.LTS Python.Python.3.12 Gyan.FFmpeg`
   - **macOS:** `brew install git node python ffmpeg`
   - Plus Claude Code (desktop app or CLI), signed in to the same claude.ai account as the first PC, so the
     ElevenLabs connector and its credits come with it.
2. Clone the repo (GitHub asks you to sign in once):
   `git clone https://github.com/pranjal-agarwal01/packetpath.git packetpath`
3. Open the `packetpath` folder in Claude Code and say **setup**.

## Claude does on "setup"

1. **Update and read.** `git pull --rebase`, then read `CLAUDE.md`, `README.md` and this file.
2. **Check the machine.** Run `python tools/doctor.py` and show the user the list. Ask once: "OK to install the
   missing Python packages, Playwright's Chromium, the npm packages and the HyperFrames skills?" On yes, run
   `python tools/doctor.py --fix`. If skills were added, tell the user they load in the next Claude Code session.
3. **whisper.cpp** (needed only for new voice takes' word timings). If the doctor shows it missing, ask the user
   first: it is a compiler build (Windows: `winget install Kitware.CMake` plus Visual Studio Build Tools with C++;
   macOS: `xcode-select --install` and `brew install cmake`) and a 488 MB model. On yes, run the commands the doctor
   prints (tag v1.9.5, model ggml-small.en.bin, the same as the first PC). Never let `hyperframes transcribe` build
   its own: `tools/shared.py` refuses to transcribe until this build exists.
4. **Connectors and browsers.** The user does every login; Claude never types passwords.
   - **ElevenLabs:** check the connector's tools are there (`creative_list_voices`) and that Todd
     (`g14YnDYCsy3k7XLlcKlO`) shows up. If the tools are missing, the user adds the custom connector
     `https://api.elevenlabs.io/v1/mcp` in claude.ai → Settings → Connectors and signs in to the ElevenLabs account
     with credits.
   - **Claude in Chrome:** the user installs the extension in the Chrome profile(s) they post from, and logs in to
     Meta Business Suite (with the **packetpath1210** Instagram login) and to the Google account that owns the
     YouTube channel **Packet Path**. Claude lists the connected browsers, opens each target URL from `CLAUDE.md`
     (Posting) and checks the name on screen: "Share here" says packetpath1210, "Your channel" says Packet Path.
     Then it adds this machine's row to the Machines table in `CLAUDE.md` (hostname from
     `python -c "import socket; print(socket.gethostname())"`, the two deviceIds, the date).
5. **Prove it.** `python tools/doctor.py` must say READY, then `python tools/verify_render.py` must say PASS: it
   re-renders Episode 06 (token bucket) from its sources and compares it with the copy that was posted (on the first
   PC: SSIM 1.0000, 43.70 s, −15.7 LUFS, the same as the posted file).
6. **Save.** Commit the Machines row and push (no Claude attribution, see `CLAUDE.md`). Tell the user what was
   installed and that "packetpath" and "GO" work on this machine now.

## What "the same results" means

- **Identical:** the rules, topic list, brand, fonts, music, sound effects, every voice take already made, the
  tools, and the pinned versions (HyperFrames 0.8.112, GSAP 3.14.2, whisper.cpp v1.9.5 small.en, script-align and
  the audio carve copied into `tools/vendor/`). Existing episodes re-render the same; `verify_render.py` proves it
  on each machine. On the first PC the voice chain was checked too: the same take gives the same word timings, and
  `build.py` gives byte-identical compositions and music bed.
- **Not identical by nature:** a new script (Claude writes differently each run, and another machine may run a
  newer Claude model) and a new voice take (ElevenLabs makes a new performance every time). What keeps every video
  at the same standard is the gates in `CLAUDE.md`: hook 70+, the truth check, "match 100%" on the voice, `hf check`,
  the snapshots with frame 0 as the cover, the loudness and length targets, and the caption linter.

## Two machines

Only one machine posts at a time. Each run starts with `git pull --rebase` and ends with a commit and push, so the
other machine sees the new "Last scheduled day" in `SCHEDULE.md`. Renders and snapshots stay on the machine that
made them; their sources are in git.
