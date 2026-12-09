# SCRIPT v1 — sd80-acid (2026-12-09)

**Topic:** Transactions and ACID (TOPICS.md episode 080)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
Standard definitions (Haerder and Reuter, 1983; PostgreSQL docs 'Transactions').
- Atomicity: all or nothing; a failure rolls back.
- Consistency: constraints (for example a CHECK balance >= 0) hold after every transaction.
- Isolation: concurrent transactions don't see each other's uncommitted changes (true at Read Committed and above, the default in most databases).
- Durability: once committed, the change survives a crash (write-ahead log).
- '500 rupees' is a scenario.

---

## Line 1

    You send a friend 500 rupees, and the app crashes halfway. Your money is still safe.

## Line 2

    A transaction groups both steps: take from you, add to your friend.

## Line 3

    Atomic: both happen, or neither does. A crash rolls it back.

## Line 4

    Consistent: rules like no negative balance still hold after.

## Line 5

    Isolated: other transactions can't see it half done.

## Line 6

    Durable: once it says done, a crash can't undo it.

## Line 7

    All or nothing, rules kept, unseen, and saved. That's ACID.

## Line 8

    Save this, and follow for part eighty-one.
