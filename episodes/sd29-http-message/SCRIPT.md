# SCRIPT v1 — sd29-http-message (2026-10-30)

**Topic:** What's inside an HTTP request and response (TOPICS.md episode 029)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Only four parts make up every request your browser sends. Here they are." Scores 81.6 with `tools/ig/hookscore.py`.

Fact check:
- RFC 9110 / 9112: a request is a method, a target (path), header fields and an optional body; a response is a status code, header fields and an optional body.
- Headers named: Host (which site), Accept (formats), Cookie; Cache-Control on the response.
- The body is optional (a GET usually has none); the hook's four parts are the request's building blocks.
- HTTP/2 and HTTP/3 frame these in binary but keep the same parts.

---

## Line 1

    Only four parts make up every request your browser sends. Here they are.

## Line 2

    First, a method and a path: GET, and which page you want.

## Line 3

    Then headers: extra details, like which site it's for, what formats you accept, and your cookies.

## Line 4

    Last, a body, but only when you're sending something, like a form, with POST.

## Line 5

    The response starts with a status code. Two hundred means OK. Four oh four, not found.

## Line 6

    Then its own headers, like how long to cache it, and the body: the page, or some JSON.

## Line 7

    Method, path, headers, body. Status, headers, body. Every HTTP call has this shape.

## Line 8

    Save this for your interview, and follow for part thirty.
