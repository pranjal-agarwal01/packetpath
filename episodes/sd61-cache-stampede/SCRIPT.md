# SCRIPT v1 — sd61-cache-stampede (2026-11-14)

**Topic:** Pattern: Cache stampede (TOPICS.md episode 061)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Never let a hot cache key expire on its own. Your database pays for it." Scores 70.0 with `tools/ig/hookscore.py`.

Fact check (a well-known failure pattern; no numbers):
- Cache stampede (also "dog-piling"): when a popular cached value expires, the concurrent requests that arrive before
  it is rebuilt all miss and all recompute it against the backing store at once.
- Fixes in common use: a lock / request coalescing ("single flight") so one request rebuilds while the others wait or
  are served the stale value; refreshing hot keys before they expire (early or probabilistic early expiration, e.g.
  Vattani, Chierichetti, Lowenstein, "Optimal Probabilistic Cache Stampede Prevention", VLDB 2015); and random jitter
  on TTLs so many keys don't expire at the same moment.

---

## Line 1

    Never let a hot cache key expire on its own. Your database pays for it.

## Line 2

    A popular item sits in the cache, so the database barely sees its traffic.

## Line 3

    Then its timer runs out, and every request in that moment misses the cache.

## Line 4

    They all go to the database to rebuild the same value at once. That's a stampede.

## Line 5

    Fix one: a lock. The first request rebuilds it. The rest wait, or get the old value.

## Line 6

    Fix two: refresh hot keys just before they expire, and add a little random jitter to expiry times.

## Line 7

    One key expires, everyone stampedes. Let one request rebuild, and refresh early.

## Line 8

    Save this for your interview, and follow for part sixty-two.
