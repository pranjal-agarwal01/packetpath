# SCRIPT v1 — sd65-sym-asym (2026-11-14)

**Topic:** Symmetric vs asymmetric encryption (TOPICS.md episode 065)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 110 words.
**Hook:** "Never send a shared key in the open. HTTPS uses two kinds of encryption." Scores 74.5 with `tools/ig/hookscore.py`.

Fact check:
- Symmetric encryption (e.g. AES) uses one secret key to encrypt and decrypt, and is fast; TLS uses it for the
  application data ("record protection").
- The key distribution problem: both sides need the same secret, and sending it in the clear lets anyone who sees it
  read everything.
- Asymmetric (public-key) cryptography uses a key pair: data encrypted with the public key can only be decrypted with
  the matching private key (e.g. RSA). It is much slower than symmetric ciphers, so it is not used for bulk data.
- TLS 1.3 (RFC 8446) uses public-key cryptography (ECDHE key exchange and certificate signatures) to agree on shared
  secrets, then symmetric AEAD ciphers for the data. The script says "asymmetric math to agree on a shared key", which
  covers key exchange without claiming the key is encrypted and sent. Episode 36 covered the handshake.

---

## Line 1

    Never send a shared key in the open. HTTPS uses two kinds of encryption.

## Line 2

    Symmetric means one key locks and unlocks. It's fast, so it handles the bulk of your data.

## Line 3

    Here's the problem: both sides need that same key, and anyone who sees it in transit can read everything.

## Line 4

    Asymmetric means a key pair. Anyone can lock with the public key. Only the private key unlocks.

## Line 5

    That solves sharing, but it's much slower, so it doesn't carry the bulk data.

## Line 6

    So HTTPS uses both: asymmetric math to agree on a shared key, then symmetric for everything after.

## Line 7

    One key is fast. A key pair is safe to share. HTTPS uses both.

## Line 8

    Save this for your interview, and follow for part sixty-six.
