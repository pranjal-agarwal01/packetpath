# SCRIPT v1 — sd30-get-post (2026-10-30)

**Topic:** GET vs POST, and why GET should never change data (TOPICS.md episode 030)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 110 words.
**Hook:** "A delete link that uses GET can let Google's crawler wipe your data." Scores 78.6 with `tools/ig/hookscore.py`.

Fact check:
- RFC 9110 9.2.1-9.2.2: GET is safe (read-only semantics) and idempotent; POST is neither.
- Clients may retry idempotent requests automatically; crawlers and prefetchers follow links with GET.
- Known cases: a crawler following unauthenticated GET delete links on a CMS (the "Spider of Doom"); Google Web Accelerator's link prefetching (2005) deleting data in apps that used GET links. Hence "can".
- GET parameters go in the URL, which appears in server logs and browser history.

---

## Line 1

    A delete link that uses GET can let Google's crawler wipe your data.

## Line 2

    GET asks for something. It's meant to be safe: it reads, and changes nothing.

## Line 3

    POST sends something for the server to act on: a form, a payment, a new comment.

## Line 4

    Because GET is safe, browsers, caches and crawlers send it freely, even repeating it.

## Line 5

    So a delete button built as a GET link? Any crawler that finds it can press it.

## Line 6

    GET also puts its data in the URL, which lands in logs and history.

## Line 7

    GET reads, POST changes. Never let a plain link change your data.

## Line 8

    Save this for your interview, and follow for part thirty-one.
