# SCRIPT v1 — sd24-rate-limiter-shared (2026-10-30)

**Topic:** Design a rate limiter, part 2: counting across many servers (TOPICS.md episode 024)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Two servers can quietly double your rate limit, unless they share one counter." Scores 78.6 with `tools/ig/hookscore.py`.

Fact check:
- Part 2 of episode 017 (where the limiter sits, what it counts).
- Independent per-instance counters behind a load balancer let a client through up to N times the limit (N instances); "a hundred" is a scenario, labelled on screen.
- Shared counter: Redis INCR is atomic and returns the new value, so concurrent increments from different servers never lose an update; a key per user per window with EXPIRE gives a fixed-window counter (token bucket needs a Lua script for an atomic read-modify-write).
- Read-then-write from two servers can both pass the check (race); one atomic step avoids it.
- Store outage: fail open (allow) or fail closed (block) is a design decision to state.

---

## Line 1

    Two servers can quietly double your rate limit, unless they share one counter.

## Line 2

    Each server keeps its own count, and only sees the requests that land on it.

## Line 3

    So with a limit of a hundred, a user can get a hundred through each one.

## Line 4

    The fix: one shared counter, in a fast in-memory store like Redis.

## Line 5

    Each request adds one to that user's key, in a single atomic step, so no two servers miscount.

## Line 6

    And if the store goes down? Decide up front: let traffic through, or block it.

## Line 7

    One counter, shared by every server. The limit holds, however many you add.

## Line 8

    Save this for your interview, and follow for part twenty-five.
