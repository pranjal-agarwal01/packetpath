# SCRIPT v1 — sd20-quiz-cache (2026-10-22)

**Topic:** Quiz: browser cache, CDN or server, who answers first? (TOPICS.md episode 020)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 114 words.
**Hook:** "Quiz: who answers your request first? Your browser, a CDN, or the server?" Scores 75.0 with `tools/ig/hookscore.py`.

Fact check:
- HTTP caching (RFC 9111): a fresh response in the browser cache (within max-age) is reused without a request.
- A stale one is revalidated or refetched; for a site behind a CDN that request reaches the nearest edge first (anycast/DNS steering).
- Edge hit: served from the edge, origin not contacted. Miss: the edge fetches from origin and stores a copy per the cache headers.
- Applies to cacheable responses on a site that uses a CDN; the caption says so. Revalidation with 304 is a detail left to the caption.

---

## Line 1

    Quiz: who answers your request first? Your browser, a CDN, or the server?

## Line 2

    First, your browser checks its own cache. Is the saved copy still fresh? Then nothing leaves your device.

## Line 3

    Expired? The request goes out, to the CDN edge closest to you.

## Line 4

    The edge has a copy? It answers from nearby, and the server never hears about it.

## Line 5

    Only on a miss does the request travel all the way to the origin server.

## Line 6

    The server answers, and the edge keeps a copy, so the next person nearby gets it fast.

## Line 7

    Browser, then CDN, then server. Closest copy wins. Did you get it right?

## Line 8

    Save this for your interview, and follow for part twenty-one.
