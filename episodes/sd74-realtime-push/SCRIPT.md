# SCRIPT v1 — sd74-realtime-push (2026-12-09)

**Topic:** Polling vs long polling vs WebSockets vs SSE (TOPICS.md episode 074)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
- Polling: the client repeats requests on a timer; most replies carry nothing new.
- Long polling: the server holds the request until data is available or a timeout, then the client re-requests (RFC 6202).
- Server-sent events: one long-lived HTTP response, server-to-client only (HTML Living Standard, EventSource).
- WebSockets: one full-duplex connection, either side sends at any time (RFC 6455).
- 'One-way: SSE, two-way: WebSockets' is a rule of thumb, stated as advice.

---

## Line 1

    Your chat app shows a new message instantly. There are four ways to push it.

## Line 2

    Polling: the app asks every few seconds. Most answers are empty.

## Line 3

    Long polling: the server holds the request open until there's news, then replies.

## Line 4

    Server-sent events: one open response, and the server streams updates down it.

## Line 5

    WebSockets: one connection, both sides send anytime. Best for chat and games.

## Line 6

    Pick the simplest that fits: one-way updates, SSE; two-way, WebSockets.

## Line 7

    Ask, wait, stream, or talk both ways.

## Line 8

    Save this, and follow for part seventy-five.
