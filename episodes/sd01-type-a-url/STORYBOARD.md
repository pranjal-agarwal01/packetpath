---
format: 1080x1920
duration: about 50s (cap 90s)
message: "Typing a URL sets off seven quick steps (find the server, connect, secure it, ask, answer, draw) in well under a second"
arc: concept-explainer with process (hook → thesis → 7 stages on one strip → recap → close)
audience: developers and CS students preparing for system-design interviews
mode: collaborative
version: v3-built
---

# Storyboard v1 — What happens when you type google.com

## Changes from v1 (user notes, 2026-10-12)

- "the explaination is quite fast and the things are not so good at explaining"
- "We should explain at max 1.5 minute ... the shorter the reel is the better the explaination is"
- "the voice should have energy and the music as well have energy it should not look a robot the
  flow should be natural and energetic to keep the people engaging"

What the notes meant, measured on v1: every step got the same ~5s and one formal sentence (a
label, not an explanation); the voice was a calm "professional" read; the music sat ~16 dB under
the voice at a slow 100 BPM; every panel entered the same way on the same rhythm.

## v3 (built 2026-10-12, 51.4s)

Shorter script (SCRIPT.md v3), Todd voice, human pauses via tools/pace.py. Cues for beats that
are no longer spoken hang off nearby words (FRAMES "derived" in tools/build.py).

## Locked: v2 (approved and built 2026-10-12, 70.7s)

