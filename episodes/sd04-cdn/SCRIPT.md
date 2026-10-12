# SCRIPT v1 — sd04-cdn (2026-10-12)

**Topic:** How a CDN gets a video to you (TOPICS.md episode 004)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 50s, 114 words.
**Hook:** "The server is an ocean away, but your video starts almost instantly. How?" Scores 75 with `/ig-reel hookscore.py`.

Fact check:
- A CDN (content delivery network) keeps copies of content on edge servers in many locations, close to users.
- Requests are routed (by DNS or anycast) to a nearby edge instead of the origin server.
- On a miss, the edge fetches the content from the origin and caches it for later viewers.
- Streaming video is split into short segments (HLS/DASH), so playback starts before the whole file arrives.
- "An ocean away" and "almost instantly" are a scenario, not a measurement.

---

## Line 1

    The server is an ocean away, but your video starts almost instantly. How?

## Line 2

    Without help, every viewer would pull the video from that one faraway server. Slow.

## Line 3

    So a CDN keeps copies on edge servers, in cities all over the world.

## Line 4

    Your request goes to a nearby edge, not the faraway origin. Short trip, fast start.

## Line 5

    Edge doesn't have it yet? It fetches it from the origin once, then keeps a copy for everyone nearby.

## Line 6

    And videos come in small chunks, so playback starts before the whole file arrives.

## Line 7

    Origin, edge, nearby copy, small chunks. That's how a CDN gets a video to you.

## Line 8

    Save this for your interview, and follow for part five.
