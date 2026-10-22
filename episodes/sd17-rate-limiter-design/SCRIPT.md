# SCRIPT v1 — sd17-rate-limiter-design (2026-10-22)

**Topic:** Design a rate limiter, part 1: where it sits and what it counts (TOPICS.md episode 017)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 115 words.
**Hook:** "Design a rate limiter. Don't touch the algorithm until you know where it sits." Scores 75.7 with `tools/ig/hookscore.py`.

Fact check:
- Client-side limits can be bypassed, so enforcement is server side: middleware or an API gateway / reverse proxy (NGINX limit_req, Envoy, AWS API Gateway throttling). "Often", not always.
- Common keys: user ID, API key, IP address. Per-IP limits hit shared IPs (NAT, offices), the reason to prefer user ID when there is one.
- HTTP 429 Too Many Requests (RFC 6585), which says a Retry-After header MAY be included.
- Part 6 = Episode 06, the token bucket.

---

## Line 1

    Design a rate limiter. Don't touch the algorithm until you know where it sits.

## Line 2

    Not on the client. Anyone can edit client code, so the limit lives on your side.

## Line 3

    Put it in front of your servers, often in the API gateway, so every request passes it.

## Line 4

    Next, what does it count? Requests per user, per API key, or per IP.

## Line 5

    Logged-in users by ID, anonymous ones by IP. The counting itself? The token bucket from part six.

## Line 6

    Over the limit? Send a 429, with a Retry-After header saying when to come back.

## Line 7

    Server side, at the gateway, counted per user, answered with a 429.

## Line 8

    Save this for your interview, and follow for part eighteen.
