# SCRIPT v1 — sd09-consistent-hashing (2026-10-22)

**Topic:** Consistent hashing (TOPICS.md episode 009)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 114 words.
**Hook:** "Add one server, and eighty percent of your cache keys move. Unless you use a ring." Scores 73.0 (written as "Add 1 server, and 80% of your cache keys move. Unless you use a ring.") with `tools/ig/hookscore.py`.

Fact check:
- hash(key) mod N: going from N=4 to N=5, a key stays only when h mod 4 == h mod 5, which holds for 4 of every 20 hash values (h mod 20 in 0..3). So 80% of keys move: "four in five" is exact for uniform hashes.
- Consistent hashing (Karger et al. 1997) maps servers and keys onto the same circle; a key belongs to the first server clockwise.
- Adding a server moves only the keys between it and its predecessor; on average K/N keys move instead of most of them.
- Used by memcached clients (ketama), Amazon's Dynamo paper and Cassandra's token ring. Virtual nodes even out the slices (caption only).

---

## Line 1

    Add one server, and eighty percent of your cache keys move. Unless you use a ring.

## Line 2

    The simple way picks a server with the key's hash, mod the number of servers.

## Line 3

    Go from four servers to five, and four in five keys move. The cache goes cold.

## Line 4

    Consistent hashing puts the servers on a ring instead, and every key on the same ring.

## Line 5

    Each key walks clockwise to the first server it meets. That's its home.

## Line 6

    Add a fifth server, and only the keys in its slice move. The rest stay put.

## Line 7

    Ring, clockwise, small moves. That's how big caches grow without going cold.

## Line 8

    Save this for your interview, and follow for part ten.
