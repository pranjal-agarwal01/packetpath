# SCRIPT v1 — sd63-data-model (2026-11-14)

**Topic:** Sketch the data model (TOPICS.md episode 063)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Before you draw servers, sketch your data model. Here's how, in four quick steps." Scores 78.7 with `tools/ig/hookscore.py`.

Fact check (standard relational modelling; interview advice, no numbers):
- Entities come from the nouns of the requirements (classic entity-relationship modelling, Chen 1976).
- Each entity becomes a table with a primary key (an ID) and its attributes; keep only the fields the features need.
- One-to-many: the "many" side stores the "one" side's key as a foreign key (photos.user_id).
- Many-to-many needs a join (association) table; for a follow graph that is follows(follower_id, followee_id).
- Design for the access pattern: a profile page reads one user's photos, newest first, so an index on
  (user_id, created_at) serves it. The photo app is an example, simplified.

---

## Line 1

    Before you draw servers, sketch your data model. Here's how, in four quick steps.

## Line 2

    One: find the nouns. For a photo app, that's users, photos, likes and follows.

## Line 3

    Two: each noun becomes a table, with an ID and only the fields you really need.

## Line 4

    Three: draw the links. One user has many photos, so each photo stores its user's ID.

## Line 5

    Many-to-many, like users following users, gets its own table: follower and followee.

## Line 6

    Four: ask how you'll read it. A profile loads photos by user and time, so index those two.

## Line 7

    Nouns, tables, links, reads. Now your servers have something to store.

## Line 8

    Save this for your interview, and follow for part sixty-four.
