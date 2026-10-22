# SCRIPT v1 — sd07-sharding-replication (2026-10-22)

**Topic:** Sharding vs replication (TOPICS.md episode 007)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 115 words.
**Hook:** "Your database can't keep up. Two fixes, and you'll probably need both." Scores 79.4 with `tools/ig/hookscore.py`.

Fact check:
- Replication keeps the same data on several nodes, for availability (failover) and to spread reads.
- In the common single-leader setup every write goes to the primary (leader) and is copied to the replicas, so replication alone does not spread writes. Multi-leader setups exist, hence "usually".
- Sharding (horizontal partitioning) splits rows across nodes by a key; A-M / N-Z is a range-partitioning example, labelled as one.
- Large systems commonly combine them: each shard is itself replicated (MongoDB sharded clusters of replica sets, Cassandra/DynamoDB partitions with replicas).
- Failover is "another takes over": replicas can be promoted; no claim that it is instant or automatic everywhere.

---

## Line 1

    Your database can't keep up. Two fixes, and you'll probably need both.

## Line 2

    Fix one is replication: copy the same data onto several machines.

## Line 3

    Reads spread across the copies, and if one machine dies, another takes over.

## Line 4

    But every copy still holds everything, and writes usually still land on one primary.

## Line 5

    Fix two is sharding: split the data instead. Users A to M on one machine, N to Z on another.

## Line 6

    Now each machine holds less, and writes spread out too. Big systems do both: split the data, then copy each piece.

## Line 7

    Copy for reads and safety. Split for size and writes. Usually, you need both.

## Line 8

    Save this for your interview, and follow for part eight.
