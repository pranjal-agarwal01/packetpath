# SCRIPT v1 — sd12-upi (2026-10-22)

**Topic:** How a UPI payment moves money (simplified) (TOPICS.md episode 012)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 109 words.
**Hook:** "Your UPI app never touches your money. Here's who does." Scores 77.8 with `tools/ig/hookscore.py`.

Fact check:
- Simplified push payment (payer pays a UPI ID), from public descriptions of NPCI's UPI: payer app -> its PSP bank -> NPCI UPI switch.
- NPCI (National Payments Corporation of India) operates UPI. The payee's UPI ID (VPA) is resolved to an account through the payee's PSP / NPCI's mapper.
- The UPI PIN is captured encrypted by NPCI's common library and verified by the payer's own (issuer/remitter) bank, which debits the account; the app never sees the PIN.
- NPCI then asks the beneficiary bank to credit the payee; confirmations flow back to both apps.
- Inter-bank settlement is net, in settlement cycles run through NPCI and the RBI, after the customer-facing debit and credit. "Later, in batches" is that.
- Third-party apps (PSP apps) don't hold the money in a UPI bank-account payment; balances stay in bank accounts. Wallet balances are a different product (not mentioned).

---

## Line 1

    Your UPI app never touches your money. Here's who does.

## Line 2

    You pay a UPI ID. Your app sends the request, through its bank, to NPCI, which runs UPI.

## Line 3

    NPCI finds which bank account that UPI ID points to.

## Line 4

    Your PIN goes to your own bank, encrypted. Your bank checks it and debits you.

## Line 5

    Then NPCI tells the receiver's bank to credit them, and both of you get a confirmation.

## Line 6

    Behind the scenes, the banks settle the totals with each other later, in batches.

## Line 7

    Request, look up, debit, credit. The banks move the money; your app just carries the message.

## Line 8

    Save this for your interview, and follow for part thirteen.
