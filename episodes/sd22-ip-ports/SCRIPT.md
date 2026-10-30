# SCRIPT v1 — sd22-ip-ports (2026-10-30)

**Topic:** IP addresses and ports: how data finds the right app (TOPICS.md episode 022)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 115 words.
**Hook:** "Only one IP, yet your browser, Spotify and WhatsApp each get their own data." Scores 70.0 (written with "IP address"; the shorter "IP" scores a little higher) with `tools/ig/hookscore.py`.

Fact check:
- An IP address identifies a host's network interface; a port (16 bits, 0-65535) identifies the socket, so the app.
- HTTPS servers listen on port 443 by default (IANA well-known port).
- The client's OS assigns an ephemeral source port per connection (IANA range 49152-65535; Linux uses 32768-60999).
- A TCP connection is identified by source IP, source port, destination IP, destination port (plus protocol).
- Incoming data is demultiplexed by port to the socket that owns it.
- Simplified: behind a home router, NAT changes the address the server sees (episode 050).

---

## Line 1

    Only one IP, yet your browser, Spotify and WhatsApp each get their own data.

## Line 2

    The IP address finds your device, like the street address of a building.

## Line 3

    The port finds the app inside it, like a flat number. Websites listen on port 443.

## Line 4

    Your side needs a port too, so your computer picks a temporary one for each connection.

## Line 5

    Now each connection is four numbers: your IP and port, and the server's IP and port.

## Line 6

    When a reply arrives, your computer reads the port and hands the data to that app.

## Line 7

    IP finds the building. The port finds the flat. Every reply finds its app.

## Line 8

    Save this for your interview, and follow for part twenty-three.
