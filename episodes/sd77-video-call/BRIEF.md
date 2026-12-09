---
workflow: general-video
flow: companion
storyboard: yes
message: "Typing a URL sets off seven quick steps (find the server, connect, secure it, ask, answer, draw) in well under a second"
destination: instagram-reels
aspect: 1080x1920
language: en
audience: "Developers and CS students preparing for system-design interviews"
length: 65-75s (hard cap 90s; shorter is better)
angle: concept walkthrough (interview-question hook, stage by stage along one persistent strip, full-flow recap, follow CTA)
voice: elevenlabs
---

## Intent

Episode 01 of a faceless "System Design" Reels series, in the style of the reference reel the
user supplied (`C:\Users\agarw\Downloads\Video-72893.mp4`, "Pratham Explains · System Design 02",
a 58s narrated CI/CD explainer). User's words: "Can you create these kind of instagram reels?"

Topic: "What happens when you type google.com?" Told the reference's way: an interview-question
hook with the title forming from particles; a persistent strip of seven wireframe stages
(URL → DNS → TCP → TLS → HTTP → SERVER → RENDER) that a packet travels along, each stage ticked
as it completes; under the strip a framed "job" panel showing one isometric picture per stage;
a full-flow recap; "Follow for System Design 02".

## Customizations

- Look studied from the reference, not a stock preset: black canvas, white isometric
  wireframes, gray secondary text, grotesk sans for captions, mono for labels, progress bar
  under the header, corner-bracket frames. Own layout and wording; nothing copied.
- Word-synced captions: words fade in as spoken; key terms turn white with an underline.
- Narration: ElevenLabs TTS through the ElevenLabs connector (the `.env` key is empty).
  Voice "Alex - Professional & Confident" (Kwsrx9Y7FjbzsHX6M1kW), eleven_v4, take B of two
  (assets/takes/take-b.mp3). The user can switch voices; re-time with tools/voice_timing.py.
- Quiet music bed under the voice: ElevenLabs Music v2.5, 62s instrumental (assets/music.mp3,
  930 credits, generated after the user topped up). tools/build.py trims, levels (-28 LUFS), fades
  and carves it under the voice (hyperframes-audio carve.mjs) on every build.
- A soft tick each time a stage gets its checkmark.
- Instagram caption + hashtags written with the episode.

## Notes

- Header shows a placeholder, `YOUR NAME · SYSTEM DESIGN 01`; swap before posting.
- Do not reproduce the reference creator's name, branding or exact layout.
- About 5s per stage: each panel gets one picture and one line; mono labels at least 28px.
- Keep key content out of Instagram's UI zones (bottom ~420px, right ~140px); the reference
  also leaves its bottom ~18% empty.
- The recipe series in `../../studio` is a separate project and stays untouched.

## v2 (2026-10-12)

User notes on v1: too fast, visuals didn't explain, voice/music lacked energy, felt robotic.
v2: conversational script with everyday analogies, energetic voice (Utkarsh, eleven_v3),
energetic 123 BPM music mixed audible (-19 LUFS, carve 0.45), beat-snapped panel changes,
whooshes, word-synced push-ins, speech-bubble conversations. Max length 1.5 min.

## v3 (2026-10-12)

User notes on v2: "again too much content", "not enough pass between the sentences and comma's
as the normal human do", did not like the Utkarsh voice. v3: 104-word script (one short line per
step, visuals carry the detail), voice Todd (g14YnDYCsy3k7XLlcKlO, eleven_multilingual_v2, take 1),
tools/pace.py widens gaps to ~0.72s between lines, 0.5s after sentences, 0.24s at commas.
Total 51.4s. Same 123 BPM music and beat-snapped scene changes.

## v3.1 (2026-10-12)

User notes on the v3 render: "unexpected or unwanted breaks ... the voice looks like lagging or not
coming out clear", and a different music: energetic, constant beats (they liked a paid ElevenLabs
Music track, "Terminal Velocity - Cybernetic Systems Architecture", that could not be downloaded).
Cause found: 8 inserted pauses landed where the speaker had not paused (cuts inside speech).
Fix: tools/pace.py only lengthens real silences (cut at the silence midpoint); voice_timing.py
aligns words to the take's real silences (line breaks snapped by length + closeness to whisper,
acronyms weighted as spelled letters). New music: ElevenLabs Music, 126 BPM constant
four-on-the-floor, cyberpunk, no breakdowns; bed at -21 LUFS, carve 0.5 for a clearer voice.

## v4 (2026-10-12)

User note: "the video is not smooth enough to process there are too many visuals or things
happening in the screen for a human to understand". v4: one picture per step (≤3 elements),
static strip (no conveyor drift, packet bob, drop line, brackets, timer readout), no camera
push-ins or caption pops, one uniform gentle seam. Frame-to-frame motion fell from 0.83 to 0.59
mean (busy frames 158 -> 84 of 490); file 15.4 MB -> 6.0 MB at the same settings.