Built as: 10 frames from SCRIPT.md v2; voice "Utkarsh - Viral UGC Content Creator"
(0S6xG2aDSxyTDcYrV1oo, eleven_v3, take 2 of 2, 69.1s); music: ElevenLabs Music v2.5, 123 BPM
energetic electronic (assets/music.mp3), panel changes snapped to its beats (tools/beats.py);
whoosh on every panel change, tick on every check; v1 templates kept in ../.v1/src-frames.
The v1 frame blocks below are history; the v2 frames live in src/frames/*.tpl.

- Length 65-75s, hard cap 90s. 10 frames (thesis merged into the hook).
- Script rewritten conversational, every step = what happens + why, with one everyday picture:
  DNS as a phone-book question, TCP as "Hello? / Hello! / Great, let's talk", TLS as an ID card
  plus a secret key that turns a snooper's view into gibberish.
- Voice: energetic read (eleven_v3 with delivery tags), 3 voice samples on the hook to pick from.
- Music: upbeat electronic ~120 BPM, punchy drums, mixed more present; panel changes and checks
  land on the beat; whoosh on each panel change, pop on each check.
- Flow: the frame is never still (small punch-ins on key words), panels vary how they enter, and
  each panel shows the step happening with speech bubbles for the conversations.

## Decisions

- **Message:** typing a URL sets off seven quick steps in well under a second.
- **Audience and arc:** interview-prep developers. Interview question → the answer in one line →
  seven stages walked on one strip → recap list → follow.
- **Format:** 1080×1920, 50–60s (estimate 57s from the script), voiceover yes (ElevenLabs),
  quiet music bed yes, a soft tick per completed stage. Word-synced captions sit at the top
  (y 230–390), so nothing else goes there.
- **Spine:** one persistent **stage strip**: seven wireframe cubes on a conveyor
  (URL · DNS · TCP · TLS · HTTP · SERVER · RENDER) under two brackets, "FIND & CONNECT" and
  "GET THE PAGE". A white packet cube rides the conveyor from stage to stage, each finished stage
  gets a check, and a dotted drop line connects the active cube to the panel below. Second
  thread: an **elapsed-time readout** in the panel's top-right corner (`t ≈ 0 ms` → `t ≈ 450 ms`)
  that proves "well under a second". The numbers are typical values and are labelled that way.
- **Look (studied from the reference, own tokens):**
  - bg `#050505` near-black; fg `#F2F2F0`; secondary `#8C8C8A`; dim `#3C3C3A`; hairline `#262626`.
    Mono by design: white on gray is the only emphasis. No accent hue.
  - Display/captions: **Geist** 500–600, 58px, tracking −0.01em; key terms 600 in fg with a 3px underline.
  - Labels: **Geist Mono** 500, 26–30px, tracking +0.12em, uppercase.
  - Readouts/terminal: Geist Mono 400, 30px.
  - Wireframes: 2.5px fg strokes, back edges at 35%, no fills except the packet (solid fg).
  - Panel frame: 40px corner brackets, no box border. Tags: fg pill, bg text, Geist Mono 500.
  - Easing: `power3.out` entrances 0.45s, `sine.inOut` ambient, `back.out(1.6)` only on checks.
- **Layout zones:** header y 110–190 (name, episode, progress bar with 11 ticks); captions
  y 230–390; strip y 470–800; panel y 840–1540 (content inside y 900–1480); y 1540–1920 empty
  (Instagram UI). Nothing key within 140px of the right edge below y 1100.
- **Bans:** no glow, neon or gradients; no color; no stock icons or emoji; no slideshow (the
  strip and header never leave; only the panel content swaps); no screensaver motion (ambient
  motion only on the conveyor hatching and the packet's idle bob); no "Pratham Explains" name,
  wording or exact layout.
- **Held frame:** Frame 11's first line, "All that, behind one enter key", lands on a still
  full strip with every check lit. Nothing moves for about 1.2s.
- **Seams:** panel content swaps by `blur-crossfade` (0.35s) as the packet arrives at the next
  cube. Captions swap by sentence with the same blur. One direction for the whole film:
  left to right along the strip.

## Built timing (from the narration take, regenerate with `python tools/build.py`)

Voice: ElevenLabs "Alex - Professional & Confident" (eleven_v4), take B, 59.4s, starts at 0.3s.
Total length **60.76s** (target was 50-60s; the take runs 59.4s on its own).

| Frame | Window |
| --- | --- |
| 01 Hook | 0.00-5.25 |
| 02 Seven steps | 5.25-8.02 |
| 03 URL | 8.02-12.50 |
| 04 DNS | 12.50-18.57 |
| 05 TCP | 18.57-26.00 |
| 06 TLS | 26.00-31.90 |
| 07 Request | 31.90-35.69 |
| 08 Server | 35.69-41.14 |
| 09 Render | 41.14-47.36 |
| 10 Recap | 47.36-54.88 |
| 11 Close | 54.88-60.76 |

Changes made while building: panel boxes use a three-quarter view (true isometric made each
box's hidden corner sit behind its front corner); panels and captions blur out just before the
next blurs in rather than overlapping; the render stack collapses on "paints".

## Frame 1 — Hook

- status: animated
- src: compositions/frames/01-hook.html
- duration: 5.0s
- transition_in: cut
- type: hook
- blueprint: logo-assemble-lockup (adapt: the title assembles from particles); rules: particle-burst, depth-scatter-assemble
- scene: Empty strip drawn in; "google.com" assembles from scattered dots in the panel; a cursor blinks after it
- voiceover: "If an interviewer asks: what happens when you type google.com and press enter?"
- persuasion: Direct address + rhetorical question
- beat: recognition + curiosity

Header and progress bar are already on screen at 0.0s. The strip draws in left to right
(conveyor rails first, then seven empty cubes, labels in dim gray, no checks). In the panel area
(no brackets yet), about 400 white dots drift in a loose cloud and pull together into the
word `google.com` in Geist 600 at ~150px, on "google.com". A text caret blinks after it, then a
small `⏎ enter` keycap presses down on "enter".
Caption: "If an interviewer asks: what happens when you type **google.com** and press **enter**?"
- narrativeRole: opens the gap with the exact question an interviewer asks.
- keyMessage: this is a classic interview question, and you're about to be able to answer it.

## Frame 2 — Seven steps

- status: animated
- src: compositions/frames/02-thesis.html
- duration: 3.2s
- transition_in: blur-crossfade
- type: product_intro
- rules: kinetic-type-beats (count), stat-bars-and-fills (progress fill)
- scene: The seven cubes flash on in order; a 0–1s time bar shows all seven fitting in under half of it
- voiceover: "Seven steps, in well under a second."
- persuasion: Frame-then-fill (name the shape before filling it) + statistical proof
- beat: orientation

On "Seven", the seven cube labels brighten one after another (0.06s stagger), brackets
"FIND & CONNECT" and "GET THE PAGE" draw on. In the panel: a horizontal time bar labelled
`0 ms` on the left and `1 s` on the right; seven tick marks pile into the left 45% of it and a
fg bracket over them reads `≈ 450 ms · typical`. The panel's corner brackets snap in here and
stay for the rest of the film.
Caption: "**Seven steps**, in well **under a second**."
- narrativeRole: lands the value claim by beat 2: there's a shape, and it's fast.
- keyMessage: the answer is seven steps, all of them inside a fraction of a second.

## Frame 3 — URL

- status: animated
- src: compositions/frames/03-url.html
- duration: 5.0s
- transition_in: blur-crossfade
- type: feature_showcase
- rules: discrete-text-sequence (typing), spring-pop-entrance (tags)
- scene: An address bar types https://google.com/, splits into labelled parts, then a cache lookup comes back "miss"
- voiceover: "First, the browser reads the URL and checks its cache for the address."
- persuasion: Signposting + demonstration
- beat: focus

The packet appears on the URL cube; drop line falls to the tag `STEP 01 · URL`; readout `t ≈ 0 ms`.
Panel: a wireframe address bar types `https://google.com/`. On "reads", it splits into three
labelled parts with hairline leaders: `https` → scheme, `google.com` → host, `/` → path. On
"cache", a small isometric box labelled `DNS CACHE` opens; a mono line reads
`google.com → ?` then `miss` in fg.
Caption: "First, the browser reads the **URL** and checks its **cache** for the address."
- narrativeRole: step 1: the browser understands what you typed and looks for a shortcut.
- keyMessage: the browser parses the URL and first checks if it already knows the IP.

## Frame 4 — DNS

- status: animated
- src: compositions/frames/04-dns.html
- duration: 5.8s
- transition_in: blur-crossfade
- type: feature_showcase
- rules: svg-path-draw (query path), spring-pop-entrance (answer tag)
- scene: A query hops across four server cubes (resolver → root → .com → google's nameserver) and comes back with an IP
- voiceover: "If it's not there, it asks DNS, the internet's phone book, for google.com's IP address."
- persuasion: Analogy (phone book) + causal chain
- beat: comprehension

URL cube gets its check (tick sound); packet slides to DNS; tag `STEP 02 · DNS`; `t ≈ 30 ms`.
Panel: four small wireframe server cubes on an isometric floor, labelled `RESOLVER`, `ROOT`,
`.COM`, `GOOGLE NS`. A dotted path draws browser → resolver → root → .com → google NS and the
answer returns along it on "IP address". A fg pill pops: `google.com → 142.250.80.46`, with a
dim `example` label beside it.
Caption: "If it's not there, it asks **DNS**, the internet's **phone book**, for google.com's **IP address**."
- narrativeRole: step 2: turn a name into a number a network can route to.
- keyMessage: DNS turns google.com into an IP address.

## Frame 5 — TCP handshake

- status: animated
- src: compositions/frames/05-tcp.html
- duration: 5.3s
- transition_in: blur-crossfade
- type: feature_showcase
- rules: svg-path-draw (three arrows), spring-pop-entrance (labels)
- scene: Client and server cubes face each other; SYN, SYN-ACK, ACK arrows draw one per spoken word
- voiceover: "Next, a TCP connection: a three-way handshake. SYN, SYN-ACK, ACK."
- persuasion: Demonstration (show the mechanism running) + rule of three
- beat: "aha"

DNS checked; packet to TCP; tag `STEP 03 · TCP`; `t ≈ 60 ms`.
Panel: a `BROWSER` cube on the left and a `SERVER 142.250.80.46` cube on the right, vertical
time lines dropping beneath each. Three diagonal arrows draw on their words: `SYN →`,
`← SYN-ACK`, `ACK →`. After the third, a solid fg line joins the two cubes: `connected`.
Caption: "Next, a **TCP connection**: a three-way **handshake**. SYN, SYN-ACK, ACK."
- narrativeRole: step 3: the two machines agree to talk before anything is sent.
- keyMessage: TCP opens a connection with a three-message handshake.

## Frame 6 — TLS

- status: animated
- src: compositions/frames/06-tls.html
- duration: 5.4s
- transition_in: blur-crossfade
- type: feature_showcase
- rules: spring-pop-entrance (certificate), svg-path-draw (key exchange)
- scene: The server holds up a certificate card that gets verified; two keys slide together into one lock
- voiceover: "Then TLS: the server shows its certificate, and both sides agree on encryption keys."
- persuasion: Concretization (encryption as a padlock both sides close)
- beat: confidence

TCP checked; packet to TLS; tag `STEP 04 · TLS`; `t ≈ 90 ms`.
Panel: the same two cubes (callback to Frame 5). On "certificate", a wireframe card rises from
the server: `CERTIFICATE`, `subject  google.com`, `issuer   trusted CA`, then `verified ✓` stamps
on. On "keys", a small key glyph leaves each cube, they meet in the middle and become a closed
wireframe padlock; the line between the cubes thickens to a double line: `encrypted`.
Caption: "Then **TLS**: the server shows its **certificate**, and both sides agree on **encryption keys**."
- narrativeRole: step 4: make the line private and prove who's on the other end.
- keyMessage: TLS checks the server's identity and sets up encryption.

## Frame 7 — Request

- status: animated
- src: compositions/frames/07-http.html
- duration: 4.2s
- transition_in: blur-crossfade
- type: feature_showcase
- rules: gsap-effects (typewriter)
- scene: A request card types GET / HTTP/1.1 and slides along the encrypted line to the server
- voiceover: "Now the browser sends the request: GET, for the home page."
- persuasion: Demonstration
- beat: momentum

TLS checked (end of the "FIND & CONNECT" bracket: the bracket brightens); packet to HTTP;
tag `STEP 05 · HTTP`; `t ≈ 120 ms`.
Panel: a terminal-style card types `GET / HTTP/1.1`, `Host: google.com`,
`Accept: text/html`. On "home page", the card shrinks into an envelope-sized block and travels
along the double line to the server cube.
Caption: "Now the browser sends the **request**: **GET**, for the home page."
- narrativeRole: step 5: finally ask for the page.
- keyMessage: the browser sends an HTTP GET request for the page.

## Frame 8 — Server

- status: animated
- src: compositions/frames/08-server.html
- duration: 6.6s
- transition_in: blur-crossfade
- type: feature_showcase
- rules: waterfall-entry (tiers), svg-path-draw (route), spring-pop-entrance (200 OK)
- scene: Isometric server tiers: load balancer → three app servers (one picked) → cache and database; a 200 OK comes back
- voiceover: "A load balancer hands it to a server, which builds the page, maybe checking a cache or database."
- persuasion: Causal chain (A → B → C)
- beat: fascination

HTTP checked; packet to SERVER; tag `STEP 06 · SERVER`; `t ≈ 220 ms`.
Panel: three isometric tiers stacked top to bottom. Top: a flat `LOAD BALANCER` slab. Middle:
three `APP` cubes; on "server" the middle one lights solid. Bottom: a `CACHE` box and a `DB`
cylinder; on "cache or database" a dotted path dips to them and back. A fg pill pops on the
way out: `200 OK · text/html`.
Caption: "A **load balancer** hands it to a **server**, which builds the page, maybe checking a **cache** or **database**."
- narrativeRole: step 6: show that "the server" is really a small system.
- keyMessage: a load balancer routes the request; a server builds the page from cache or DB.

## Frame 9 — Render

- status: animated
- src: compositions/frames/09-render.html
- duration: 6.4s
- transition_in: blur-crossfade
- type: feature_showcase
- rules: waterfall-entry (layers), grid-card-assemble (page boxes)
- scene: HTML → DOM tree → layout boxes → painted page, stacked as isometric layers that collapse into one finished page
- voiceover: "The HTML comes back. The browser parses it, loads the CSS and scripts, and paints the page."
- persuasion: Progressive disclosure (one layer per verb)
- beat: comprehension + delight

SERVER checked; packet rides back to RENDER; tag `STEP 07 · RENDER`; `t ≈ 450 ms`.
Panel: four isometric sheets stacked with gaps, each landing on its verb: `HTML` (tag lines),
`DOM` (a small node tree), `CSS + JS` (boxes with dimensions), `PAINT` (a solid wireframe page
with a search box). On "paints the page", the stack collapses into the single painted sheet,
which tilts flat to face the viewer.
Caption: "The **HTML** comes back. The browser **parses** it, loads the **CSS** and **scripts**, and **paints** the page."
- narrativeRole: step 7: the answer becomes the thing you see.
- keyMessage: the browser turns HTML, CSS and JS into pixels.

## Frame 10 — Recap

- status: animated
- src: compositions/frames/10-recap.html
- duration: 5.3s
- transition_in: blur-crossfade
- type: branding
- blueprint: grid-card-assemble (vertical list that accumulates)
- scene: Vertical rail list of the seven steps; each item highlights as it's named while the packet replays the strip fast
- voiceover: "So the full flow: URL, DNS, TCP, TLS, request, server, render."
- persuasion: Distillation + callback (the strip replays)
- beat: mastery

RENDER checked: all seven checks lit. Tag `COMPLETE FLOW`; readout `≈ 450 ms total`.
Panel: a vertical rail with seven entries in Geist 500 (`Type URL`, `DNS lookup`,
`TCP handshake`, `TLS`, `HTTP request`, `Server`, `Render`), dim at first; each turns fg with
a pill highlight on its word while the packet zips back to the start and replays the strip in
sync. Right side: two bracket labels, `FIND & CONNECT` beside the first four and
`GET THE PAGE` beside the last three.
Caption: "So the **full flow**: URL, DNS, TCP, TLS, request, server, render."
- narrativeRole: compress the whole answer into one line you could say in an interview.
- keyMessage: seven steps, in order: URL, DNS, TCP, TLS, request, server, render.

## Frame 11 — Close

- status: animated
- src: compositions/frames/11-close.html
- duration: 5.0s
- transition_in: blur-crossfade
- type: cta
- blueprint: titlecard-reveal (held breather, then CTA)
- scene: Held full strip; the recap list dims; the enter keycap returns; "Follow for System Design 02" lands
- voiceover: "All that, behind one enter key. Follow for System Design 02."
- persuasion: Callback (the enter key from Frame 1) + direct ask
- beat: satisfaction

Held frame: everything still for ~1.2s on "All that, behind one enter key", with the `⏎ enter`
keycap from Frame 1 back in the panel centre. Then the caption swaps to the follow line, the
header's progress bar completes, and a small mono line under the panel reads
`next · system design 02`.
Caption: "All that, behind **one enter key**." then "Follow for **System Design 02**."
- narrativeRole: call back to the hook and ask for the follow.
- keyMessage: one key press, seven steps; follow for the next one.
