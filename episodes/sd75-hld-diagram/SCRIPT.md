# SCRIPT v1 — sd75-hld-diagram (2026-12-09)

**Topic:** Interview skills: draw the high-level diagram (TOPICS.md episode 075)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
Interview advice, no factual claims beyond the standard building blocks (client, load balancer, stateless app servers, database, cache).
- 'Ten minutes into a design interview' is a scenario.

---

## Line 1

    Ten minutes into a design interview, you need one diagram. Draw these five boxes first.

## Line 2

    Start with the client: the phone or browser making the request.

## Line 3

    Then a load balancer, spreading traffic across stateless app servers.

## Line 4

    Behind them, the database, the one place the data really lives.

## Line 5

    Add a cache in front of it for the hot reads.

## Line 6

    Then trace one request through every box, out loud.

## Line 7

    Five boxes, one request. Details come after.

## Line 8

    Save this, and follow for part seventy-six.
