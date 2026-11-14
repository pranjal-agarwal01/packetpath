# SCRIPT v1 — sd47-thundering-herd (2026-11-14)

**Topic:** Pattern: Thundering herd (TOPICS.md episode 047)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 113 words.
**Hook:** "Never let every client reconnect at once. The thundering herd can crash you again." Scores 75.7 with `tools/ig/hookscore.py`.

Fact check:
- The thundering herd problem: many processes or clients waiting on the same event are all woken when it happens,
  but only a few can be served, so the rest burn resources and pile up (the classic OS case is many processes blocked
  on one socket's accept(); the distributed case is every client reconnecting the moment a service recovers).
- Recovery overload is real and general: a just-restarted service has cold caches and fresh connection costs, so a
  burst of every client at once can push it past capacity, requests time out, and it can fail again (AWS Builders'
  Library, "Timeouts, retries, and backoff with jitter" and "Using load shedding to avoid overload").
- Fix one, jitter: each client waits a random delay before reconnecting or retrying, which spreads arrivals over time
  (same AWS article; "Exponential Backoff And Jitter", AWS Architecture Blog, 2015).
- Fix two, gradual ramp-up: let traffic back in a fraction at a time (admission control / slow start, e.g. load
  balancer slow-start mode that ramps new targets' share up over a window) while caches and connections warm up.
- No numbers on screen; the herd size is never given.

---

## Line 1

    Never let every client reconnect at once. The thundering herd can crash you again.

## Line 2

    A thundering herd is many waiters woken by one event, like your server coming back after an outage.

## Line 3

    The moment it's up, every client rushes in together, in the same second.

## Line 4

    The server can't handle them all at once. Requests time out, and it falls over again.

## Line 5

    Fix one: jitter. Each client waits a random delay first, so the arrivals spread out.

## Line 6

    Fix two: let traffic back in slowly, a small share at a time, while the server warms up.

## Line 7

    Same event, same second, same crash. Spread the herd out.

## Line 8

    Save this for your interview, and follow for part forty-eight.
