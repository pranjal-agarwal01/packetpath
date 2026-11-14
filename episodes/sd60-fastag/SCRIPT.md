# SCRIPT v1 — sd60-fastag (2026-11-14)

**Topic:** How FASTag pays a toll (TOPICS.md episode 060)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 112 words.
**Hook:** "No cash, no card, no stopping to pay. Here's how your FASTag pays the toll." Scores 70.0 with `tools/ig/hookscore.py`.

Fact check. Source: NETC Procedural Guidelines v2.1 (IHMCL, ihmcl.co.in/wp-content/uploads/2025/12/NETC_PG_V2.1.pdf), "NETC Payment System Transaction Process" and section 3.1.4. Simplified on screen.
- "NETC FASTag are passive RFID NETC FASTags affixed on the windshield of the vehicle." The lane's RFID reader reads the TID and FASTag ID; the plaza server forwards the transaction to the acquirer host (process flow step 1).
- Exception list: "NETC mapper contains NETC FASTag exception lists ... The Acquirer host system must synchronize the exception list with the plaza server"; the plaza server updates the lane controllers. The lists cover blacklisted and low-balance tags (section 4.2.1.2). The script says the lane checks "a synced list of blocked and low-balance tags".
- Step 2-3: "Acquiring host will request to the NETC mapper for NETC FASTag details" (vehicle class, registration number); "Acquirer host will perform fare calculation using vehicle class received from the mapper."
- "This is achieved by central NETC Switch designed and deployed by NPCI which will be responsible for routing all the transactions from different acquirers to the respective Issuer."
- Step 8: "The issuer host will debit the linked NETC FASTag holder's account and send an SMS alert"; step 9: "NETC system will notify the response to the acquirer host."
- The script doesn't say whether the boom opens before or after the debit, or how long it takes.

---

## Line 1

    No cash, no card, no stopping to pay. Here's how your FASTag pays the toll.

## Line 2

    A passive RFID tag sits on your windshield. The lane's reader picks up its tag ID as you roll in.

## Line 3

    The lane checks it against a synced list of blocked and low-balance tags, so a bad tag is caught right there.

## Line 4

    The plaza sends the read to its bank, the acquirer, which looks up your vehicle class and works out the fare.

## Line 5

    NPCI's switch then routes the debit to whichever bank issued your tag.

## Line 6

    That issuer debits your linked account, texts you, and the answer flows back to the plaza.

## Line 7

    Read, check, price, route, debit. No cash, no card, and the toll is paid.

## Line 8

    Save this for your interview, and follow for part sixty-one.
