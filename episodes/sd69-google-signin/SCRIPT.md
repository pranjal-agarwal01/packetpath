# SCRIPT v1 — sd69-google-signin (2026-12-09)

**Topic:** What happens when you tap "Sign in with Google" (TOPICS.md episode 069)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
OAuth 2.0 authorization code flow (RFC 6749 sections 4.1, 10) and OpenID Connect Core 1.0 (ID Token, sections 2 and 3.1.3.7).
- The app redirects the browser to Google's authorization endpoint with its client_id, redirect_uri and scope (RFC 6749 4.1.1).
- The user authenticates at Google; the client never sees the user's credentials (RFC 6749 section 1.2, the point of the grant).
- Google redirects back with an authorization code, short-lived and single-use (RFC 6749 4.1.2: 'MUST NOT use the authorization code more than once', 10-minute max recommended).
- The client's server sends the code plus its client authentication (client secret) to the token endpoint and gets tokens (4.1.3, 4.1.4).
- OIDC: the ID Token is a JWT signed by the provider, carrying the user's identity (sub, email); the client MUST validate signature, iss, aud and exp (OIDC Core 3.1.3.7).

---

## Line 1

    You tap Sign in with Google, and you're in. Five steps just happened.

## Line 2

    The app sends your browser to Google, saying which app it is.

## Line 3

    You log in on Google's page, so the app never sees your password.

## Line 4

    Google sends you back with a one-time code.

## Line 5

    The app's server trades that code, plus its secret, for tokens.

## Line 6

    Google signs the ID token, which says who you are. The app checks it.

## Line 7

    No password shared. The app just trusts Google's signed answer.

## Line 8

    Save this, and follow for part seventy.
