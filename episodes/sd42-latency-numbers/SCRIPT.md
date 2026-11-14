# SCRIPT v1 — sd42-latency-numbers (2026-11-14)

**Topic:** Latency numbers every engineer should know (TOPICS.md episode 042)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 106 words.
**Hook:** "Don't guess latency in your interview. Know these five numbers." Scores 83.0 with `tools/ig/hookscore.py`.

Fact check (orders of magnitude, labelled APPROXIMATE on screen):
- Source: the latency table popularised by Jeff Dean ("Numbers Everyone Should Know") and Peter Norvig ("Teach Yourself
  Programming in Ten Years", "Approximate timing for various operations on a typical PC"), as widely reproduced.
- Main memory reference: about 100 ns.
- Random 4 KB read from an SSD: about 150 µs in the common table (NVMe drives today are often tens of µs); the script
  says "about a hundred microseconds", and memory vs SSD is "roughly a thousand times" (100 ns vs 100-150 µs).
- Round trip within the same data center: about 500 µs (half a millisecond).
- Disk seek (spinning disk): about 10 ms.
- Packet California → Netherlands → California: about 150 ms (the script says "California to Europe and back").
- These are rough, hardware-dependent figures; every panel carries an APPROXIMATE label.

---

## Line 1

    Don't guess latency in your interview. Know these five numbers.

## Line 2

    First, memory. One read from main memory takes about a hundred nanoseconds.

## Line 3

    An SSD random read takes about a hundred microseconds. That's roughly a thousand times slower.

## Line 4

    A network round trip inside one data center is about half a millisecond.

## Line 5

    A spinning disk seek is around ten milliseconds, so random reads there hurt.

## Line 6

    And a packet from California to Europe and back takes about a hundred and fifty milliseconds.

## Line 7

    Memory, SSD, data center, disk, ocean. Every step is a big jump, so keep hot data close.

## Line 8

    Save this for your interview, and follow for part forty-three.
