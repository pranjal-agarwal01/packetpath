# SCRIPT v1 — sd10-whatsapp (2026-10-22)

**Topic:** How WhatsApp delivers a message (simplified) (TOPICS.md episode 010)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 111 words.
**Hook:** "Your WhatsApp message never goes straight to your friend. Here's the route instead." Scores 78.6 with `tools/ig/hookscore.py`.

Fact check:
- Simplified, from public sources only: WhatsApp's privacy policy and help center, and the WhatsApp encryption overview (Signal protocol).
- Personal messages are end-to-end encrypted; WhatsApp says it cannot read them.
- Help center: one grey check = sent; two grey checks = delivered to the recipient's phone (or linked devices); two blue checks = read. Read receipts can be turned off (caption).
- Privacy policy: undelivered messages are kept encrypted on WhatsApp's servers for up to 30 days while delivery is retried; once delivered, they are deleted from the servers.
- Apps hold a connection to the servers while running; phones in the background are woken by push notifications. "Keeps open" is the simplified picture.

---

## Line 1

    Your WhatsApp message never goes straight to your friend. Here's the route instead.

## Line 2

    First, your phone encrypts it, so only your friend's phone can read it. Not even WhatsApp can.

## Line 3

    It goes up the connection your app keeps open to WhatsApp's servers. One grey tick: sent.

## Line 4

    Is your friend's phone offline? The server holds the encrypted message and waits.

## Line 5

    When their phone reconnects, the server passes it down. Two grey ticks: delivered.

## Line 6

    They open the chat, their phone sends a read receipt back, and the ticks turn blue.

## Line 7

    Encrypt, send, hold, deliver. And once it's delivered, the server deletes its copy.

## Line 8

    Save this for your interview, and follow for part eleven.
