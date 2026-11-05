# SCRIPT v1 — sd38-leaderboard (2026-11-05)

**Topic:** Design a leaderboard (TOPICS.md episode 038)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 113 words.
**Hook:** "Never rank a million players by counting rows. Use this instead." Scores 92.6 with `tools/ig/hookscore.py`.

Fact check:
- In SQL, ORDER BY score DESC LIMIT 10 on an indexed score column is fast. A player's rank needs COUNT(*) WHERE score > theirs, which walks every index entry above them (common B-tree indexes don't keep counts), so the cost grows with the rank and the player count.
- Redis sorted sets (redis.io docs): members kept ordered by score, implemented with a skip list plus a hash table. ZADD/ZINCRBY and ZRANK/ZREVRANK are O(log N); ZRANGE for the top ten is O(log N + M). One command each.
- Redis keeps the set in memory. Its persistence (RDB snapshots, AOF) can still lose recent writes, so the database stays the source of truth and the set can be rebuilt from it.
- "A million players" is a scenario.

---

## Line 1

    Never rank a million players by counting rows. Use this instead.

## Line 2

    First idea: a database table of scores. With an index on score, the top ten is quick.

## Line 3

    But "what's my rank?" means counting everyone above you, on every single request.

## Line 4

    Instead, keep a sorted set in Redis. It holds every player in score order, in memory.

## Line 5

    Adding points, the top ten, and any player's rank are each one fast command.

## Line 6

    Still write scores to a database, so you can rebuild the set if Redis loses it.

## Line 7

    A sorted set for ranks, a database for safety. No counting rows, even at a million.

## Line 8

    Save this for your interview, and follow for part thirty-nine.
