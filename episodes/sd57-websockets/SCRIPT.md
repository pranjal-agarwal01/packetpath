# SCRIPT v1 — sd57-websockets (2026-11-14)

**Topic:** WebSockets: keeping a live line open (TOPICS.md episode 057)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 110 words.
**Hook:** "Don't poll your server every second. Open one line and let it talk." Scores 78.6 with `tools/ig/hookscore.py`.

Fact check (RFC 6455, The WebSocket Protocol):
- The opening handshake is an HTTP/1.1 GET with "Upgrade: websocket" and "Connection: Upgrade" headers (plus
  Sec-WebSocket-Key). The server answers "HTTP/1.1 101 Switching Protocols". After that the TCP connection carries
  WebSocket frames in both directions, and either side can send at any time (full duplex).
- Polling: the client repeats ordinary requests on a timer; when nothing changed, the request was wasted. ("Every
  second" in the hook is an example interval.)
- The cost is server-side state: each open connection holds a socket and memory for as long as it lives, so servers
  and load balancers must handle many long-lived connections (and idle timeouts; RFC 6455 has ping/pong frames).

---

## Line 1

    Don't poll your server every second. Open one line and let it talk.

## Line 2

    Polling means the browser keeps asking, "anything new?" Most answers are no, and each one costs a request.

## Line 3

    A WebSocket starts as a normal HTTP request, with one extra header: upgrade.

## Line 4

    The server answers 101, switching protocols, and the connection stays open.

## Line 5

    Now either side can send a message any time. The server pushes news the moment it happens.

## Line 6

    The catch: every open line holds server memory, so plan for many long-lived connections.

## Line 7

    Stop asking. Upgrade once, keep the line open, and let the server talk.

## Line 8

    Save this for your interview, and follow for part fifty-eight.
