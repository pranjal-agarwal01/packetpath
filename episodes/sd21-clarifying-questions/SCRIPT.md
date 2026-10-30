# SCRIPT v1 — sd21-clarifying-questions (2026-10-30)

**Topic:** The clarifying questions to ask in the first 5 minutes (TOPICS.md episode 021)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take, lines 4 and 6 re-recorded and spliced in (take-2: the first take said "red-heavy" and "light count")
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 106 words.
**Hook:** "Don't draw a single box until you've asked these five questions." Scores 85.6 with `tools/ig/hookscore.py`.

Fact check:
- Advice, not a measurement: requirements before design is the standard opening of a system design round (scale, core features and scope, read/write ratio, latency and availability, consistency).
- A hundred users vs a hundred million is a scenario, said as one.
- Read-heavy systems scale reads with caches and read replicas.
- Speed and downtime are the non-functional requirements (latency, availability); episode 028 goes deeper.
- Staleness: counters like likes are commonly eventually consistent; account balances need strong consistency.

---

## Line 1

    Don't draw a single box until you've asked these five questions.

## Line 2

    One: who uses it, and how many? A hundred users and a hundred million need different designs.

## Line 3

    Two: what must it do? Agree on three core features, and what's out of scope.

## Line 4

    Three: more reads or more writes? Mostly reads? Lean on caches and replicas.

## Line 5

    Four: how fast must it answer, and how much downtime is okay?

## Line 6

    Five: can data be a little stale? Likes on a post can lag. A bank balance can't.

## Line 7

    Users, scope, reads and writes, speed, freshness. Now draw the first box.

## Line 8

    Save this for your interview, and follow for part twenty-two.
