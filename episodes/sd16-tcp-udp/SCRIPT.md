# SCRIPT v1 — sd16-tcp-udp (2026-10-22)

**Topic:** TCP vs UDP (TOPICS.md episode 016)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "TCP never skips a lost packet. That's why your video call usually avoids it." Scores 79.3 with `tools/ig/hookscore.py`.

Fact check:
- TCP: connection setup (three-way handshake), sequence numbers on every byte, in-order delivery, retransmission of lost segments; data behind a gap is held until it arrives (head-of-line blocking).
- UDP: connectionless, no sequence numbers, no retransmission, no ordering (RFC 768).
- Real-time media (WebRTC, Zoom) prefers UDP and falls back to TCP/TLS when UDP is blocked, hence "usually". Apps can add their own sequence numbers on top (RTP); UDP itself has none.
- HTTP/3 runs on QUIC over UDP, with its own reliability; mentioned in the caption.

---

## Line 1

    TCP never skips a lost packet. That's why your video call usually avoids it.

## Line 2

    TCP opens a connection first, then numbers every packet it sends.

## Line 3

    Packets arrive out of order? The receiver puts them back in line.

## Line 4

    One goes missing? It's sent again, and everything behind it waits.

## Line 5

    UDP skips all of that. No connection, no numbers, no resend. It just fires packets.

## Line 6

    On a live call, a late packet is useless anyway, so UDP wins. For a file or a web page, every byte matters: TCP.

## Line 7

    Ordered and reliable, or fast and forgetful. Pick by what a late packet costs you.

## Line 8

    Save this for your interview, and follow for part seventeen.
