# SCRIPT v1 — sd67-aadhaar-otp (2026-11-14)

**Topic:** How Aadhaar OTP verification works (TOPICS.md episode 067)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py ("UIDAI" and "OTP" voiced letter by letter via say.json)
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 116 words.
**Hook:** "The app never checks your Aadhaar OTP. UIDAI checks it, in five steps." Scores 81.6 (scored as "5 steps"; reworded from "UIDAI does" after the voice garbled that take) with `tools/ig/hookscore.py`.

Fact check (simplified; UIDAI's own documents):
- UIDAI, "Aadhaar OTP Request API 2.5" (uidai.gov.in/images/resource/aadhaar_otp_request_api_2_5.pdf), §2.2: the
  application "captures Aadhaar number / Virtual ID (VID)"; "through AUA server, invokes the OTP Request API by forming
  digitally signed API Input XML"; "UIDAI server processes the input, validates it, generates OTP, and sends it to
  resident's registered mobile/email"; the application then asks the resident for the OTP and sends it "via Aadhaar
  authentication API". The URL carries a "valid ASA license key": requests go through a licensed Authentication
  Service Agency, and "production servers can only be accessed through secure links".
- Same document, §2.1: "only a maximum of one OTP is valid for an Aadhaar number at any point in time"; "OTP generated
  has an expiry period". Channel "00" (default) sends by SMS and email.
- The app never knows the right OTP: OTP generation and validation are two separate API calls to UIDAI, and the
  validation happens in UIDAI's authentication (OTP goes in the "Pv" element of the PID block).
- UIDAI developer section (Data and Downloads): the PID block is encrypted with an AES-256 session key, and "AES-256
  session key is encrypted using UIDAI's 2048-bit public key"; a fresh session key per transaction.
- UIDAI, "Operational Model" page: the CIDR is "a centralised database ... containing all Aadhaar numbers"; it
  returns "a digitally signed Yes or No authentication response" (e-KYC, a separate API, returns data instead; the
  script describes OTP authentication only).

---

## Line 1

    The app never checks your Aadhaar OTP. UIDAI checks it, in five steps.

## Line 2

    One: the app sends your Aadhaar number to UIDAI, through a licensed agency's secure link.

## Line 3

    Two: UIDAI makes a one-time password and sends it to your registered mobile or email.

## Line 4

    Three: you type it into the app. Only one OTP is valid at a time, and it expires.

## Line 5

    Four: the app encrypts it with a fresh key, which is locked with UIDAI's public key.

## Line 6

    Five: UIDAI's central database checks it and sends back a digitally signed yes or no.

## Line 7

    Number in, code to your phone, encrypted check, signed answer. The app just passes it on.

## Line 8

    Save this for your interview, and follow for part sixty-eight.
