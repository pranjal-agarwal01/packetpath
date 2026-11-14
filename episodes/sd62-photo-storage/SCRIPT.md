# SCRIPT v1 — sd62-photo-storage (2026-11-14)

**Topic:** Estimate: storage for 1 million photos (TOPICS.md episode 062)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 109 words.
**Hook:** "Don't guess storage for one million photos. Use this thirty-second method." Scores 81.8 (scored as "1 million" and "30-second") with `tools/ig/hookscore.py`.

Fact check (a stated scenario, shown on screen as ASSUMPTIONS; decimal units, 1 TB = 1,000,000 MB):
- Assume each original photo is about 2 MB (a scenario number, said as an assumption).
- 1,000,000 x 2 MB = 2,000,000 MB = 2 TB.
- Smaller versions (thumbnails/previews): assume about 100 KB per photo in total -> 100 GB = 0.1 TB.
- Metadata: assume about 1 KB per photo -> 1 GB, which barely matters.
- Three copies (replication factor 3, a common default, e.g. HDFS): (2 + 0.1 + 0.001) TB x 3 = about 6.3 TB ->
  "about six terabytes".

---

## Line 1

    Don't guess storage for one million photos. Use this thirty-second method.

## Line 2

    Start with an assumption, said out loud: each photo is about two megabytes.

## Line 3

    A million photos times two megabytes is two million megabytes. That's two terabytes.

## Line 4

    Add smaller versions for previews. Say a hundred kilobytes per photo: a tenth of a terabyte more.

## Line 5

    Metadata is tiny. A kilobyte per photo is just one gigabyte, so it barely moves the total.

## Line 6

    Keep three copies, so one dead disk loses nothing. That brings you to about six terabytes.

## Line 7

    Assume, multiply, add versions, add copies. A million photos, about six terabytes.

## Line 8

    Save this for your interview, and follow for part sixty-three.
