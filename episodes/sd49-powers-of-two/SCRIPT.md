# SCRIPT v1 — sd49-powers-of-two (2026-11-14)

**Topic:** Powers of two and storage units, fast (TOPICS.md episode 049)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 110 words.
**Hook:** "Never do byte math the slow way in an interview. Learn four jumps instead." Scores 81.1 with `tools/ig/hookscore.py`.

Fact check (arithmetic; "about" everywhere because 2^10 = 1,024, not 1,000):
- 2^10 = 1,024 ≈ a thousand (kilobyte); 2^20 ≈ 1.05 million (megabyte); 2^30 ≈ 1.07 billion (gigabyte);
  2^40 ≈ 1.1 trillion (terabyte). Each +10 in the exponent multiplies by 1,024 ≈ 1,000.
- One ASCII character is one byte. A 32-bit int is four bytes (Java's int; the usual C int). A 64-bit number
  (long, timestamp) is eight bytes. The script says "a 32-bit int" and "a 64-bit number" so it holds in any language.
- 1,000,000 users × 1 KB = 10^9 bytes ≈ 1 GB. 10^9 rows × 100 bytes = 10^11 bytes = 100 GB. Common disks hold
  terabytes, so 100 GB fits on one disk.

---

## Line 1

    Never do byte math the slow way in an interview. Learn four jumps instead.

## Line 2

    Two to the ten is about a thousand. That's a kilobyte.

## Line 3

    Every ten more powers of two, multiply by a thousand again: megabyte, gigabyte, terabyte.

## Line 4

    Know your sizes. A character is one byte, a 32-bit int is four, a 64-bit number is eight.

## Line 5

    Now multiply. A million users, one kilobyte each, is about one gigabyte.

## Line 6

    A billion rows of a hundred bytes is a hundred gigabytes. That fits on one disk.

## Line 7

    Thousand, million, billion, trillion. Four jumps, and the math takes seconds.

## Line 8

    Save this for your interview, and follow for part fifty.
