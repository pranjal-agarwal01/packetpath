# SCRIPT v1 — sd51-sessions-jwt (2026-11-14)

**Topic:** Sessions vs JWTs (TOPICS.md episode 051)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py ("JWT" voiced from "J.W.T." via say.json; line 7 re-recorded as "A JWT skips" after the first take dropped the plural "JWTs")
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 115 words.
**Hook:** "Sessions or JWTs? Pick wrong, and your stolen token works until it expires." Scores 78.6 with `tools/ig/hookscore.py`.

Fact check:
- Server-side sessions (OWASP Session Management Cheat Sheet): the session data stays on the server; the cookie carries
  only a random session ID; each request looks the ID up; invalidating the session server-side logs the user out at
  once (Episode 43 covers the flow).
- JWT, RFC 7519: a compact token whose claims (e.g. `sub` = user ID, `exp` = expiration time) are a JSON object,
  signed (JWS, RFC 7515) with an HMAC secret or a private key. The receiver validates the signature and `exp`; no
  session store is needed, so any server holding the key (or the public key) can verify it.
- Revocation: a JWT is accepted until `exp` unless the system adds extra state (a denylist), which brings a lookup
  back. Hence the common advice to keep access tokens short-lived (OWASP JSON Web Token Cheat Sheet, "Token
  revocation"). "Pick wrong, and your stolen token works until it expires" is the default JWT behaviour.
- Signed, not encrypted: a JWS payload is only base64url-encoded, so anyone holding the token can read the claims
  (RFC 7519 §12 Privacy Considerations; encryption needs JWE, RFC 7516).

---

## Line 1

    Sessions or JWTs? Pick wrong, and your stolen token works until it expires.

## Line 2

    With a session, the server keeps your login. Your cookie holds only a random ID.

## Line 3

    On every request, the server looks that ID up. Delete it, and you're logged out instantly.

## Line 4

    A JWT carries the data itself: your user ID and an expiry time, signed by the server.

## Line 5

    The server just checks the signature. No lookup, so any server with the key can verify it.

## Line 6

    But it stays valid until it expires, so keep it short. And it's signed, not encrypted.

## Line 7

    Sessions revoke easily. A JWT skips the lookup. Pick what you need.

## Line 8

    Save this for your interview, and follow for part fifty-two.
