# SCRIPT v1 — sd66-autocomplete-part2 (2026-11-14)

**Topic:** Design autocomplete, part 2: keeping suggestions fresh and fast (TOPICS.md episode 066)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 111 words.
**Hook:** "Don't search the trie on every keystroke. Autocomplete stores the top five answers." Scores 80.4 (scored as "top 5") with `tools/ig/hookscore.py`.

Fact check (standard system design answer, shown as SIMPLIFIED; the hourly rebuild is a scenario, said as "say"):
- Precompute: store the top k suggestions at every trie node, so answering a prefix is one lookup instead of a
  subtree search (the common interview design, e.g. Alex Xu, System Design Interview vol. 1, "Design a search
  autocomplete system").
- Freshness: query logs are aggregated by an offline job and the trie is rebuilt or updated periodically (the
  interval depends on the product; the script says "say, every hour").
- Scale: keep the trie in memory, shard it by prefix across servers, replicate shards for load.
- Cache popular prefixes, including in the browser, since short prefixes repeat a lot.
- Client: debounce, i.e. wait for a short pause in typing before sending a request.

---

## Line 1

    Don't search the trie on every keystroke. Autocomplete stores the top five answers.

## Line 2

    At every prefix node, keep its top five suggestions, so one lookup answers the box.

## Line 3

    Popularity comes from search logs. A batch job counts queries, say every hour, and rebuilds those lists.

## Line 4

    Keep the trie in memory, split across servers by prefix, with copies to share the load.

## Line 5

    Cache hot prefixes, even in the browser. Short prefixes repeat all day.

## Line 6

    And on the phone or browser, wait for a short pause in typing before asking, not every letter.

## Line 7

    Precompute, rebuild, split, cache, wait. Suggestions stay fresh and fast.

## Line 8

    Save this for your interview, and follow for part sixty-seven.
