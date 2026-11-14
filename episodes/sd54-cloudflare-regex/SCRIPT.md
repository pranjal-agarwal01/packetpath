# SCRIPT v1 — sd54-cloudflare-regex (2026-11-14)

**Topic:** Outage: Cloudflare's regex takes down the WAF (Jul 2, 2019) (TOPICS.md episode 054)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 114 words.
**Hook:** "One bad regex broke Cloudflare for twenty-seven minutes. Don't push your rules everywhere at once." Scores 76.6 (scored as "27 minutes") with `tools/ig/hookscore.py`.

Fact check:
- Source: Cloudflare, "Details of the Cloudflare outage on July 2, 2019" (blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/).
- "At 13:42 an engineer working on the firewall team deployed a minor change to the rules for XSS detection via an
  automatic process." (XSS = cross-site scripting; the change was meant to run in simulate mode, but "even in the
  simulate mode the rules actually need to execute.")
- "The SOP for a rule change specifically allows it to be pushed globally"; WAF rules ship through Quicksilver,
  which pushes changes globally in seconds.
- "The critical part is .*(?:.*=.*)": a pattern whose backtracking grows super-linearly with input length.
- "CPUs dedicated to serving HTTP/HTTPS traffic spiking to nearly 100% usage across the servers in our network";
  visitors to Cloudflare domains saw a 502 error page. The service "went down for 27 minutes."
- "A team member executed the global WAF termination at 14:07"; traffic and CPU were back to normal by 14:09.
- Fixes listed: "Switching to either the re2 or Rust regex engine which both have run-time guarantees", and
  "Changing the SOP to do staged rollouts of rules".

---

## Line 1

    One bad regex broke Cloudflare for twenty-seven minutes. Don't push your rules everywhere at once.

## Line 2

    July 2nd, 2019. An engineer deployed a small firewall rule change to catch cross-site scripting.

## Line 3

    Rule changes could go to every server worldwide in seconds. This one did.

## Line 4

    Its regex could backtrack: on some inputs, it tried more and more ways to match.

## Line 5

    CPUs serving web traffic hit nearly a hundred percent everywhere, and visitors saw 502 errors.

## Line 6

    They switched the firewall rules off globally. The fix: a regex engine with run-time guarantees, and staged rollouts.

## Line 7

    One regex, pushed everywhere at once, twenty-seven minutes down. Roll out in stages.

## Line 8

    Save this for your interview, and follow for part fifty-five.
