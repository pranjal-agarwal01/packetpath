# SCRIPT v1 — sd58-hash-vs-encrypt (2026-11-14)

**Topic:** Hashing vs encryption (TOPICS.md episode 058)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 114 words.
**Hook:** "Never encrypt passwords. Hash them. Here's the one difference that matters." Scores 81.8 with `tools/ig/hookscore.py`.

Fact check (concept):
- Encryption is reversible with the key (symmetric or asymmetric); hashing is a one-way function with no key, giving a
  fixed-length output (e.g. SHA-256: 256 bits) whatever the input size.
- Deterministic: the same input always gives the same hash; the avalanche effect makes a one-character change give an
  unrelated-looking hash.
- Passwords: store a salted, deliberately slow hash (OWASP Password Storage Cheat Sheet: Argon2id, scrypt, bcrypt,
  PBKDF2), never reversible encryption, so a database leak doesn't hand out the passwords.

---

## Line 1

    Never encrypt passwords. Hash them. Here's the one difference that matters.

## Line 2

    Encryption locks data with a key. With the key, you can turn it back into the original.

## Line 3

    Hashing turns data into a fixed-length fingerprint. There's no key, and no way back.

## Line 4

    Same input, same hash. Change one letter, and the hash looks completely different.

## Line 5

    So use encryption when you need the data back, like messages or files you'll open later.

## Line 6

    Use hashing when you only need to check, like passwords, with a slow hash such as bcrypt and a salt.

## Line 7

    Encryption gives it back. Hashing only checks. That's why you never encrypt passwords.

## Line 8

    Save this for your interview, and follow for part fifty-nine.
