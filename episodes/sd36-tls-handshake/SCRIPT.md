# SCRIPT v1 — sd36-tls-handshake (2026-11-05)

**Topic:** The TLS handshake: how two strangers agree on a secret (TOPICS.md episode 036)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 114 words.
**Hook:** "Your HTTPS key never crosses the internet. Not once. Here's how both sides get it." Scores 73.0 with `tools/ig/hookscore.py`.

Fact check:
- RFC 8446 (TLS 1.3): the ClientHello carries the cipher suites and a key_share (an ephemeral (EC)DHE public key, such as X25519); the ServerHello carries the chosen suite and the server's own key_share.
- Each side combines its own private key with the other's public share ((EC)DHE) and gets the same shared secret. The secret itself is never sent, so someone who sees both shares still can't compute it.
- The server then sends Certificate and CertificateVerify (a signature proving it holds the certificate's private key). The client checks the chain against the certificate authorities its device trusts, and the hostname.
- Handshake and traffic keys are derived from the shared secret (HKDF). A full TLS 1.3 handshake takes one round trip (1-RTT); shown on screen as TLS 1.3.
- "Never crosses the internet" holds for (EC)DHE key exchange: all of TLS 1.3, and the ECDHE suites of TLS 1.2. The old RSA key exchange, removed in TLS 1.3, sent an encrypted pre-master secret.

---

## Line 1

    Your HTTPS key never crosses the internet. Not once. Here's how both sides get it.

## Line 2

    First, your browser says hello: the ciphers it supports, and a public key share.

## Line 3

    The server picks a cipher and answers with its own public key share.

## Line 4

    Each side mixes the other's share with its own private key. Both get the same secret.

## Line 5

    Then the server proves who it is, with a certificate signed by an authority your device trusts.

## Line 6

    That secret becomes the keys, and everything after is encrypted, in just one round trip.

## Line 7

    Hello, shares, secret, proof, encrypt. The key is made on both ends, never sent.

## Line 8

    Save this for your interview, and follow for part thirty-seven.
