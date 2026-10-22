# SCRIPT v1 — sd11-url-shortener (2026-10-22)

**Topic:** Design a URL shortener (TOPICS.md episode 011)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 106 words.
**Hook:** "Don't overthink the URL shortener. Seven characters cover three point five trillion links." Scores 81.8 (written as "... Seven characters cover 3.5 trillion links.") with `tools/ig/hookscore.py`.

Fact check:
- Base 62 = 10 digits + 26 lowercase + 26 uppercase. 62^7 = 3,521,614,606,208, about 3.5 trillion.
- Counter-based IDs encoded in base 62 are a standard design; they are guessable, so the caption mentions random or hashed codes as the alternative.
- Redirect with HTTP 301 (permanent, cacheable) or 302 (temporary, keeps every click countable); the caption says which to pick when.
- Read-heavy: links are created once and opened many times, so a cache in front of the store is the usual design. No ratio is claimed.

---

## Line 1

    Don't overthink the URL shortener. Seven characters cover three point five trillion links.

## Line 2

    A long link comes in, and the service hands back a short code.

## Line 3

    The code is just a counter, written in base sixty-two: digits, lowercase and uppercase letters.

## Line 4

    Save the code and the long link as one row in a key-value store.

## Line 5

    Someone opens the short link? Look up the code and redirect them to the long one.

## Line 6

    Links get opened far more often than they're made, so put a cache in front.

## Line 7

    Counter, base sixty-two, store, redirect. Seven characters, trillions of links.

## Line 8

    Save this for your interview, and follow for part twelve.
