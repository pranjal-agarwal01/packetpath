# SCRIPT v1 — sd82-vertical-horizontal (2026-12-09)

**Topic:** Vertical vs horizontal scaling (TOPICS.md episode 082)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
- Vertical (scale up): a bigger machine; no code changes; limited by the largest machine available, and still a single point of failure.
- Horizontal (scale out): more machines behind a load balancer; a machine can fail while others serve; app servers should keep no local session state.
- 'Scale up first, then out' is stated as a common path, not a rule. 'Ten thousand users' is a scenario.

---

## Line 1

    Your app slows down at ten thousand users. You can buy a bigger server, or more servers.

## Line 2

    Vertical: a bigger machine, more CPU and memory. No code changes.

## Line 3

    But there's a ceiling, and it's still one machine that can fail.

## Line 4

    Horizontal: more machines behind a load balancer, sharing the traffic.

## Line 5

    Far more room, and one can fail safely, but servers should be stateless.

## Line 6

    A common path: scale up first, then out when one box isn't enough.

## Line 7

    Up is simpler. Out goes further.

## Line 8

    Save this, and follow for part eighty-three.
