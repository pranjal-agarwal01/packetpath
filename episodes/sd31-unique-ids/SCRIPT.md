# SCRIPT v1 — sd31-unique-ids (2026-10-30)

**Topic:** Design a unique ID generator (Snowflake-style IDs) (TOPICS.md episode 031)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 106 words.
**Hook:** "Your tweet's ID never came from a central counter. It's sixty-four bits." Scores 76.4 (scored as "It's 64 bits."; spoken as words) with `tools/ig/hookscore.py`.

Fact check:
- Twitter Engineering, "Announcing Snowflake" (2010) and the snowflake README: 41-bit millisecond timestamp (custom epoch), 10-bit machine id, 12-bit sequence, plus one unused sign bit = 64 bits. Tweet IDs are Snowflake IDs.
- 12 bits = 4,096 IDs per millisecond per machine; IDs are k-sorted (roughly by time across machines).
- Single auto-increment database: simple, but every insert depends on it (bottleneck, single point of failure).
- UUID v4: 128 random bits, no coordination, not time-ordered (UUID v7, RFC 9562, is time-ordered: caption).

---

## Line 1

    Your tweet's ID never came from a central counter. It's sixty-four bits.

## Line 2

    One database counting up is simple, until every server is waiting on it.

## Line 3

    Random UUIDs need no coordination, but they're long, and they don't sort by time.

## Line 4

    Twitter's Snowflake fits an ID in sixty-four bits. Forty-one of them hold the time, in milliseconds.

## Line 5

    Ten bits name the machine, and twelve count up within the same millisecond.

## Line 6

    So each machine can make four thousand and ninety-six IDs per millisecond, roughly in time order.

## Line 7

    Time, machine, counter. Unique everywhere, and no server has to ask another.

## Line 8

    Save this for your interview, and follow for part thirty-two.
