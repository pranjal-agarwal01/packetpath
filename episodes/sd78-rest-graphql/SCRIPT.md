# SCRIPT v1 — sd78-rest-graphql (2026-12-09)

**Topic:** REST vs GraphQL (TOPICS.md episode 078)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
- REST: one URL per resource, each endpoint returns a server-defined shape (over- and under-fetching).
- GraphQL: a single endpoint; the client's query names exactly the fields it needs, and the response mirrors the query (graphql.org, 'Introduction' and 'Serving over HTTP').
- Costs: HTTP caching by URL doesn't apply to POSTed queries; expensive queries need depth/cost limits (graphql.org, 'Caching', 'Security').
- 'Five places, five calls' is a scenario.

---

## Line 1

    Your app's home screen needs data from five places. REST makes five calls. GraphQL makes one.

## Line 2

    REST gives each resource its own URL: users, posts, comments.

## Line 3

    Each returns a fixed shape: often too much, or too little.

## Line 4

    GraphQL has one endpoint. You ask for exactly the fields you want.

## Line 5

    The server returns that shape, nothing extra, in one round trip.

## Line 6

    The cost: caching gets harder, and one heavy query can hurt.

## Line 7

    REST is simple. GraphQL is precise.

## Line 8

    Save this, and follow for part seventy-nine.
