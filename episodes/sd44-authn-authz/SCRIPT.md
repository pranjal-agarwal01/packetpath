# SCRIPT v1 — sd44-authn-authz (2026-11-14)

**Topic:** Authentication vs authorization (TOPICS.md episode 044)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 110 words.
**Hook:** "Logged in doesn't mean allowed. Your app needs both checks: authentication and authorization." Scores 78.6 with `tools/ig/hookscore.py`.

Fact check:
- Authentication verifies identity (who you are): something you know (password), have (a one-time code), or a passkey. After a successful login the server issues a session cookie or a token that identifies you on later requests.
- Authorization decides what an authenticated identity may do with a resource, and is checked per request/per resource (OWASP Authorization Cheat Sheet: "validate permissions on every request").
- HTTP status codes (RFC 9110): 401 Unauthorized means the request lacks valid authentication credentials (despite the name, it is about authentication); 403 Forbidden means the server understood who you are (or doesn't need to) and refuses: you lack permission. The script's "delete someone else's post" example is a classic 403.

---

## Line 1

    Logged in doesn't mean allowed. Your app needs both checks: authentication and authorization.

## Line 2

    Authentication asks one thing: who are you? You prove it with a password, a code, or a passkey.

## Line 3

    The server checks that proof, then gives you a session or a token that says it's you.

## Line 4

    Authorization asks the next thing: what are you allowed to do? It's checked on every request.

## Line 5

    Logged in, but trying to delete someone else's post? You're known, not allowed. That's a four oh three.

## Line 6

    No valid login at all is a four oh one, even though it's confusingly named Unauthorized.

## Line 7

    Authentication proves who you are. Authorization decides what you can do. Always check both.

## Line 8

    Save this for your interview, and follow for part forty-five.
