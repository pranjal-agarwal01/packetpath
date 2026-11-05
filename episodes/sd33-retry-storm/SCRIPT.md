# SCRIPT v1 — sd33-retry-storm (2026-10-30)

**Topic:** Pattern: Retry storm: when every client tries again at once (TOPICS.md episode 033)
**Voice:** ElevenLabs "Todd - Clear, Engaging and Educational" (g14YnDYCsy3k7XLlcKlO), eleven_multilingual_v2, 1 take, line 1 re-recorded and spliced in (take-2: "retries" came out as "re-trees", heard by both whisper models; the new line was voiced from "re-tries")
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 106 words.
**Hook:** "Two slow seconds, and your own retries won't let your service recover." Scores 80.0 with `tools/ig/hookscore.py`.

Fact check:
- Google SRE book, "Addressing Cascading Failures": retries amplify load on an overloaded service; use exponential backoff with jitter, limit retries (retry budgets), and retry at one layer.
- AWS Builders' Library, "Timeouts, retries, and backoff with jitter": jitter spreads retries so clients don't retry in sync.
- Three layers with three attempts each: 3 x 3 x 3 = 27 attempts at the bottom for one user request.
- "Two slow seconds" is a scenario.

---

## Line 1

    Two slow seconds, and your own retries won't let your service recover.

## Line 2

    A server slows down, requests time out, and every client tries again.

## Line 3

    Now the slow server gets those requests twice, plus all the new ones.

## Line 4

    It slows down more, more requests fail, and they retry too. That's a retry storm.

## Line 5

    Stack it: three layers that each try three times turn one request into twenty-seven.

## Line 6

    The fix: back off, wait longer each time, add random jitter, and cap retries at one layer.

## Line 7

    Slow, retry, slower. Back off, add jitter, cap it, and the storm passes.

## Line 8

    Save this for your interview, and follow for part thirty-four.
