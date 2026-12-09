# SCRIPT v1 — sd72-db-indexes (2026-12-09)

**Topic:** Database indexes: skipping the full table scan (TOPICS.md episode 072)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
- Without a usable index the database does a sequential (full table) scan (PostgreSQL docs, 'Indexes': 'scan the entire table row by row').
- B-tree is the default index type in PostgreSQL and MySQL InnoDB; it keeps keys sorted with pointers to rows.
- B-trees have high fan-out, so even tens of millions of rows sit only a few levels deep (scenario: ten million rows).
- Indexes add overhead to every insert/update/delete and use disk space (PostgreSQL docs: 'indexes also add overhead to the database system as a whole').

---

## Line 1

    Finding one user in ten million rows can mean reading every row. An index fixes that.

## Line 2

    Without one, the database scans the whole table, row by row.

## Line 3

    An index is a sorted copy of a column, pointing to each row.

## Line 4

    Most databases keep it as a B-tree, a wide, shallow tree.

## Line 5

    So even ten million rows are only a few levels deep.

## Line 6

    The cost: every write updates the index too, and it takes space.

## Line 7

    Index the columns you search by, not every column.

## Line 8

    Save this, and follow for part seventy-three.
