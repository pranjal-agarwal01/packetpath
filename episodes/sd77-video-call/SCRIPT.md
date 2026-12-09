# SCRIPT v1 — sd77-video-call (2026-12-09)

**Topic:** What happens when you join a video call: WebRTC, STUN, TURN (TOPICS.md episode 077)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
webrtc.org ('Peer connections', 'TURN server'); RFC 8489 (STUN); RFC 8656 (TURN); RFC 8445 (ICE).
- WebRTC does not define signaling: the app exchanges session descriptions and candidates through its own signaling server.
- Behind NAT a device knows only its private address; a STUN server returns the public (server-reflexive) address.
- ICE tries the candidate pairs and connects peer to peer when it can.
- When a direct path fails (symmetric NAT, firewalls), media is relayed through a TURN server.
- Group calls often use media servers (SFUs), so the hook says 'often'.

---

## Line 1

    You join a video call. Often, your video goes straight to theirs, no server between.

## Line 2

    First, both apps swap connection details through the call's signaling server.

## Line 3

    But behind a home router, your laptop doesn't know its public address.

## Line 4

    A STUN server tells it: here's the address the internet sees.

## Line 5

    With those addresses, the two try to connect directly, peer to peer.

## Line 6

    If firewalls block that, a TURN server relays the video between you.

## Line 7

    Direct when it can, relayed when it must. That's WebRTC.

## Line 8

    Save this, and follow for part seventy-eight.
