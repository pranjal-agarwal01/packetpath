# SCRIPT v1 — sd70-monolith-micro (2026-12-09)

**Topic:** Monolith vs microservices (TOPICS.md episode 070)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
- Netflix ran a monolithic application in its own data centres and moved to hundreds of microservices on AWS between 2008 and 2016 (Netflix, 'Completing the Netflix Cloud Migration', Feb 2016; Netflix tech talks cite 500-700+ services).
- Monolith trade-offs (one codebase, one deploy, scaled as a unit) and microservices trade-offs (independent deploys, data per service, network failures, operational load) follow Martin Fowler, 'Microservices' (2014) and 'MonolithFirst' (2015).
- 'Start with a monolith, split when needed' is Fowler's MonolithFirst advice, stated as advice, not fact.

---

## Line 1

    Netflix began as one big program. Now it's hundreds of services. Which should you build?

## Line 2

    A monolith is one codebase, one deploy. Simple to debug.

## Line 3

    But every update ships everything, and you scale it all together.

## Line 4

    Microservices split by feature. Each owns its data and deploys alone.

## Line 5

    The cost: network calls that fail, and far more to run.

## Line 6

    Start with one. Split a piece out when it truly needs to.

## Line 7

    One app until it hurts. Then split, piece by piece.

## Line 8

    Save this, and follow for part seventy-one.
