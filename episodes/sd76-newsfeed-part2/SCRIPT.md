# SCRIPT v1 — sd76-newsfeed-part2 (2026-12-09)

**Topic:** Design a news feed, part 2: building the feed (TOPICS.md episode 076)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
A generic design, simplified.
- Fan-out on write (push): on post, the post ID is written into each follower's precomputed feed list; reads are a single fetch.
- For accounts with huge follower counts that means millions of writes per post.
- Fan-out on read (pull): those posts are fetched and merged when the reader opens the feed.
- Hybrid push/pull is the documented approach at large scale (Twitter's timeline architecture, Raffi Krikorian, QCon 2012, merges high-follower accounts at read time). Stated as 'often'.
- 'Fifty million followers' is a scenario.

---

## Line 1

    A celebrity with fifty million followers posts once. Whose feed gets it, and when?

## Line 2

    With fan-out on write, your new post's ID is copied into every follower's feed.

## Line 3

    Reading a feed is then fast: just fetch that ready-made list.

## Line 4

    But a celebrity post means millions of writes at once.

## Line 5

    With fan-out on read, celebrity posts are merged in when you open the app.

## Line 6

    So big feeds often mix both: push for most, pull for celebrities.

## Line 7

    Precompute for most, merge for the famous.

## Line 8

    Save this, and follow for part seventy-seven.
