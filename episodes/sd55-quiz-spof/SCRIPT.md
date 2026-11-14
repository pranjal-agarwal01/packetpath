# SCRIPT v1 — sd55-quiz-spof (2026-11-14)

**Topic:** Quiz: spot the single point of failure (TOPICS.md episode 055)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 119 words.
**Hook:** "Quiz: five designs, one weak spot each. Can you find every single point of failure?" Scores 73.0 with `tools/ig/hookscore.py`.

Fact check (general architecture, no numbers):
- A single point of failure is a component whose failure stops the whole system, because nothing else can take its
  place (the standard definition; the fix is redundancy).
- One load balancer in front of the app servers: if it fails, no traffic reaches them (hence pairs of load balancers
  or a managed, multi-zone one).
- One database with no replica: every request that needs data fails until it is back (hence replicas and failover).
- One data center (or one availability zone): a power or network outage there takes everything down (hence multiple
  zones or regions).
- One DNS provider: if its name servers stop answering, lookups for the domain start failing as resolvers' cached
  answers expire (hence secondary DNS from a second provider). The script says "lookups fail", not "instantly offline".
- One instance of the auth service: if it is down, nobody can log in (hence several instances behind a balancer).

---

## Line 1

    Quiz: five designs, one weak spot each. Can you find every single point of failure?

## Line 2

    One: two app servers behind one load balancer. The load balancer: if it dies, nothing gets in.

## Line 3

    Two: three web servers, one database, no replica. The database: lose it, and everything stops.

## Line 4

    Three: everything runs in one data center. One power or network outage takes it all down.

## Line 5

    Four: your domain uses a single DNS provider. If it fails, lookups for your site fail.

## Line 6

    Five: every login goes through a single auth server. If it's down, nobody can sign in.

## Line 7

    Anything you only have one of can take you down. How many did you get?

## Line 8

    Save this for your interview, and follow for part fifty-six.
