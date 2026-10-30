# SCRIPT v1 — sd26-meta-outage (2026-10-30)

**Topic:** Outage: Facebook, Instagram and WhatsApp go dark (Oct 4, 2021) (TOPICS.md episode 026)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 114 words.
**Hook:** "Not a hack. One command took down your Facebook, Instagram and WhatsApp for hours." Scores 78.7 with `tools/ig/hookscore.py`.

Fact check:
- Source: Meta engineering postmortem, "More details about the October 4 outage" (engineering.fb.com, 2021-10-05), and Meta's "Update about the October 4th outage". No malicious activity.
- "a command was issued with the intention to assess the availability of global backbone capacity, which unintentionally took down all the connections in our backbone network".
- Audit tool: "a bug in that audit tool prevented it from properly stopping the command".
- DNS servers "disable those BGP advertisements if they themselves can not speak to our data centers"; they withdrew their routes and were "unreachable even though they were still operational".
- "Our primary and out-of-band network access was down, so we sent engineers onsite".
- The postmortem gives no exact duration; "for hours" only. Instagram's and WhatsApp's DNS sat on the same infrastructure, so all three were unreachable.

---

## Line 1

    Not a hack. One command took down your Facebook, Instagram and WhatsApp for hours.

## Line 2

    October 4th, 2021. During routine maintenance, a command went out to check backbone capacity.

## Line 3

    Instead, it cut every link in that backbone. The tool meant to stop it had a bug.

## Line 4

    Cut off from the data centers, Facebook's DNS servers, by design, stopped announcing their routes.

## Line 5

    Now nobody could look up Facebook's addresses. The servers were running, just unreachable.

## Line 6

    Their own tools were down too, so engineers had to go to the data centers in person.

## Line 7

    One command, a buggy check, and DNS went dark. Test your safety checks too.

## Line 8

    Save this for your interview, and follow for part twenty-seven.
