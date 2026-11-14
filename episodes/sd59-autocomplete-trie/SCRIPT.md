# SCRIPT v1 — sd59-autocomplete-trie (2026-11-14)

**Topic:** Design autocomplete, part 1: the trie (TOPICS.md episode 059)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py ("CA" voiced as "C A" via say.json)
**Pacing:** tools/pace.py after recording
**Target:** about 45s, 113 words.
**Hook:** "Don't scan a million words per keystroke. A trie finds your suggestions instead." Scores 84.2 with `tools/ig/hookscore.py`. ("A million words" is a scenario size, not a claim about any product.)

Fact check (standard data structures; the common interview design, e.g. Alex Xu, System Design Interview ch. 13):
- Autocomplete (typeahead): given a prefix, return the top k most popular completions (by frequency).
- A linear scan compares the prefix against every stored word, O(n) per keystroke; with many words and a request per
  keystroke this is the slow part.
- A trie (prefix tree): each node represents one character; the path from the root spells a prefix; words with a
  common prefix share those nodes. Finding a prefix's node takes O(length of the prefix).
- Every word in the subtree under a prefix's node starts with that prefix.
- Caching the top k completions at each node lets a lookup return them without traversing the whole subtree (the
  usual optimisation; costs extra memory, refreshed when frequencies change, which part 2 covers).

---

## Line 1

    Don't scan a million words per keystroke. A trie finds your suggestions instead.

## Line 2

    Autocomplete takes a prefix, like CA, and returns the most popular words that start with it.

## Line 3

    Checking every word in a huge list on every keystroke is far too slow.

## Line 4

    A trie stores words letter by letter. Each node is one letter, and words share their prefixes.

## Line 5

    To complete CA, walk down C, then A. Every word below that node starts with CA.

## Line 6

    Store the top few suggestions at each node, so you never search the whole branch.

## Line 7

    Prefix in, walk the trie, top suggestions out. That's autocomplete, part one.

## Line 8

    Save this for your interview, and follow for part sixty.
