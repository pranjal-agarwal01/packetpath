# Packet Path: working rules

Faceless system design reels for Instagram (@packetpath1210) and YouTube Shorts (Packet Path channel).
This folder is the private repo `github.com/pranjal-agarwal01/packetpath` and is self-contained: it doesn't use the
recipe series (`../pipeline`, `../studio`) or the Instaauto project's `.claude/skills`, and needs nothing outside
itself except machine-level tools (ffmpeg, Node, Python, whisper.cpp). Copy a shared tool in; never move or edit
the original. `python tools/audit_deps.py` checks the folder, and `python tools/doctor.py` checks the machine.
`README.md` has the folder map, `CHANNEL.md` the format and brand, and `TOPICS.md` the next 300 topics in order.

On the first PC this folder sits inside `Instaauto/` next to other channels. On another machine it may be cloned
on its own, so every rule this channel needs is in this file. The Instaauto folder's rule against posting by
browser automation is for the recipe series. For Packet Path the user set up posting through Meta Business Suite
and YouTube Studio in the browser (2026-10-12).

## What the user's words mean

- **"packetpath"**: make AND schedule the next 7 days of episodes, two a day at **9:00 AM and 7:00 PM IST**
  (user, 2026-10-22; before that it was one a day at 7 PM), so 14 episodes per batch. Each episode also gets an
  Instagram carousel at **1:00 PM or 10:00 PM IST** (user, 2026-11-05; Carousels below says which), so a batch
  schedules 28 Instagram posts and 14 YouTube Shorts. Start the day after the
  last scheduled day, not today (if that day has already passed, start tomorrow). The last scheduled day is at the
  top of `SCHEDULE.md`; confirm it in the Business Suite Planner or YouTube Studio → Content → Shorts. Take topics
  from `TOPICS.md` in order. Don't ask anything along the way. Report once at the end with a table of dates and
  links, carousels included.
  - **Carousels are paused for one batch** (user, 2026-11-28, from the analytics below). It was meant for 29 Nov-5 Dec,
    but nothing was made then, so the paused batch is Episodes 69-82 (10-16 Dec 2026): 14 reels and 14 Shorts only.
    After 16 Dec, compare reel reach with the 15-27 Nov numbers and ask the user whether carousels come back. Until
    they answer, the next batch also has none.
- **"GO"**: the same full flow for the next single episode (or the ones the user names).
- No script or video approval is needed. Keep every quality gate below. Stop only for a real blocker
  (out of credits, a browser not connected, a click the safety check refuses, a fact you can't verify) and say
  exactly where you stopped.
- **"setup"** (user, 2026-10-13): make this machine run the channel exactly like the first PC. Follow `SETUP.md`
  step by step. Ask once before installing the doctor's list, and separately before the whisper.cpp build and its
  488 MB model. Logins are the user's. Done when `python tools/doctor.py` says READY and
  `python tools/verify_render.py` says PASS.

## The flow for one episode

Episode commands run from inside the episode folder; `hf` below means `node ../../tools/hf.mjs` (the HyperFrames CLI,
pinned to 0.8.112).

1. **Project**: copy the latest `episodes/sdNN-*` to `episodes/sdNN-<slug>`, without `renders/`, `snapshots/`,
   `compositions/`, `src/frames/`, `src/scene.js`, `assets/takes/`, `assets/align/`, `node_modules/`, and without
   `assets/voice.mp3`, `voice-paced.wav`, `timing.json` or `music-bed.mp3`. Keep `assets/music.mp3`, `beats.json`,
   `tick.wav`, `whoosh.wav` and `assets/vendor/`. Rename it in `package.json` and `meta.json`, then run `npm ci` in
   it (the lockfile pins HyperFrames 0.8.112).
2. **Script** (`SCRIPT.md`): 8 lines, **80–90 words** (user, 2026-11-28; it was 105–115 until Episode 68).
   `python ../../tools/script_check.py` must say PASS before any voice is recorded.
   - Line 1 is the hook: an everyday moment, a surprising fact or a number, like Episode 01's "You type google.com,
     and hit enter. Half a second later, the page is there. But seven things just happened." Never open with
     "Don't", "Never" or "Stop", and don't reuse the opening words of the two episodes before it (script_check
     enforces both). `python tools/ig/hookscore.py --hook "..."` is advice only, with no score gate: it rewards
     "Never/Don't" openers and scored Episode 01's hook 33.6.
   - Lines 2–6 are 5 steps, one short sentence each where possible. Line 7 is the recap, echoing a hook word if it
     can.
   - Line 8 is "Save this, and follow for part N." (9 words at most).
   - Every claim must hold up. Use no unverified numbers; a scenario number has to read as a scenario.
