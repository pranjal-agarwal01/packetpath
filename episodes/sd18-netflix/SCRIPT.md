# SCRIPT v1 — sd18-netflix (2026-10-22)

**Topic:** How Netflix gets a show to your TV (simplified) (TOPICS.md episode 018)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 113 words.
**Hook:** "Your Netflix show doesn't stream from Amazon's cloud. It's in a box near you." Scores 75.1 with `tools/ig/hookscore.py`.

Fact check:
- Simplified, from Netflix's public Open Connect material (openconnect.netflix.com, Open Connect Overview PDF) and Netflix tech talks.
- Open Connect Appliances (OCAs) are Netflix's own servers, embedded in ISP networks or placed at internet exchange points.
- OCAs are filled during off-peak hours (a configurable fill window) with content predicted to be popular.
- The control plane (playback, steering) runs on AWS; the steering service picks the OCAs for a title and hands the client their URLs.
- Clients stream from the OCA with adaptive bitrate, switching quality as throughput changes.
- "Near you" = inside your ISP or at a nearby exchange point.

---

## Line 1

    Your Netflix show doesn't stream from Amazon's cloud. It's in a box near you.

## Line 2

    Netflix runs its own delivery network, Open Connect, with servers inside internet providers.

## Line 3

    In quiet, off-peak hours, those servers fill up with shows people are likely to watch.

## Line 4

    You press play. Your app first asks Netflix's control servers, which do run on Amazon's cloud.

## Line 5

    They pick the best nearby box with your show, and send back where to stream from.

## Line 6

    The video streams from that box, and quality shifts up or down with your connection.

## Line 7

    Fill off-peak, ask the cloud, stream from nearby. It was already close to you.

## Line 8

    Save this for your interview, and follow for part nineteen.
