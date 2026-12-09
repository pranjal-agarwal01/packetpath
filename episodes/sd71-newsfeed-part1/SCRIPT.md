# SCRIPT v1 — sd71-newsfeed-part1 (2026-12-09)

**Topic:** Design a news feed, part 1: posting and storing (TOPICS.md episode 071)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
A generic design, simplified (no single company's system).
- Media goes to object storage (S3-style) and the database stores a reference: the standard pattern for large binary files.
- The post row: post ID, author ID, caption, created time.
- Time-sortable IDs (Snowflake-style, Episode 31): the ID's top bits are a timestamp, so ordering by ID is ordering by time.
- The follow graph is a separate table; delivering posts into feeds is part 2 (Episode 76).

---

## Line 1

    You post a photo, and friends see it in seconds. Part one: where it's stored.

## Line 2

    The photo uploads straight to object storage, not the database.

## Line 3

    The app then calls create post, with your caption and the photo's link.

## Line 4

    The post service saves one small row: ID, author, caption, time.

## Line 5

    The ID sorts by time, so newest first is cheap.

## Line 6

    A follows table knows who should see it. Delivery is part two.

## Line 7

    Media to storage, posts to rows. Small writes stay fast.

## Line 8

    Save this, and follow for part seventy-two.
