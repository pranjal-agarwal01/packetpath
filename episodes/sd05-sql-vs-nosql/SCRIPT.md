# SCRIPT v1 — sd05-sql-vs-nosql (2026-10-12)

**Topic:** SQL vs NoSQL (TOPICS.md episode 005)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 50s, 108 words.
**Hook:** "Stop picking SQL or NoSQL by habit. Here's the actual rule." Scores 80 with `/ig-reel hookscore.py`.

Fact check:
- SQL (relational) databases store rows in tables with a fixed schema and relate tables with joins (PostgreSQL, MySQL).
- Document databases (a common NoSQL type, e.g. MongoDB) store records whose fields can vary from one to the next.
- Many NoSQL databases are designed to scale horizontally across many machines (Cassandra, DynamoDB, MongoDB sharding).
- The rule of thumb (SQL for money/orders that need strict transactions, NoSQL for huge scale with a changing shape) is a heuristic,
  said as one. Many SQL databases scale too and many NoSQL ones support transactions, so the script never says otherwise.

---

## Line 1

    Stop picking SQL or NoSQL by habit. Here's the actual rule.

## Line 2

    SQL stores data in tables, rows and columns, with a fixed shape.

## Line 3

    Tables link to each other, so one query can join users to their orders.

## Line 4

    NoSQL is looser. A document can hold whatever fields it needs, and the shape can change.

## Line 5

    And many NoSQL databases are built to spread across lots of machines.

## Line 6

    So money and orders, where every row must add up? SQL. Huge scale with a shape that keeps changing? NoSQL.

## Line 7

    Tables and joins, or flexible documents and scale. Say why, not just which.

## Line 8

    Save this for your interview, and follow for part six.
