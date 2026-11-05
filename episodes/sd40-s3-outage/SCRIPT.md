# SCRIPT v1 — sd40-s3-outage (2026-11-05)

**Topic:** Outage: AWS S3 and one mistyped command (Feb 28, 2017) (TOPICS.md episode 040)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 115 words.
**Hook:** "One wrong input took Amazon S3 down for hours. Your tools need this guardrail." Scores 78.7 with `tools/ig/hookscore.py`.

Fact check:
- Source: AWS, "Summary of the Amazon S3 Service Disruption in the Northern Virginia (US-EAST-1) Region" (aws.amazon.com/message/41926/). One region, shown on screen.
- "At 9:37AM PST, an authorized S3 team member using an established playbook executed a command which was intended to remove a small number of servers for one of the S3 subsystems that is used by the S3 billing process."
- "one of the inputs to the command was entered incorrectly and a larger set of servers was removed than intended."
- The removed servers "supported two other S3 subsystems". The index subsystem "manages the metadata and location information of all S3 objects in the region" and "is necessary to serve all GET, LIST, PUT, and DELETE requests". (The placement subsystem went down too; the script names the index only.)
- Both needed a full restart: "we have not completely restarted the index subsystem or the placement subsystem in our larger regions for many years", and the safety checks "took longer than expected".
- GET, LIST and DELETE resumed at 12:26 PM PST; the index was fully recovered at 1:18 PM and placement at 1:54 PM ("for hours").
- Fix: AWS "modified this tool to remove capacity more slowly and added safeguards to prevent capacity from being removed when it will take any subsystem below its minimum required capacity level."
- Caption detail: the AWS Service Health Dashboard couldn't be updated "because of a dependency the SHD administration console has on Amazon S3".

---

## Line 1

    One wrong input took Amazon S3 down for hours. Your tools need this guardrail.

## Line 2

    February 28th, 2017. An engineer followed a playbook to remove a few servers used for S3 billing.

## Line 3

    One input was typed wrong, and far more servers were removed than intended.

## Line 4

    Those servers also ran S3's index, which tracks where every object lives. No index, no reads or writes.

## Line 5

    The index needed a full restart, not done at that size in years. It took hours.

## Line 6

    The fix: the tool now removes servers slowly, and never below a system's minimum.

## Line 7

    One wrong input, no guardrail, hours down. Make your tools refuse big mistakes.

## Line 8

    Save this for your interview, and follow for part forty-one.
