# SCRIPT v1 — sd32-email (2026-10-30)

**Topic:** How an email reaches an inbox (TOPICS.md episode 032)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Your email never goes straight to your friend. It crosses at least two servers." Scores 72.1 with `tools/ig/hookscore.py`.

Fact check:
- Simplified. Submission to the sender's provider (RFC 6409, port 587), relay between servers with SMTP (RFC 5321, port 25).
- The sending server looks up the recipient domain's MX records in DNS to find its mail exchanger (RFC 5321 section 5).
- The receiving server runs spam and authentication checks (SPF, DKIM, DMARC: episode 039) before delivery.
- Clients read mail with IMAP (RFC 9051), POP3, or the provider's own API.
- "At least two servers": the sender's outgoing server and the recipient's mail server.

---

## Line 1

    Your email never goes straight to your friend. It crosses at least two servers.

## Line 2

    Your mail app hands it to your provider's outgoing server, using a protocol called SMTP.

## Line 3

    That server asks DNS for the MX record of your friend's domain: the address of its mail server.

## Line 4

    Then it connects to that mail server and relays the message, with SMTP again.

## Line 5

    The receiving server checks it for spam and fakes, then files it in the right mailbox.

## Line 6

    Your friend's app then pulls it from that mailbox, often over IMAP.

## Line 7

    Send, look up, relay, check, fetch. Server to server, never straight to them.

## Line 8

    Save this for your interview, and follow for part thirty-three.
