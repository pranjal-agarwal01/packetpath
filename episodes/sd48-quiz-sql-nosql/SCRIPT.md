# SCRIPT v1 — sd48-quiz-sql-nosql (2026-11-14)

**Topic:** Quiz: SQL or NoSQL? Five apps, you pick (TOPICS.md episode 048)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 110 words.
**Hook:** "Quiz: SQL or NoSQL? Five apps, and you pick before I do." Scores 80.8 with `tools/ig/hookscore.py`.

Fact check:
- Bank transfer: debit and credit must commit together (an ACID transaction); relational databases are the standard home for ledgers. "SQL" is the common interview answer; the caption notes some NoSQL stores now offer transactions too.
- Store orders: customers, orders, products and payments are related tables joined by keys: "usually SQL".
- Shopping cart: Amazon's paper "Dynamo: Amazon's Highly Available Key-value Store" (SOSP 2007) uses the shopping cart as its running example ("customers should be able to view and add items to their shopping cart even if disks are failing"); the cart is read and written by one key. Script: "Amazon's Dynamo paper is built around exactly that."
- Chat messages: Discord engineering blog, "How Discord Stores Billions of Messages" (2017): messages moved to Cassandra, partitioned by channel (channel_id plus a time bucket). In 2023 they moved to ScyllaDB (Cassandra-compatible), so the script says "stored" in the past tense.
- Product catalog with varying fields per item: the textbook document-store case (e.g. MongoDB); relational databases can do it with JSON columns, hence "often NoSQL".

---

## Line 1

    Quiz: SQL or NoSQL? Five apps, and you pick before I do.

## Line 2

    One: a bank transfer. Money leaves one account and lands in another, together or not at all. SQL.

## Line 3

    Two: an online store's orders, joining customers, products and payments. Lots of relations. Usually SQL.

## Line 4

    Three: a shopping cart, read and written by one key. Amazon's Dynamo paper is built around exactly that. NoSQL.

## Line 5

    Four: billions of chat messages, fetched by channel. Discord stored theirs in Cassandra. NoSQL.

## Line 6

    Five: a product catalog where every item has different fields. A document store fits. Often NoSQL.

## Line 7

    Joins and transactions? SQL. Huge scale and simple lookups by key? NoSQL. How many did you get right?

## Line 8

    Save this for your interview, and follow for part forty-nine.
