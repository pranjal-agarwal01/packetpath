"""Check an episode's SCRIPT.md against what the channel's numbers say works (analytics of 2026-11-28).

    python ../../tools/script_check.py            # from inside an episode folder
    python tools/script_check.py episodes/sd69-x  # or name the folder

Exits 1 on a FAIL, so a batch stops before any voice is recorded. What it checks, and why:

- Length. Reels ran 41-49 s until mid-November and then 49-61 s, while the average Instagram play fell from about
  9 s to 3-6 s. With the faster voice settings (voice_local.py tempo 1.1, pace.py's shorter gaps) one script word
  costs about 0.42 s of film, so 80-90 words lands at about 35-40 s. Over 92 words fails.
- Hook (line 1). Episode 01's hook went viral (21k views): an everyday moment plus a number ("You type
  google.com, and hit enter ... seven things just happened"). From Episode 41 on, 15 of 26 hooks opened with
  "Don't", "Never" or "Stop", because hookscore.py gives that opener 90 points, and reach fell. So a
  Don't/Never/Stop opener fails, a hook over 20 words fails (Episode 01's was 19), and opening with the same first two words as either
  of the two episodes before it fails.
- Close (line 8). Kept short: at most 9 words.
"""
import re
import sys
from pathlib import Path

WORD_TARGET = (80, 90)
WORD_MAX = 92
SEC_PER_WORD = 0.42   # measured on Episode 68 re-voiced with the 2026-11-28 settings, plus about 1.2 s of film
HOOK_MAX = 20
CLOSE_MAX = 9
BANNED_OPENERS = ("don't", "dont", "never", "stop", "do not")


def lines_of(folder):
    text = (folder / "SCRIPT.md").read_text(encoding="utf-8")
    return [re.sub(r"\[[^\]]*\]\s*", "", m.group(1)).strip() for m in re.finditer(r"^    (\S.*)$", text, re.M)]


def words(s):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'.,/%-]*", s)


def opener(s):
    return " ".join(w.lower().strip(".,!?:") for w in words(s)[:2])


def main():
    folder = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
    ls = lines_of(folder)
    fails, notes = [], []
    if len(ls) != 8:
        fails.append(f"SCRIPT.md has {len(ls)} spoken lines; the format is 8 (hook, 5 steps, recap, close)")
    n = sum(len(words(l)) for l in ls)
    est = n * SEC_PER_WORD + 1.2
    if n > WORD_MAX:
        fails.append(f"{n} words (about {est:.0f} s). Cut to {WORD_TARGET[0]}-{WORD_TARGET[1]}.")
    elif n > WORD_TARGET[1] or n < WORD_TARGET[0]:
        notes.append(f"{n} words (about {est:.0f} s); the target is {WORD_TARGET[0]}-{WORD_TARGET[1]}")
    if ls:
        hook = ls[0]
        hw = len(words(hook))
        if hook.lower().startswith(BANNED_OPENERS):
            fails.append(f'hook opens with "{words(hook)[0]}". Open on an everyday moment, a surprising fact or a number '
                         "instead (Episode 01: \"You type google.com, and hit enter ...\").")
        if hw > HOOK_MAX:
            fails.append(f"hook is {hw} words; keep it to {HOOK_MAX} or fewer")
        if not re.search(r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|half|million|billion|thousand|"
                         r"hundred|second|seconds)\b", hook, re.I):
            notes.append("hook has no number; strong hooks like 01, 23 and 24 carry one")
        mine = re.match(r"sd(\d+)", folder.name)
        if mine:
            k = int(mine.group(1))
            eps = folder.parent
            for prev in (k - 1, k - 2):
                pf = sorted(eps.glob(f"sd{prev:02d}-*"))
                if pf and (pf[0] / "SCRIPT.md").exists():
                    pl = lines_of(pf[0])
                    if pl and opener(pl[0]) == opener(hook):
                        fails.append(f'hook opens with "{opener(hook)}", the same as Episode {prev}; vary it')
    if len(ls) == 8 and len(words(ls[7])) > CLOSE_MAX:
        fails.append(f"close is {len(words(ls[7]))} words; keep it to {CLOSE_MAX} (\"Save this, and follow for part N.\")")
    print(f"{folder.name}: {n} words, about {est:.0f} s of film")
    for x in notes:
        print("  note:", x)
    for x in fails:
        print("  FAIL:", x)
    print("  FAIL" if fails else "  PASS")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
