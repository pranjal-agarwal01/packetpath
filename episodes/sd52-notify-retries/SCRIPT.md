# SCRIPT v1 — sd52-notify-retries (2026-11-14)

**Topic:** Design a notification system, part 2: retries, dedupe, preferences (TOPICS.md episode 052)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Don't let a retry send your users the same alert twice. Here's the fix." Scores 78.7 with `tools/ig/hookscore.py`.

Fact check (a generic design, labelled SIMPLIFIED on screen; no product named):
- Push, SMS and email providers return transient errors and throttle; the standard answer is retry with exponential backoff (and jitter), as the providers themselves recommend (e.g. Firebase Cloud Messaging and Amazon SES guidance on retrying with exponential backoff).
- A dead-letter queue holds messages that keep failing after a set number of attempts, so they stop being retried in the main queue and don't hold up other messages (Amazon SQS dead-letter queues, maxReceiveCount).
- Queues and retries are at-least-once, so the same message can be delivered twice; an idempotency key (a notification ID checked against a store of sent IDs) lets the worker skip duplicates. Simplified: a crash between "sent" and "recorded" can still slip one through, which is why the screen says SIMPLIFIED.
- User preferences (opt-in per channel, quiet hours) and per-user caps with digests are standard parts of the design (e.g. Alex Xu, System Design Interview, "Design a notification system": notification settings and rate limiting).

---

## Line 1

    Don't let a retry send your users the same alert twice. Here's the fix.

## Line 2

    Part two of our notification system. Providers fail, so a failed send is retried later, waiting longer each time.

## Line 3

    After a few tries, it moves to a dead-letter queue, so one bad message never blocks the rest.

## Line 4

    But a retry can double-send. So each notification gets an ID, and the worker skips any ID it already sent.

## Line 5

    Before sending, it checks the user's preferences: which channels they allow, and their quiet hours.

## Line 6

    And it caps messages per user, bundling a burst of events into one digest instead of fifty pings.

## Line 7

    Retry with backoff, dedupe by ID, respect preferences. Send once, not twice.

## Line 8

    Save this for your interview, and follow for part fifty-three.
