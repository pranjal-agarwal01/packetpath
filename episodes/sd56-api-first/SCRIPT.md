# SCRIPT v1 — sd56-api-first (2026-11-14)

**Topic:** Design the API first (TOPICS.md episode 056)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Stop drawing boxes first. Design the API before the database in your interview." Scores 84.2 with `tools/ig/hookscore.py`.

Fact check (interview method, no outside numbers):
- Common interview structure (Episode 14, Alex Xu's "System Design Interview" step 2, many interview guides): after clarifying requirements, define the API (endpoints, inputs, outputs) before the high-level design and data model.
- The photo-app calls on screen (POST /photos, GET /feed, POST /likes) are made-up examples; "cursor" pagination returning a page plus a next cursor is a standard API pattern.
- "What if a like is sent twice?" points at idempotency (a like is naturally idempotent per user and post; an upload can use an idempotency key). Stated as a question, not a claim.

---

## Line 1

    Stop drawing boxes first. Design the API before the database in your interview.

## Line 2

    Right after requirements, write the API. It's the contract: what clients can ask for, and what they get back.

## Line 3

    Take a photo app. List the core calls: post a photo, get a user's feed, like a post.

## Line 4

    For each call, say what goes in and what comes out. The feed takes a user and a cursor, and returns a page of posts.

## Line 5

    Now hidden questions surface: how do you page through results, and what if a like is sent twice?

## Line 6

    The calls also tell you what data to store, and which reads must be fast. The boxes follow from them.

## Line 7

    Calls, inputs, outputs, edge cases. Design the API, then draw the boxes.

## Line 8

    Save this for your interview, and follow for part fifty-seven.
