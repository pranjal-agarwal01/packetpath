# SCRIPT v1 — sd81-git-push (2026-12-09)

**Topic:** What happens when you git push (TOPICS.md episode 081)
**Voice:** local Qwen3-TTS CustomVoice "Ryan" (Voicebox), tools/voice_local.py, tempo 1.10
**Pacing:** tools/pace.py after recording
**Target:** about 35-40 s, 80-90 words (script_check.py).

Fact check.
Pro Git, chapter 10 'Git Internals' (Git Objects, Git References, Packfiles, Transfer Protocols).
- Commits, trees (folders) and blobs (files) are objects named by the SHA-1 hash of their content.
- On push, the remote advertises its refs (what commit each branch points to) (10.6 'Transfer Protocols', send-pack/receive-pack).
- The client works out which objects the server lacks and sends them as one packfile.
- The server updates the ref; by default a non-fast-forward update is rejected (git-push docs).

---

## Line 1

    You type git push, and your work is on GitHub. Five things just happened.

## Line 2

    Your commits, folders and files are objects, each named by a hash of its content.

## Line 3

    Git asks the server which commit each branch points to.

## Line 4

    It works out which objects the server is missing.

## Line 5

    It compresses just those into one packfile, and sends it.

## Line 6

    Then the server moves its branch to your commit, if yours builds on its latest.

## Line 7

    Only the missing objects travel. That's why pushes are fast.

## Line 8

    Save this, and follow for part eighty-two.
