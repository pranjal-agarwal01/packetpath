# SCRIPT v1 — sd03-caching (2026-10-12)

**Topic:** Caching: why the second load is faster (TOPICS.md episode 003)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2
**Pacing:** tools/pace.py after recording
**Target:** about 50s, 114 words.
**Hook:** "Your first request took two seconds, but the second was almost instant." Scores 80 with `/ig-reel hookscore.py`.
**Loop:** the recap ends on "the second request", echoing the hook.

Fact check (standard, simplified to a server-side cache; nothing that needs a source):
- A cache keeps a copy of data in fast storage (memory) so repeat requests skip the slow work.
- Redis is an in-memory data store that's widely used as a cache.
- Cache hit: the data is in the cache. Cache miss: it isn't, so the app reads the database and stores a
  copy (the cache-aside pattern).
- TTL (time to live) is how long a cached copy is kept before it expires.
- "Two seconds" and "almost instant" are a scenario, not a measurement.

---

## Line 1 — Hook (Frame 1)

    Your first request took two seconds, but the second was almost instant. Why?

## Line 2 — The slow trip (Frame 2)

    The first time, your request goes all the way to the database. That's the slow trip.

## Line 3 — Cache (Frame 3)

    So the server keeps a copy in memory, in a cache like Redis.

## Line 4 — Hit (Frame 4)

    Next time, it checks the cache first. Found it? That's a cache hit, and it's fast.

## Line 5 — Miss (Frame 5)

    Not there? That's a cache miss. It asks the database, then saves a copy for next time.

## Line 6 — TTL (Frame 6)

    But copies get old. So each one gets a timer, called a TTL, and expires when it runs out.

## Line 7 — Recap (Frame 7)

    Cache hit, cache miss, TTL. That's why the second request is faster.

## Line 8 — Close (Frame 8)

    Save this for your interview, and follow for part four.
