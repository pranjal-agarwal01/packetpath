# SCRIPT v1 — sd35-estimation (2026-11-05)

**Topic:** Back-of-envelope estimation: the method (TOPICS.md episode 035)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Nobody in a design interview wants your exact number. They want your method." Scores 78.6 with `tools/ig/hookscore.py`.

Fact check:
- The numbers are a scenario, said as assumptions: 10 million daily users, 2 posts a day, 1 KB a post, kept 5 years.
- A day has 86,400 seconds; rounding to 100,000 is the standard shortcut. 20,000,000 / 86,400 = 231 a second, "about two hundred".
- Peak at about twice the average is a common rule of thumb (Alex Xu, System Design Interview: "Peak QPS = 2 * QPS"); said as a plan.
- Storage: 20 million x 1 KB = 20 GB a day; x 365 x 5 = 36.5 TB, "about thirty-six terabytes".
- 400 writes a second is well within one relational database on ordinary hardware. Sharding at tens of terabytes is a judgment call, said as "planning to shard".

---

## Line 1

    Nobody in a design interview wants your exact number. They want your method.

## Line 2

    First, say your assumptions out loud: ten million daily users, each posting twice a day.

## Line 3

    Next, per second: a day is about a hundred thousand seconds, so two hundred posts a second.

## Line 4

    Traffic isn't flat, so plan for double at peak: four hundred a second.

## Line 5

    Storage: at one kilobyte a post, that's twenty gigabytes a day, about thirty-six terabytes in five years.

## Line 6

    Last, decide: one database takes those writes, but that much data means planning to shard.

## Line 7

    Assume, divide, double, store, decide. Show the method, not just the number.

## Line 8

    Save this for your interview, and follow for part thirty-six.
