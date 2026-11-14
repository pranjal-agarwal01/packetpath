# SCRIPT v1 — sd53-otp-sms (2026-11-14)

**Topic:** How an OTP SMS reaches your phone (TOPICS.md episode 053)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "Your OTP never comes straight from the app. Usually two other companies touch it first." Scores 73.0 with `tools/ig/hookscore.py`.

Fact check (generic flow, simplified on screen; no company named):
- The app's server can't put a text on a phone network itself: application-to-person (A2P) SMS goes through an SMS
  gateway / aggregator, which hands it to the mobile operator's SMSC (Short Message Service Centre). Large senders can
  connect to an operator directly, hence "usually two other companies" (gateway + carrier).
- Gateways and SMSCs usually talk SMPP (Short Message Peer-to-Peer, spec v3.4): the gateway is the ESME, it binds over
  a TCP session and submits messages (submit_sm). The SMSC stores the message and forwards it, retrying until it is
  delivered or its validity period runs out (store and forward). Sources: SMPP v3.4 specification
  (world-text.com/docs/SMPPV3.4.pdf); SparkPost Momentum SMPP/ESME overview.
- Server side, the usual practice: a random code (often six digits), kept as a hash with a short expiry, compared on
  entry and deleted after use so it works once. "Often" and "usually" keep it from claiming one company's exact setup.

---

## Line 1

    Your OTP never comes straight from the app. Usually two other companies touch it first.

## Line 2

    First, the server makes a random code, saves a hash of it, and starts a short timer.

## Line 3

    It sends the text to an SMS gateway, a company that connects apps to phone networks.

## Line 4

    The gateway hands it to your carrier's message center, usually over a protocol called SMPP.

## Line 5

    The message center finds your phone and delivers it. If your phone is off, it holds the text and retries.

## Line 6

    You type the code. The server checks the hash and the timer, then deletes it, so it works once.

## Line 7

    Code, gateway, carrier, phone, check. Two companies you never see.

## Line 8

    Save this for your interview, and follow for part fifty-four.
