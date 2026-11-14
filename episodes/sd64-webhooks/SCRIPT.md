# SCRIPT v1 — sd64-webhooks (2026-11-14)

**Topic:** Webhooks: don't call us, we'll call you (TOPICS.md episode 064)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Don't call us, we'll call you. That's a webhook, and it stops polling." Scores 78.6 with `tools/ig/hookscore.py`.

Fact check. Example provider: Stripe's webhook docs (docs.stripe.com/webhooks); GitHub webhooks work the same way.
- Polling = asking repeatedly; most answers are "nothing new" (general concept, no number claimed).
- "After you register a webhook endpoint, Stripe pushes real-time data to it when events happen"; "Stripe uses HTTPS to send webhook events to your app as a JSON payload"; the handler "accept[s] webhook requests with a POST method".
- "Stripe signs every webhook event by including a signature in the Stripe-Signature header"; verify it (HMAC SHA-256) before acting.
- "Quickly returns a successful status code (2xx) before any complex logic that might cause a timeout. For example, you must return a 200 response before ..."
- "Stripe attempts to deliver events to your destination for up to three days with an exponential backoff in live mode."
- "Webhook endpoints might occasionally receive the same event more than once. You can guard against duplicated event receipts by logging the event IDs you've processed."

---

## Line 1

    Don't call us, we'll call you. That's a webhook, and it stops polling.

## Line 2

    Without one, your app keeps asking a payment provider: is it done yet? Most answers are no.

## Line 3

    With a webhook, you register one URL of yours with the provider, just once.

## Line 4

    When something happens, like a payment succeeding, the provider sends a POST to that URL with the details.

## Line 5

    Your endpoint checks the signature, so it knows the call is real, and replies 200 quickly.

## Line 6

    No reply? The provider retries later, so the same event can arrive twice. Process each event ID once.

## Line 7

    Polling keeps asking. A webhook calls you when it happens. Don't call us, we'll call you.

## Line 8

    Save this for your interview, and follow for part sixty-five.
