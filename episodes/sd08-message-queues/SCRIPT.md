# SCRIPT v1 — sd08-message-queues (2026-10-22)

**Topic:** Message queues: why apps don't wait (TOPICS.md episode 008)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 110 words.
**Hook:** "Your app replies before the work is even done. Here's the trick." Scores 76.4 with `tools/ig/hookscore.py`.

Fact check:
- Asynchronous processing: the request handler enqueues a message and responds; background consumers do the slow work later.
- Queues buffer load spikes: messages wait until consumers are free (load levelling).
- Acknowledgement: a message is deleted only after the consumer acks it (RabbitMQ acks, SQS delete after processing / visibility timeout), so a crashed worker's message is redelivered. This is at-least-once delivery, so jobs should be safe to run twice (said in the caption).
- Producers and consumers are decoupled and scale independently.
- "A thousand orders at once" is a scenario, not a measurement.

---

## Line 1

    Your app replies before the work is even done. Here's the trick.

## Line 2

    You tap Order. The app drops a ticket on a queue and replies right away.

## Line 3

    Workers take tickets off the queue one by one: send the email, update the stock.

## Line 4

    A thousand orders at once? They wait in line. The workers keep their pace.

## Line 5

    A worker crashes mid-job? The ticket isn't removed until the job's done, so another worker retries it.

## Line 6

    And the app never calls the workers directly, so each side scales on its own.

## Line 7

    Ticket, worker, retry. Your app replies first, and the work catches up.

## Line 8

    Save this for your interview, and follow for part nine.
