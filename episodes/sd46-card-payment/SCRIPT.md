# SCRIPT v1 — sd46-card-payment (2026-11-14)

**Topic:** How a card payment at a shop gets approved (TOPICS.md episode 046)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 115 words.
**Hook:** "Your card tap doesn't move money. It asks one question across four companies." Scores 75.0 with `tools/ig/hookscore.py` (scored as "4 companies"; spoken as a word).

Fact check (generic four-party card model, shown as SIMPLIFIED on screen; no company-specific internals):
- Card networks (Visa, Mastercard, RuPay) route messages between banks; they don't hold the cardholder's funds.
- Authorization is real time: merchant terminal → acquirer (the merchant's bank or its processor) → card network →
  issuer (the cardholder's bank). The issuer checks the card, available funds or credit, and fraud/risk, then
  approves or declines; the answer returns the same way. An approval places a hold on the funds: "a promise of
  payment, not a transfer. No money has moved yet." (Stripe, "What is Visa?"; Global Treasurer, "Clearing and
  settlement in payment card schemes").
- Clearing (batch) works out who owes what; settlement moves net amounts between the banks, typically one to three
  business days later ("within a few days" in the script).
- "Four companies" counts the four parties of this model: the shop, the acquirer, the network and the issuer. Real
  setups can add a gateway or processor, so the screen says SIMPLIFIED.

---

## Line 1

    Your card tap doesn't move money. It asks one question across four companies.

## Line 2

    You tap. The terminal sends the card details and the amount to the shop's bank, the acquirer.

## Line 3

    The acquirer passes the request to the card network, like Visa, Mastercard or RuPay.

## Line 4

    The network routes it to the issuer, your bank. It checks the card, your balance and fraud signals.

## Line 5

    Your bank says approve and holds the amount. The answer travels back the same way.

## Line 6

    The money moves later. In clearing and settlement, the banks pay each other within a few days.

## Line 7

    One question, four companies, an answer in seconds. The money follows later.

## Line 8

    Save this for your interview, and follow for part forty-seven.