3. **Voice** (local only, user 2026-11-14; no ElevenLabs credits): Qwen3-TTS CustomVoice 1.7B, voice **Ryan**,
   through a local Voicebox server. If `curl -s http://127.0.0.1:17599/health` doesn't answer, start one with a
   scratch data dir (never the user's own library on 17493):
   `cd "%APPDATA%/sh.voicebox.app/backends/cuda" && voicebox-server-cuda.exe --data-dir <scratch>/vbdata --port 17599`
   (background). Then `python ../../tools/voice_local.py` from the episode folder writes `assets/takes/take-1.mp3`,
   one take per line, cached per line (about 6 minutes per episode on the RTX 4060; runs queue on a lock). It
   speeds the joined take up 10% without changing pitch (`--tempo 1.10`, the default since 2026-11-28), and
   `pace.py`'s pause targets are shorter (0.45 s between lines, 0.30 s after a sentence, 0.12 s at a comma). Respell
   words the voice gets wrong in `say.json` (voice only; SCRIPT.md keeps the real words) and re-record that line
   with `--only N`. Then run:
   `python tools/voice_timing.py assets/takes/take-1.mp3` (needs "match 100%") and
   `python tools/pace.py assets/takes/take-1.mp3`.
4. **Panels**:
   - Write a generator like `tools/generators/ep04.py`: a `scene.js` namespace, 6 step panels, a CONFIG
     (FRAMES, KEYWORDS, EPISODE, 5 STAGES, `HOOK_STAGE = False`, TAGS, RECAP_WORDS), plus `write_recap` and
     `write_close` from `tools/epkit.py`.
   - Cue names must be JS identifiers, so a spoken "429" becomes `"r429": "429"`.
   - Then run `python tools/build.py`, then `hf check`, which must say "Check passed".
5. **Look before rendering**: take snapshots (`hf snapshot --describe false --no-end --at 0,<one per panel>`).
   - Frame 0 must already be a cover: header, full strip, "THE QUESTION" tag and the hook picture. Nothing draws in.
   - Fix text overflowing cards and overlaps.
6. **Render**: `hf render --quality delivery --fps 30 --workers 4 --output renders/packet-path-sdNN.mp4`.
   Expect about 35–40s (over 42 s means the script is too long), 1080×1920, about −14 LUFS (±1.5), under 10 MB. Copy it to `posts/sdNN/` together with
   `first-frame.png`, `caption.txt` and `youtube-title.txt`.
7. **Caption**: `python tools/ig/caption.py` must say READY, and `python tools/ig/detect.py` must say PASS.
   - At most 5 hashtags.
   - End with "Save it for your next interview. Part N drops tonight." on a 9 AM post, and
     "... Part N drops tomorrow." on a 7 PM post.
   - YouTube title: "<topic> | System Design NN".
8. **Schedule** both platforms (below), then write `posts/sdNN/POSTED.md` with the dates and links, add the row to
   `SCHEDULE.md` and move its "Last scheduled day" line. Once a post is live, change its status to Live and add
   the Instagram link. Tick the episode in `TOPICS.md` too.
9. **Carousel**: make and schedule the episode's carousel (Carousels, below), and add it to `POSTED.md` and to the
   carousel table in `SCHEDULE.md`. Then commit and push (see Repo and machines).

## Format rules (locked by the user)

- About 35–40s (user, 2026-11-28; about 45s until Episode 68; cap 90s), the local Ryan voice (Todd until Episode 40) at 1.1× with human pauses, the series 126 BPM beat (`assets/music.mp3`) under the voice.
- Black and white wireframes, Geist / Geist Mono, a 5-stage strip, word-synced captions with underlined keywords.
- Calm: one picture per step, at most 3 elements, revealed one at a time, no decorative motion.
- Frame 1 is the cover. The header, strip and hook picture are on screen at t=0.

## What the numbers say (analytics of 2026-11-28)

Read from Business Suite → Insights → Content (last 90 days) and YouTube Studio's advanced mode (lifetime).

- **Episode 01 is the one hit:** 21,369 Instagram views, 751 saves, 241 shares and 309 of the account's ~593 follows.
  It's about something everyone does (typing a URL), and its hook carries a number.
- **Reach fell from 15 Nov.** Until then 28 of 39 reels reached about 1,000–2,400 views; of Episodes 41–66 only 41,
  42 and 56 did, and the rest stopped at about 120–350. At the same time films grew from 41–49 s to 49–61 s, the
  average Instagram play fell from about 9 s to 3–6 s, YouTube's "stayed to watch" for 41–46 fell to about 19%
  (about 45% in October), and 15 of 26 hooks opened with "Don't/Never/Stop". The fixes above (shorter films,
  hook rules, script_check) answer that; which change mattered most isn't proven yet.
- **Topics, against the episodes around them:** X vs Y (1.4× on Instagram) and Design X (2.3× on YouTube; the rate
  limiter is 3 of the top 6 Shorts) win; outages (about 0.4–0.5×), quizzes (0.4× on YouTube) and India payment flows
  (UPI 0.1×, FASTag, OTP, card) lose. 9 AM and 7 PM perform the same.
- **Carousels:** 41 posts, median 41 views, 5 saves and 0 follows in total.
- **YouTube** gets 18% of its views from search, watched to 98%, so titles should be what people type ("TCP vs
  UDP"). Its views fall to about 20–50 a day whenever uploads stop.

Run the same reads again after each batch and add a line here.

## Carousels (user, 2026-11-05; paused for 29 Nov-5 Dec 2026, see "packetpath" above)

Every episode also goes out as an Instagram carousel (Instagram only), two a day at **1:00 PM and 10:00 PM IST**.
The user picked the times on 2026-11-05, after the Episode 28 trial. "packetpath" and "GO" make and schedule each
episode's carousel along with its reel.

- A carousel goes out in the second carousel slot after its reel, so a topic never comes back within a few hours:
  a 9 AM reel's carousel at 10 PM the same day, a 7 PM reel's at 1 PM the next day (Episode 28: reel Fri 6 Nov
  7 PM, carousel Sat 7 Nov 1 PM). Never before its reel: the carousel gives the whole topic away.
- A carousel is the twin of a finished reel, so it costs no voice credits and makes no new claims. It has 8 slides
  at 1080×1350: the cover, the 5 steps (each spoken line in full, keywords underlined), a cheat sheet, and the
  recap line with save and follow. The pictures are the reel's own strip and panels.
- Write `episodes/sdNN-<slug>/carousel.json`: the cheat sheet's 5 short rows (the step tags label them), optionally
  a shorter `cover` line and the recap pill as `takeaway`. Example: `episodes/sd28-requirements/carousel.json`.
- `python tools/carousel.py sdNN` snapshots the panels and writes `posts/sdNN/carousel/01.png`–`08.png`. It exits
  with an error if a text block still overflows at its smallest size. Look at every slide.
- `posts/sdNN/carousel/caption.txt` passes the same gates as a reel's (`caption.py` READY, `detect.py` PASS). Point
  to the cheat sheet on slide 7 and end on the save ask, with no "Part N drops ..." line.
- Schedule it with `python tools/mbs_carousel_batch.py NN YYYY-MM-DD 1pm|10pm <tabId>`: it prints one browser_batch
  up to "Add photos/videos", the `file_upload` of the eight slides, and one browser_batch that checks the slide order,
  pastes the caption, sets the date and time and clicks Schedule only when every check passes. It scheduled 27 and
  29-40 on 2026-11-05. By hand, Business Suite's post composer works like this:
  1. Open `business.facebook.com/latest/composer/?asset_id=714584051731573&business_id=1049036477372660` and check
     that "Post it in" says packetpath1210 (Instagram only; Boost stays off).
  2. Run `tools/mbs_file_input.js`, click "Add photos/videos", `find` "pp video file input" (it takes several files)
     and `file_upload` 01.png–08.png in one call. Check the order: each slide's progress rail at y=132 is lit up to
     x = 80 + 115·n, so fetch each 1080×1350 image and count the lit samples at x = 250, 365, … 940.
  3. The caption box is the same Draft.js editor as the reel composer's, but its role is `combobox`, not `textbox`.
     Paste caption.txt the same way and check it block by block.
  4. Turn on the "Set the date and time" switch, click the day in the date picker (the `dd-mm-yyyy` field), and type
     the time into the three spinbuttons by position (hour, minutes, then "A"/"P").
  5. Click the bottom Schedule. "Your post is scheduled" comes with a Boost upsell: never boost. Content → Scheduled
     lists the carousel as a public "Photo ·" ("फ़ोटो ·") row; in its page text each row's date and time come after
     its caption.
- A stuck save (2026-11-05, Episode 39's carousel): once the composer sat on "Your post is being scheduled" for over
  five minutes and never saved, and on the next try the date fields didn't appear after the switch. Never click
  Schedule twice. Leave by the left menu's Content link (an in-app route, so no Chrome "Leave site?" dialog); the
  composer's own "leave page?" modal discards with the button that isn't "Continue editing" (translate called it
  "Do not change"). Check the slot in Content → Scheduled, then schedule it again from a fresh composer only if it's
  missing. The third try went through.

## Posting: browsers and steps

Use Claude in Chrome, and pick the browser by this machine's deviceId from the Machines table below (the
"Browser 1/2" names can swap). Run `list_connected_browsers`, then `select_browser` by deviceId. If the one you need
isn't connected, ask the user to open the extension in that Chrome profile and click Connect.

- **Instagram:** the machine's Instagram profile (@packetpath1210). Never post Packet Path from a profile whose
  Instagram is the user's personal account (pranjalagarwal618).
- **YouTube:** the machine's YouTube profile (Packet Path channel `UC_BEMVff3QcWWTSUoh_2Anw`).

**Instagram** (Meta Business Suite):
1. Open `business.facebook.com/latest/reels_composer/?asset_id=714584051731573&business_id=1049036477372660`.
2. "Add video" makes its file input only when clicked, and opens the system picker. So first run this with
   javascript_tool, then click Add video, `find` "pp video file input" and use `file_upload`:
   `tools/mbs_file_input.js`.
3. Type the caption, then Move forward twice.
4. Scheduling options → Schedule → set the date in the picker, the time to the slot (9:00 AM or 7:00 PM,
   Asia/Calcutta; minutes spinbutton 00) → Schedule.
5. The "published" message that appears is wrong. Check the Planner instead.

Frame 1 is the cover. (Since late October the composer has an optional thumbnail picker; leave it at the default.)

**YouTube** (Studio):
1. Open `studio.youtube.com/channel/UC_BEMVff3QcWWTSUoh_2Anw/videos/upload?d=ud` → file input → title (ctrl+a, type)
   → description.
2. Set: not made for kids → Show more → no paid promotion → AI use "No".
3. Next ×3 → Visibility → expand Schedule → pick the day → time field: ctrl+a, the slot ("9:00 AM" or "7:00 PM"),
   Enter (the zone is GMT+05:30) → Schedule.
4. Read the shorts link from the "Video scheduled" dialog.

`python tools/yt_upload_batch.py NN "Dec 15, 2026" "9:00 AM" <tabId>` prints all of this as one browser_batch, with a
check that stops before Schedule if the date or time didn't take. It scheduled 69-78 on 2026-12-10.

These browsers and logins may also manage other channels' pages (Jobreach, for one). Browsers and logins can be
shared; targets can't. Before each upload:
- **Instagram:** check that Business Suite's "Share here" says **packetpath1210**.
- **YouTube:** check that Studio says **Your channel: Packet Path** (channel `UC_BEMVff3QcWWTSUoh_2Anw`).

If either shows another account, stop. Don't schedule while another channel's posting run is using the same
browser: switching the active account or channel affects every tab in it.

Never type passwords. If a login is needed, the user does it. If the safety check blocks a final Schedule click,
stop and tell the user; don't work around it.

## Things learned (from the first PC's runs)

- **Credits:** the ElevenLabs connector has no balance lookup. A Todd take on `eleven_multilingual_v2` costs about
  600 credits per ~110-word script, so a 14-episode batch (7 days at two a day) is about 8,500. If a generation fails on quota, check the
  workspace in the flow URL before assuming the credits are gone. Old flow or node IDs can fail with "no access to
  this template" after the connector reconnects; make a new node instead.
- **Business Suite** can show its UI in Hindi, and schedules up to about 29–30 days ahead.
- **YouTube** custom thumbnails didn't take (the channel isn't phone-verified), which is another reason frame 1 is
  the cover.
- **YouTube daily upload limit** (2026-10-22): the unverified channel stopped at 10 uploads in a day ("Daily upload
  limit reached ... after a one-time verification or wait 24 hours"). A 14-episode batch needs two days of uploads
  unless the user verifies the channel; upload the earliest slots first.
- **YouTube Studio form** (2026-10-22): typing long text could time out half-done and double the title. Setting the
  title and description with `document.execCommand('insertText')` on the two `#textbox` fields, and clicking the
  radios by name (`VIDEO_MADE_FOR_KIDS_NOT_MFK`, `VIDEO_PAID_PRODUCT_PLACEMENT_NO`, `VIDEO_HAS_ALTERED_CONTENT_NO`)
  was reliable; date and time still go through the picker and the time field. If Schedule is clicked before
  processing starts, the dialog says "Video published", but the video is scheduled: hover its Visibility cell in
  Content → Shorts to confirm the date and time.
- **Business Suite** (2026-10-22): Chrome's auto-translate flips the composer between Hindi and English mid-run,
  so match buttons in both ("आगे बढ़ें" / "Move forward", "शेड्यूल करें" / "Schedule"). The Planner can hang on a
  spinner; Content → Scheduled (`/latest/posts/scheduled_posts`) lists each reel with its date and time and is the
  better check. Typing a caption often "times out" yet finishes: read the caption box's length before retyping, or
  it doubles. The hour, minute and AM/PM spinbuttons take typed "09"/"07", "00", "A"/"P". Wait for "No copyright
  issues found" before Schedule; on some uploads that check is still running at the Share step.
- **Busy machine** (2026-10-22): while four renders ran, Chrome couldn't take screenshots or clicks. Post after
  rendering, not during it.
- **Strip labels**: keep each stage name to about 6 letters; the cubes sit about 136 px apart and longer neighbours
  collide (put the full name in the step tag). Clamp early cues with `Math.max(0.05, ...)` so no tween starts before
  a panel's time 0.
- **Audio:** never insert pauses where the speaker didn't pause; `pace.py` only lengthens real silences. The music
  is a constant 126 BPM beat with no build-ups, kept under the voice (bed −21 LUFS, carve 0.5).
- **Voice slips** (2026-10-30): "match 100%" can hide a real mispronunciation, because script-align "corrects" what
  whisper heard. Read `assets/align/take-1/report.json` → `corrections`. When the heard word is a different real
  word, transcribe that line again with the large model; if it agrees, the voice really said it. Seen so far:
  "Read-heavy" → "red-heavy" (a homograph: write "mostly reads"), "like count" → "light count", "UDP" → "UCDP"
  (voice it from "U.D.P."). Re-record only that line (about 80 credits) and splice it in with
  `tools/splice_lines.py`, then re-run `voice_timing.py` and `pace.py` on the new take. Never pipe `voice_timing.py`
  into `head`: the broken pipe kills it before it writes `timing.json`.
- **Reserved cue names** (2026-10-30): `build.py` gives every panel the cues `in`, `out`, `dur`, `xf`, `first`,
  `last` and `line_end`, and `G.seam` uses `out`/`first`/`last` to fade the panel. A FRAMES cue with one of those
  names (say `"out": "out"`) overwrites it and the panel vanishes early. Name it `outof` or similar.
- **YouTube channel switch** (2026-10-30): if Studio says "you don't have permission", another channel (Jobreach) is
  active in that browser. Open `youtube.com/channel_switcher`. There are two channels called Packet Path: pick
  **@packetpath1210** (the one with subscribers), which is `UC_BEMVff3QcWWTSUoh_2Anw`, never @PacketPath-b6l. Then
  reload the Studio URL with the channel ID and confirm "Your channel: Packet Path".
- **Business Suite without screenshots** (2026-10-30): its tab sometimes stops answering screenshots ("renderer may
  be frozen") while scripts still run. The composer can be driven without them: click "Move forward" with
  `javascript_tool` (find the `[role=button]` whose text is "Move forward"/"आगे बढ़ें"), click the "Schedule" option
  the same way, open the date input (placeholder `dd-mm-yyyy`) and click the day by its aria-label (for example
  "Saturday, October 31, 2026"; the format follows the UI language), then click the three spinbuttons by `find` ref
  and type. Read the scheduled date and time back from Content → Scheduled before moving on. The composer now also
  has an optional thumbnail picker; leaving it at the default keeps frame 1 as the cover.
- **Credits ran out** (2026-10-30): the workspace showed a quota of 34,426 with 388 left after six takes, and the
  other eight generations failed (failed takes aren't charged). A full batch needs about 9,000 credits, so check
  with the user before a batch if the month's credits may be low. By 2026-11-05 they had reset: the 14 takes of
  Episodes 27-40 plus one line re-record cost about 9,000. A failed take costs nothing, so the first take of a batch
  doubles as the credit check.
- **More voice slips** (2026-11-05): "retries" came out as "re-trees" (voice it from "re-tries"); "UDP" was voiced
  from "U.D.P." from the start. Several takes generated at once can queue on a concurrency limit; they finish on
  their own.
- **Panel kit** (2026-11-05): `tools/generators/kit.py` has the shared pictures (server cube, database, browser,
  phone, laptop, envelope, key, lock, a card of code lines) and the reveal moves; generators ep27-ep40 put it in
  front of their own scene code. `build.py` joins scene.js into one line, so a comment in scene code must sit on a
  line of its own. Recap items can't contain an apostrophe: `write_recap` turns every ' into " (Episode 34's
  "SERVER'S" broke the recap's JS, and `hf check` caught it as invalid_inline_script_syntax). Five-item recaps call
  `tighten_recap` so the last row clears the summary pill.
- **Films longer than the music** (2026-11-05): `assets/music.mp3` is 52.0 s. From Episode 27 on, `tools/build.py`
  loops it on a beat (jumps back 32 beats, 30 ms crossfade) when the film is longer; shorter films build exactly as
  before.
- **Caption tone** (2026-11-05): `detect.py` passes a caption only at 70+ overall with every signal at 55+. A list of
  same-length steps written in the third person lands in REVIEW; contractions, "you" and "I", and a few short
  sentences between long ones fix it.
- **Business Suite caption by paste** (2026-11-05): the caption box is a Draft.js editor. `execCommand('insertText')`
  with line breaks garbles it: the browser adds lines Draft doesn't know about, and select-all plus Delete leaves them
  on screen. Into the empty box, put the caret at its start and dispatch a `paste` ClipboardEvent whose DataTransfer
  holds caption.txt as text/plain. Draft makes one `[data-block=true]` per line, so each block's textContent can be
  checked against the caption line by line. To start a reel over, don't use the composer's Cancel: it opens an
  in-page "leave page?" modal (its Cancel keeps the composer, "Exit now" throws the reel away), and a plain
  navigation stops at Chrome's "Leave site?" dialog. The Scheduled list's caption preview goes through Chrome's
  translate (it showed "a video calls"); the editor itself is `notranslate`, so check the caption there.
- **Business Suite login can change mid-run** (2026-11-05): twice, a few seconds to minutes after a reel was
  scheduled, the Business Suite tab dropped out of Claude's tab group. Every new tab then opened Business Suite as
  the Facebook account "Pranjal Agarwal", which has no access to any Page or Instagram profile ("Unable to access
  Meta Business Suite with this account"). The packetpath1210 login seemed to hold only in the tab where the user
  made it: after the user logged in again, that same tab scheduled the other 12 reels without dropping. Check "Share
  here" before every upload, and stop for the user when it isn't packetpath1210.
- **Business Suite reels in two batches** (2026-11-05): `python tools/mbs_reel_batch.py NN YYYY-MM-DD 9am|7pm <tabId>`
  prints the steps that scheduled Episodes 28-40: one browser_batch up to "Add video", the `file_upload`, then one
  browser_batch that pastes the caption, sets the date and time and clicks Schedule only after every check passes.
  Mid-run, Chrome's translate changed the date picker's day labels ("Saturday, November 7, 2026" became "Saturday,
  7 November 2026") and gave the minute and AM/PM fields Hindi aria-labels, so a day picked by its full label went
  missing. The tool picks the day by number and year, checks the month in the date field and finds the time fields
  by position. Right after Schedule, Content → Scheduled may not list the new reel until it's reloaded.
- **Getting the logged-in tab back** (2026-11-05, carousel run): while another Claude session was posting from the
  same browser, the logged-in composer tab kept "dropping out" of this session's tab group, four times in a few
  minutes. The tab never left its group: `select_browser` with the same deviceId re-attached the session to it every
  time, with the upload, caption and date intact. Do that before each batch while it keeps happening. Don't open a
  new tab instead: a fresh Business Suite tab is the "Pranjal Agarwal" account again, and the user has to log in.

- **Local voice batch** (2026-11-14, Episodes 41-68): Ryan takes run about 6-7 minutes per episode, one at a time on
  the GPU, so record every take in one background loop in slot order and let workers finish the rest as takes land.
  Ryan reads slower than Todd: films came out 49-62 s. Slips fixed through `say.json`: "UIDAI" (voice it from
  "U-I-D-A-I"), "NPCI" ("NPC. It"), "dedupe" ("de-dupe"). A re-record with `--only N` gives identical audio unless the
  line's text changes (the voice is deterministic per text and seed), so change the wording or the respelling. Don't
  post while takes or renders run: Business Suite's tab freezes, and a frozen file_upload can land twice (16 photos);
  the batch's 8-photo check stops before anything is scheduled.
- **Business Suite in Hindi, new wordings** (2026-11-15): Chrome's translate showed the post composer's "Post it in" as
  "इसमें पोस्ट करें" and the success dialog as "आपकी पोस्ट शेड्यूल की गई", so add both to the checks. The Scheduled list
  shows each slot as "28 नवंबर 07:00 PM"; counting those lines is a quick check of a whole batch.
- **YouTube time field** (2026-11-15): Studio writes the time with a narrow no-break space ("7:00 PM"), so match
  it with `\s`, not a plain space. Typing "Nov 17, 2026" into the open date picker's text field and pressing Enter sets
  the day reliably. The upload limit counts the last 24 hours: 10 uploads from 21:35 on 14 Nov blocked the next one
  until about 21:35 on 15 Nov.
- **Batch of 2026-12-09/10** (Episodes 69-82, made in one evening):
  - Four sub-agents built panels, renders and captions in parallel, 3-4 episodes each, while one background loop
    recorded every voice in slot order. Voices took about 7 minutes per episode and renders followed as they landed;
    all 14 were ready in about 2 hours. A worker's `--only` re-record waits behind the loop on the GPU lock.
  - Voice slips fixed through script words or `say.json`: "change" → "chain" (wrote "update"), "store it" → "stored"
    (wrote "keep it"), "Polling" → "Pauling" (`"Polling": "Poling"`), "fan-out" → "stand out" (`"fan-out": "fann out"`,
    and "With" in front of the line), "read" → "red" (`"read": "reed"`), "a cache" → "the cache" (`"cache": "cash"`),
    "ACID" → "acidide" (`"ACID": "acid"`).
  - The Instagram Chrome profile had disconnected by the time posting started. The user reconnected it, and it showed
    up under a new name ("Nexus"), still with deviceId 685b5ce6. Studio was on the Jobreach channel again, so it went
    through `youtube.com/channel_switcher` first.
  - YouTube's schedule date picker opened above the field once instead of below it, so a click at fixed coordinates
    typed into nothing. `tools/yt_upload_batch.py` finds the date and time inputs by script instead.
  - In Business Suite the "pp video file input" ref changed between composer loads (ref_153, ref_172, ref_166), so
    run `find` first and pass its ref to `file_upload`. Don't put a guessed ref in the same batch.

## Rules that travel with the folder

- **Privacy:** never send this channel's code, footage, audio, screenshots or site captures to a hosted AI API
  unless the user approves it in that session; snapshots always run with `--describe false`. The ElevenLabs
  connector for voice is the approved exception.
- **Installs:** install new tools, skills or packages only with the user's OK (saying "setup" approves the doctor's
  list; the whisper.cpp build is asked separately).
- Run Python as `python`, never `python3` (on Windows `python3` is the Microsoft Store stub).

## Repo and machines

- The repo is `https://github.com/pranjal-agarwal01/packetpath` (private), branch `main`. Keep it private: it holds a
  reference reel that belongs to someone else.
- `git pull --rebase` before work that changes files ("setup", "packetpath", "GO", any episode work). After a run,
  commit and push. Commits use the machine's own git identity and never carry Claude attribution: no
  `Co-Authored-By: Claude`, no "Generated with Claude Code". Before pushing, check
  `git log origin/main..HEAD --format="%an %ae | %cn %ce | %s %b"` for any Claude or Anthropic trace and reword it out.
- **One machine posts at a time.** If the pull shows another machine scheduled days, start after them.
- Not in git (rebuilt per machine): `node_modules/` (`doctor.py --fix` runs `npm ci`), renders, snapshots,
  HyperFrames' preview cache and `voice-paced.wav`. The posted videos in `posts/` are in git;
  `python tools/verify_render.py` proves a machine re-renders them the same.

The machines that run this channel. Chrome profile deviceIds belong to one machine, so each machine has its row;
find yours by `python -c "import socket; print(socket.gethostname())"`. "setup" adds a new machine's row.

| Machine (hostname) | Instagram / Business Suite profile (deviceId) | YouTube Studio profile (deviceId) | Added |
|---|---|---|---|
| `Pranjal_Agarwal` | `685b5ce6-7469-4a33-adf5-18e1e41f3474` | `88866aa0-b353-4a97-831c-2d7133382515` | 2026-10-12, the first PC (Windows) |

## Machine-level, not in this folder

- Programs: ffmpeg, Node 20+, Python 3.10+ with `requirements.txt`, git.
- whisper.cpp v1.9.5 and its small.en model in `~/.cache/hyperframes/whisper` (`tools/machine.py` finds them).
- The HyperFrames CLI itself comes from npm through `tools/hf.mjs`; the skills it pairs with are in
  `setup/claude-skills` (`doctor.py --fix` copies missing ones into `~/.claude/skills`).
- Accounts: the ElevenLabs custom connector (`https://api.elevenlabs.io/v1/mcp`, the account with credits) on the
  user's claude.ai account, the Claude in Chrome extension in the posting Chrome profiles, and the Business Suite
  and YouTube logins.
