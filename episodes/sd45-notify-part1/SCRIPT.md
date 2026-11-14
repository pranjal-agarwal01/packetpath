# SCRIPT v1 — sd45-notify-part1 (2026-11-14)

**Topic:** Design a notification system, part 1: one API, many channels (TOPICS.md episode 045)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Don't build three notification systems for push, SMS and email. Build one." Scores 81.8 with `tools/ig/hookscore.py`.

Fact check (a common textbook design, simplified; no numbers):
- Push goes through the platform services: Apple Push Notification service (APNs) for iOS and Firebase Cloud
  Messaging (FCM, Google) for Android. SMS goes through an SMS gateway/provider; email through an email service
  (SMTP relay or a provider's API).
- One queue per channel isolates channels: a slow consumer only backs up its own queue (standard queue behaviour,
  Episode 08).
- Validating and persisting the request before enqueueing is the usual pattern so nothing is lost if a worker dies.
- Part 2 (Episode 52) covers retries, dedupe and preferences.

---

## Line 1

    Don't build three notification systems for push, SMS and email. Build one.

## Line 2

    Every service calls one notification API with who, what, and which channels.

## Line 3

    The API checks the request, saves it, and drops one job per channel onto a queue.

## Line 4

    Each channel gets its own queue and its own workers: push, SMS, email.

## Line 5

    Each worker calls its provider: Apple or Google for push, an SMS gateway, an email service.

## Line 6

    If SMS gets slow, only the SMS queue backs up. Push and email keep flowing.

## Line 7

    One API, one queue per channel, one worker per provider. Build one, not three.

## Line 8

    Save this for your interview, and follow for part forty-six.
