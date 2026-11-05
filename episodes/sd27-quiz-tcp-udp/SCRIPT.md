# SCRIPT v1 — sd27-quiz-tcp-udp (2026-10-30)

**Topic:** Quiz: TCP or UDP? Five apps, you pick (TOPICS.md episode 027)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take, recorded 2026-11-05 with every "UDP" voiced from "U.D.P." (Episode 23's take slurred it)
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 108 words.
**Hook:** "Quiz: TCP or UDP? Five apps, and you pick before I do." Scores 80.8 with `tools/ig/hookscore.py`.

Fact check:
- Email: SMTP runs over TCP (RFC 5321). SSH runs over TCP (RFC 4253).
- DNS: queries usually go over UDP port 53, falling back to TCP for large responses and zone transfers (RFC 1035, RFC 7766); DNS over HTTPS/TLS is TCP or QUIC, hence "usually".
- Video calls: WebRTC and most conferencing send media over UDP (SRTP) and fall back to TCP/TLS relays when UDP is blocked, hence "usually".
- Fast-paced games send state updates over UDP; old updates are superseded by newer ones.
- Rule of thumb from episode 016: pick by what a late packet costs you.

---

## Line 1

    Quiz: TCP or UDP? Five apps, and you pick before I do.

## Line 2

    One: sending an email. Every word has to arrive, in the right order. That's TCP.

## Line 3

    Two: a DNS lookup. One tiny question, one tiny answer, no setup needed. Usually UDP.

## Line 4

    Three: a video call. A frame that shows up late is useless, so usually UDP.

## Line 5

    Four: typing commands on a server over SSH. Every keystroke counts. TCP.

## Line 6

    Five: player positions in a fast online game. Old positions are worthless, so usually UDP.

## Line 7

    Every byte matters? TCP. Late means useless? UDP. How many did you get right?

## Line 8

    Save this for your interview, and follow for part twenty-eight.
