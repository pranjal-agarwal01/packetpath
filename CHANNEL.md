# Channel plan: Packet Path

Faceless Instagram Reels + YouTube Shorts channel. One system-design topic per reel, in the format
locked with System Design 01 (episodes/sd01-type-a-url, v3.1).

Name confirmed by the user on 2026-10-12.

## Assets

- Reel header: "PACKET PATH · SYSTEM DESIGN NN" (episodes/sd01-type-a-url/src/chrome.tpl).
- Profile picture: brand/profile.png (1080x1080), source brand/src/profile.html.
- YouTube banner: brand/banner-yt.png (2560x1440), source brand/src/banner-yt.html,
  `python brand/render.py banner-yt 2560 1440`. Text and labelled stages stay inside YouTube's
  1546x423 safe area (x 507-2053, y 508-931); open the source with `#guides` to see the zones.
- Reel cover template: brand/src/cover-sd01.html -> brand/cover-sd01.png. Copy it per episode,
  change the two title lines and the episode number, then `python brand/render.py cover-sdNN 1080 1920`.
  Everything that matters stays inside y 240-1680 (the 3:4 grid crop).
- Episode 01 final: posts/sd01/ (video, cover, caption), built from episodes/sd01-type-a-url (v4)

## What it is

Short, visual explainers of how real systems work, for developers and CS students preparing for
system design interviews (and anyone curious how the apps they use actually run). Each reel takes
one question an interviewer would ask and walks it as a flow of steps on one persistent strip,
with an everyday analogy per step and a recap you can save.

## The format (fixed for every episode)

- 35-40s, hard cap 90s. 80-90 spoken words (user, 2026-11-28; 45-60s and ~100-115 words until Episode 68), one short line per step; visuals carry detail. `tools/script_check.py` checks it.
- Black canvas, white wireframes, Geist + Geist Mono, persistent stage strip, step tag, readout.
- Voice: local Qwen3-TTS CustomVoice "Ryan" through Voicebox (tools/voice_local.py; from Episode 41, user 2026-11-14), sped up 1.1x, human pauses (tools/pace.py). Episodes 01-40 used ElevenLabs Todd (g14YnDYCsy3k7XLlcKlO).
- Music: one series beat, 126 BPM constant (reuse sd01 assets/music.mp3 so every reel sounds
  like the channel and costs no music credits).
- Hook = an everyday moment, surprising fact or number that leads into the question (Episode 01 is the model); never a "Don't/Never/Stop" opener. Close = "Save this, and follow for part N." (from Episode 69; before that "Save this for your interview, and follow for part N.")
- Header: "PACKET PATH · SYSTEM DESIGN NN".

## Visual calm rules (from the user's v3.1 note: "too many visuals ... for a human to understand")

- One picture per step: at most three elements in a panel, revealed one at a time.
- Nothing moves unless it means something: no camera push-ins, no drifting conveyor, no bobbing
  packet, no counters or readouts, no extra brackets or drop lines.
- Every panel enters and leaves the same gentle way (0.45s fade in, 0.3s fade out).
- Captions fade in word by word; keywords turn white and underline, no bounce.
- Recap: names only, one lit at a time.
- Frame 1 is the cover (user, 2026-10-12, from Episode 03 on): the video opens with the header, the full
  strip and the hook picture already on screen. No draw-in over the first second. Instagram (via Business
  Suite) and YouTube both take their cover from early frames, and the hook must be visible from frame 1.

## Content pillars

1. Interview classics: what happens when you type a URL, design a URL shortener, rate limiter.
2. How it works under the hood: DNS, CDN, caching, load balancers, queues, sharding, replication.
3. Real apps, simplified: how WhatsApp delivers a message, how UPI moves money, how YouTube
   streams. Public, high-level architecture only, labelled "simplified".
4. This vs that: SQL vs NoSQL, TCP vs UDP, REST vs GraphQL, monolith vs microservices.

## First 12 episodes

The full list of 300, with the weekly rotation, is in TOPICS.md.

01 What happens when you type google.com (done)
02 How a load balancer works
03 Caching: why the second load is faster
04 How a CDN gets a video to you
05 SQL vs NoSQL in 60 seconds
06 Rate limiting: the token bucket
07 Sharding vs replication
08 Message queues: why apps don't wait
09 Consistent hashing
10 How WhatsApp delivers a message
11 Design a URL shortener
12 How a UPI payment moves money

Cadence: TWICE A DAY from 23 Oct 2026 (user, 2026-10-22); daily before that (user, 2026-10-12; the live
bio says "New everyday!").
Post times: 9:00 AM and 7:00 PM IST every day, Instagram and YouTube (user, 2026-10-22; 7:00 PM only before). Revisit with Insights'
most-active times and YouTube's "When your viewers are on YouTube" once there's enough data.
Carousels: every reel also goes out as an Instagram carousel, at 1:00 PM and 10:00 PM IST every day (user, 2026-11-05,
after the Episode 28 trial). A 9 AM reel's carousel goes out at 10 PM, a 7 PM reel's at 1 PM the next day.
Budget ~1,200 voice credits per episode; the series beat is reused, so no music credits. ~1,200 voice credits per episode (two takes).

## Profile (copy-ready)

- Name field (30 chars, searchable): `Packet Path | System Design`
- Handle: @packetpath1210 on Instagram (live). Use the same on YouTube if it is free.
- Bio:
  System design interviews, explained in under a minute.
  One system per reel, step by step. New everyday!
- Account: Professional > Creator, category "Education", working email on the contact button.
- Photo: white wireframe cube with the solid packet inside, on black, filling ~60% of the circle.
- Link: one page, "System design cheat sheet": every episode's recap card in order.
- Highlights (add as stories accumulate): Start here · Interview Qs · Networking · Databases ·
  Scaling · Cheat sheets. Same black circle, white wireframe icon on each.
- Pinned three: (1) Ep 01, the classic; (2) a 15s channel trailer: "Every system design question,
  one minute each"; (3) the best-performing episode once there is one (until then, Ep 02).
- Reel covers: 3-4 words, big Geist on black + "SD NN", e.g. "TYPE A URL → ?".
- Story habit: a quiz sticker most days ("Which comes first: DNS or TCP?").
