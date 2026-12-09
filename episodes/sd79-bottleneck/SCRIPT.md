# SCRIPT v1 — sd79-bottleneck (2026-12-09)

**Topic:** Interview skills: find the bottleneck (TOPICS.md episode 079)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
Interview method, no factual claims; 'a thousand users / a million' is a scenario. Fixes named (cache, read replicas, sharding) are the standard ones.

---

## Line 1

    Your design works for a thousand users. At a million, something breaks first. Find it.

## Line 2

    Pick one request, and follow it through every box.

## Line 3

    Put a rough number on each: requests per second, or data per day.

## Line 4

    Compare each with what one machine can handle.

## Line 5

    The first box over its limit is the bottleneck. Often the database.

## Line 6

    Fix it, with a cache, replicas or sharding, then look for the next one.

## Line 7

    Follow the request, count, and fix the first thing that breaks.

## Line 8

    Save this, and follow for part eighty.
