# SCRIPT v1 — sd43-cookies-sessions (2026-11-14)

**Topic:** Cookies and sessions: how a site remembers you (TOPICS.md episode 043)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 114 words.
**Hook:** "Without one cookie, you'd log in on every single page. Here's how sessions work." Scores 75.7 with `tools/ig/hookscore.py`.

Fact check:
- HTTP is stateless: RFC 9110 §3.3 ("HTTP is defined as a stateless protocol, meaning that each request message's
  semantics can be understood in isolation"). Cookies add state on top: RFC 6265, "HTTP State Management Mechanism".
- RFC 6265 §3: the server sends `Set-Cookie` in a response; the user agent stores it and returns it in the `Cookie`
  header of later requests to that site (subject to Domain/Path/expiry). The browser does this automatically.
- Server-side session (simplified, the common pattern; OWASP Session Management Cheat Sheet): on login the server
  makes a random, unguessable session ID, keeps the session data (who you are) on the server keyed by that ID, and
  puts only the ID in the cookie. Each request: look up the ID. Logout: invalidate (delete) the session server-side.
- "Without one cookie, you'd log in on every single page": without the session cookie (or some other token sent on
  every request) the server can't link one request to the next, so every protected page would need credentials.

---

## Line 1

    Without one cookie, you'd log in on every single page. Here's how sessions work.

## Line 2

    HTTP is stateless. Each request arrives alone, with no memory of the last one.

## Line 3

    When you log in, the server creates a session: a random ID, with your account stored next to it.

## Line 4

    It sends that ID back in a Set-Cookie header, and your browser saves it.

## Line 5

    On every later request to that site, the browser sends the cookie back automatically.

## Line 6

    The server looks up the ID and finds you. Log out, and it deletes the session.

## Line 7

    Stateless requests, one cookie, one session lookup. That's how a site remembers you.

## Line 8

    Save this for your interview, and follow for part forty-four.
