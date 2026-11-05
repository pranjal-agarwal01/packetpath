# SCRIPT v1 — sd39-spf-dkim-dmarc (2026-11-05)

**Topic:** How spam filters decide: SPF, DKIM and DMARC (TOPICS.md episode 039)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 113 words.
**Hook:** "Your inbox doesn't trust the From line. It checks three DNS records first." Scores 81.6 with `tools/ig/hookscore.py`.

Fact check:
- SPF, RFC 7208: a domain publishes a TXT record listing the hosts allowed to send mail for it. The receiver checks the connecting server's IP against the record of the envelope sender (MAIL FROM) domain.
- DKIM, RFC 6376: the sending domain signs selected headers and the body with a private key (the DKIM-Signature header); the public key is published in DNS at selector._domainkey.domain. A valid signature shows the signing domain (d=) took responsibility and the signed parts weren't altered in transit.
- DMARC, RFC 7489: a TXT record at _dmarc.domain. A message passes if SPF or DKIM passes for a domain aligned with the visible From domain; otherwise the receiver applies the domain's policy: none, quarantine (usually the spam folder) or reject.
- "Your inbox" means the receiving mail server; Gmail, Outlook and Yahoo check all three on incoming mail. Simplified: real spam filters also weigh content and sender reputation.
- The bank is an example.

---

## Line 1

    Your inbox doesn't trust the From line. It checks three DNS records first.

## Line 2

    First, SPF: your bank lists in DNS which servers may send its mail.

## Line 3

    The receiving server checks the message came from one of those servers.

## Line 4

    Second, DKIM: the bank's server signs each email, and the key to check it is in DNS.

## Line 5

    A valid signature means the bank's domain signed it, and nobody changed it on the way.

## Line 6

    Third, DMARC checks the From domain matches. If not, the bank's rule says spam folder, or reject.

## Line 7

    Right server, real signature, matching From line. That's how a fake bank email gets caught.

## Line 8

    Save this for your interview, and follow for part forty.
