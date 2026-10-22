# SCRIPT v1 — sd19-cascading-failure (2026-10-22)

**Topic:** Pattern: cascading failure, one slow service takes down the rest (TOPICS.md episode 019)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 111 words.
**Hook:** "One service gets five seconds slower, and your whole system can fail." Scores 80.0 with `tools/ig/hookscore.py`.

Fact check:
- Cascading failure through resource exhaustion: synchronous callers block on a slow dependency, exhausting thread pools / connection pools, and become slow themselves (Google SRE book, "Addressing Cascading Failures"; Nygard, Release It!).
- Timeouts bound how long a caller waits; circuit breakers stop calls to a failing dependency for a cool-down and fail fast (Nygard; Fowler's CircuitBreaker article).
- Five seconds and fifty milliseconds are scenario numbers, labelled as an example on screen.

---

## Line 1

    One service gets five seconds slower, and your whole system can fail.

## Line 2

    Service A calls B. Then B starts taking five seconds per answer, not fifty milliseconds.

## Line 3

    A's requests pile up waiting, until A runs out of threads and connections.

## Line 4

    Now A is slow too, so whatever calls A piles up. The failure climbs.

## Line 5

    Fix one: a timeout. If B doesn't answer fast, A gives up and moves on.

## Line 6

    Fix two: a circuit breaker. After enough failures, stop calling B for a while and fail fast.

## Line 7

    Slow, pile up, spread. Timeouts and breakers keep one slow service from sinking the rest.

## Line 8

    Save this for your interview, and follow for part twenty.
