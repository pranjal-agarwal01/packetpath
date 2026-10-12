# SCRIPT v1 — sd06-token-bucket (2026-10-12)

**Topic:** Rate limiting: the token bucket (TOPICS.md episode 006)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 50s, 106 words.
**Hook:** "One bot sends a thousand requests a second. Your API won't survive it." Scores 78 with `/ig-reel hookscore.py`.

Fact check:
- A rate limiter caps how many requests a client can make in a period, to protect a service from overload and abuse.
- Token bucket: a bucket holds up to N tokens, refilled at a fixed rate; each request takes one; an empty bucket means rejection.
- HTTP 429 is "Too Many Requests" (RFC 6585).
- The bucket's capacity allows short bursts while the long-run average stays at the refill rate.
- "A thousand requests a second" and "one every second" are example numbers, not measurements.

---

## Line 1

    One bot sends a thousand requests a second. Your API won't survive it.

## Line 2

    So you add a rate limiter. It caps how many requests each user gets.

## Line 3

    The classic design is a token bucket. Every user gets a bucket of tokens.

## Line 4

    Each request spends one token. Bucket empty? The request is rejected with a 429, too many requests.

## Line 5

    Tokens drip back in at a steady rate, say one every second.

## Line 6

    Since the bucket holds a few spare tokens, short bursts are fine, but the average stays capped.

## Line 7

    Bucket, tokens, refill, 429. That's how APIs stay standing.

## Line 8

    Save this for your interview, and follow for part seven.
