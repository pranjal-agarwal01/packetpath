# SCRIPT v1 — sd13-quiz-page-load (2026-10-22)

**Topic:** Quiz: put the steps of loading a page in order (TOPICS.md episode 013)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 107 words.
**Hook:** "Five steps load a web page. Order them before I do. No peeking." Scores 81.6 with `tools/ig/hookscore.py`.

Fact check:
- Classic HTTPS page load over HTTP/1.1 or HTTP/2: DNS lookup, TCP three-way handshake (SYN, SYN-ACK, ACK), TLS handshake, HTTP request/response, render.
- HTTP/3 runs over QUIC (UDP), which merges the transport and TLS handshakes; cached DNS skips step one. Both caveats go in the caption.
- TOPICS.md planned "7 steps"; Episode 01 used 7 stages (URL, DNS, TCP, TLS, HTTP, SERVER, RENDER). The 5-stage strip keeps the five network steps.

---

## Line 1

    Five steps load a web page. Order them before I do. No peeking.

## Line 2

    One: DNS. The browser can't connect until it finds the server's IP address.

## Line 3

    Two: TCP. The browser and server shake hands in three quick messages to open a connection.

## Line 4

    Three: TLS. The two sides agree on keys, so everything after is encrypted.

## Line 5

    Four: HTTP. Only now does the browser send its request: get me the page.

## Line 6

    Five: render. The HTML comes back, and the browser turns it into pixels on your screen.

## Line 7

    DNS, TCP, TLS, HTTP, render. Did you get all five in order?

## Line 8

    Save this for your interview, and follow for part fourteen.
