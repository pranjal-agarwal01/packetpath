# SCRIPT v1 — sd73-forgot-password (2026-12-09)

**Topic:** What happens when you click "Forgot password" (TOPICS.md episode 073)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
OWASP Forgot Password Cheat Sheet.
- 'Return a consistent message for both existent and non-existent accounts' (no user enumeration).
- Tokens: 'randomly generated using a cryptographically safe algorithm', 'sufficiently long to protect against brute-force attacks'.
- The token is sent to the user in a URL by email.
- Tokens are 'single use and expire after an appropriate period'.
- After the reset, 'send the user an email informing them that their password has been reset'.

---

## Line 1

    You click Forgot password, and a link lands in your inbox. Five rules keep it safe.

## Line 2

    First, the site gives the same reply whether or not your account exists.

## Line 3

    It creates a long random token that nobody can guess.

## Line 4

    It emails you a link that carries that token.

## Line 5

    The token works once, and expires after a short time.

## Line 6

    After the reset, it emails you that your password changed.

## Line 7

    Same reply, random token, one use. That's a safe reset.

## Line 8

    Save this, and follow for part seventy-four.
