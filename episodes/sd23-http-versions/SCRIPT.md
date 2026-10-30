# SCRIPT v1 — sd23-http-versions (2026-10-30)

**Topic:** HTTP/1.1 vs HTTP/2 vs HTTP/3 (TOPICS.md episode 023)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take, line 5 re-recorded and spliced in (take-2: "UDP" was slurred; the new line was voiced from "U.D.P.")
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 116 words.
**Hook:** "One lost packet can stall your whole page on HTTP 2. Not on HTTP 3." Scores 76.6 with `tools/ig/hookscore.py`.

Fact check:
- HTTP/1.1: one outstanding request per connection in practice (browsers don't pipeline), so browsers open several connections per host (commonly up to 6).
- HTTP/2 (RFC 9113): many streams multiplexed over one TCP connection, interleaved as frames.
- TCP delivers bytes in order, so one lost segment holds back data for every stream behind it (transport-level head-of-line blocking).
- HTTP/3 (RFC 9114) runs over QUIC (RFC 9000) on UDP; QUIC streams are independent, so loss stalls only the affected stream.
- QUIC combines the transport and TLS 1.3 handshakes (1 RTT; 0-RTT on resumption) and supports connection migration when the client's address changes (RFC 9000 section 9), hence "can survive".
- The hook's "whole page": everything on that HTTP/2 connection waits for the resend.

---

## Line 1

    One lost packet can stall your whole page on HTTP 2. Not on HTTP 3.

## Line 2

    HTTP 1.1 handles one request at a time per connection, so browsers open several connections at once.

## Line 3

    HTTP 2 sends every request over one connection, as separate streams that take turns.

## Line 4

    But that connection is TCP. If one packet goes missing, every stream waits for the resend.

## Line 5

    HTTP 3 runs on QUIC, over UDP. Each stream recovers from loss on its own.

## Line 6

    It also connects faster, and can survive your phone switching from Wi-Fi to mobile data.

## Line 7

    Several connections, then one, then independent streams. Now a lost packet stalls just one.

## Line 8

    Save this for your interview, and follow for part twenty-four.
