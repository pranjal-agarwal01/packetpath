# SCRIPT v1 — sd15-dns (2026-10-22)

**Topic:** How DNS finds an address: resolver, root, TLD, authoritative (TOPICS.md episode 015)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 108 words.
**Hook:** "Your laptop doesn't know where google.com lives. Four servers find it." Scores 79.4 with `tools/ig/hookscore.py`.

Fact check:
- A stub resolver on the device asks a recursive resolver (ISP's by default, or a public one such as 1.1.1.1 / 8.8.8.8: "usually").
- On a cache miss the recursive resolver queries a root server, which refers it to the .com TLD servers, which refer it to google.com's authoritative name servers (ns1.google.com etc.), which return the A/AAAA record.
- Four servers on a cold lookup: resolver, root, TLD, authoritative. Answers are cached for their TTL.
- Root servers answer with referrals; they don't know google.com's address.

---

## Line 1

    Your laptop doesn't know where google.com lives. Four servers find it.

## Line 2

    First, your laptop asks a resolver, usually run by your internet provider.

## Line 3

    If the resolver hasn't cached it, it starts at a root server: who handles dot com?

## Line 4

    The root points it to the dot com servers, the top-level domain.

## Line 5

    Those point to Google's own name servers, the authoritative ones. They hold the real address.

## Line 6

    The resolver hands the IP address back to your laptop and caches it, so next time it skips the trip.

## Line 7

    Resolver, root, top-level, authoritative. Nobody knows everything; each one knows who's next.

## Line 8

    Save this for your interview, and follow for part sixteen.
