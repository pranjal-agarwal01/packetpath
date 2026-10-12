#!/usr/bin/env python3
"""Snap transcript word timings onto the exact wording of a known script.

A transcript of a voiceover gets the timing right and some words wrong
("Jobreach" -> "Job Reach", "CV" -> "C.V.", dropped or extra words). When the
script is known (TTS narration, a read script), captions should show the
script's words at the transcript's times. This does that, offline, with the
standard library only.

Idea from MoneyPrinterTurbo's subtitle correction (MIT, (c) 2024 Harry), which
matches whole phrases with Levenshtein similarity. This version aligns at word
level with difflib, so a transcript cue spanning two phrases can't drift.

Inputs
  --audio-meta audio_meta.json --request audio_request.json
      media-use output (voices[].words, keyed by id or frame) and the request
      that holds the spoken text (lines[].id/text)
  --words transcript.json --script script.txt
      transcript as a flat word list, {"words": [...]} (video-use / Scribe shape,
      only type == "word" entries are used), {"segments": [{"words": [...]}]}
      (openai-whisper / faster-whisper), or an .srt file

Outputs
  --out      aligned words (same shape as the input: audio_meta copy, or
             {"words": [{"text","start","end"}]})
  --srt      caption cues built from the aligned words
  --cues     the same cues as JSON, each with its words
  --report   alignment report JSON (also summarised on stderr)

Exit codes: 0 ok, 3 aligned but the transcript matches the script poorly
(check you paired the right files), 2 bad input.
"""

from __future__ import annotations

import argparse
import difflib
import json
import re
import sys
import unicodedata
from pathlib import Path

LOW_MATCH = 0.6

# ---------------------------------------------------------------- numbers

_ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
_TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def _int_words(n: int) -> list[str]:
    if n < 20:
        return [_ONES[n]]
    if n < 100:
        t, o = divmod(n, 10)
        return [_TENS[t]] + ([_ONES[o]] if o else [])
    if n < 1000:
        h, r = divmod(n, 100)
        return [_ONES[h], "hundred"] + (_int_words(r) if r else [])
    if n < 1_000_000:
        th, r = divmod(n, 1000)
        return _int_words(th) + ["thousand"] + (_int_words(r) if r else [])
    return [str(n)]


def _number_tokens(tok: str) -> list[str] | None:
    """'25' -> ['twenty','five'], '1,000' -> ['one','thousand'], '40%' -> [...,'percent']."""
    m = re.fullmatch(r"(\d{1,3}(?:,\d{3})+|\d+)(%?)", tok)
    if not m:
        return None
    n = int(m.group(1).replace(",", ""))
    words = _int_words(n)
    return words + (["percent"] if m.group(2) else [])


# ---------------------------------------------------------------- tokens

_QUOTES = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-"})
_SPLIT = re.compile(r"[-/‐-―]+")
_STRIP = re.compile(r"[^\w%]+", re.UNICODE)
_EDGES = re.compile(r"^[\W_]+|[^\w%]+$", re.UNICODE)


def norm_parts(display: str) -> list[str]:
    """One display word -> the normalised sub-tokens used for matching."""
    s = unicodedata.normalize("NFKC", display).translate(_QUOTES).lower()
    out: list[str] = []
    for piece in _SPLIT.split(s):
        core = _EDGES.sub("", piece.replace("'", ""))
        num = _number_tokens(core)
        if num:
            out.extend(num)
            continue
        core = _STRIP.sub("", core)
        if core:
            out.append(core)
    return out


def script_words(text: str) -> list[str]:
    return [w for w in re.split(r"\s+", text.strip()) if w]


# ---------------------------------------------------------------- transcript readers

def _clean_word(w: dict) -> dict | None:
    text = w.get("text", w.get("word"))
    start, end = w.get("start"), w.get("end")
    if text is None or start is None or end is None:
        return None
    text = str(text).strip()
    if not text:
        return None
    start, end = float(start), float(end)
    return {"text": text, "start": start, "end": max(start, end)}


def _parse_srt(path: Path) -> list[dict]:
    def ts(s: str) -> float:
        h, m, rest = s.strip().replace(".", ",").split(":")
        sec, ms = rest.split(",")
        return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000

    words: list[dict] = []
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8-sig").strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        timing = next((l for l in lines if "-->" in l), None)
        if not timing:
            continue
        a, b = (ts(x) for x in timing.split("-->"))
        text = " ".join(lines[lines.index(timing) + 1:])
        toks = script_words(re.sub(r"<[^>]+>", "", text))
        if not toks:
            continue
        # spread the cue's time over its words by character length
        weights = [max(1, len(t)) for t in toks]
        total, t = sum(weights), a
        for tok, wgt in zip(toks, weights):
            d = (b - a) * wgt / total
            words.append({"text": tok, "start": t, "end": t + d})
            t += d
    return words


def read_transcript(path: Path) -> list[dict]:
    if path.suffix.lower() == ".srt":
        return _parse_srt(path)
    data = json.loads(path.read_text(encoding="utf-8-sig"))
    if isinstance(data, dict) and isinstance(data.get("words"), list):
        raw = [w for w in data["words"] if isinstance(w, dict) and w.get("type", "word") == "word"]
    elif isinstance(data, dict) and isinstance(data.get("segments"), list):
        raw = [w for seg in data["segments"] for w in (seg.get("words") or [])]
    elif isinstance(data, list):
        raw = data
    else:
        raise ValueError(f"{path}: no word list found (expected a list, {{words}}, or {{segments}})")
    words = [c for c in (_clean_word(w) for w in raw if isinstance(w, dict)) if c]
    if not words:
        raise ValueError(f"{path}: transcript has no timed words")
    return words


# ---------------------------------------------------------------- alignment

def _explode(words: list[dict]) -> list[dict]:
    """Transcript words -> timed sub-tokens (a word like 'one-page' becomes two)."""
    subs: list[dict] = []
    for wi, w in enumerate(words):
        parts = norm_parts(w["text"])
        if not parts:
            continue
        weights = [max(1, len(p)) for p in parts]
        total, t = sum(weights), w["start"]
        for p, wgt in zip(parts, weights):
            d = (w["end"] - w["start"]) * wgt / total
            subs.append({"n": p, "start": t, "end": t + d, "src": wi})
            t += d
    return subs


def _spread(items: list[dict], a: float, b: float) -> None:
    b = max(a, b)
    weights = [max(1, len(it["n"])) for it in items]
    total, t = sum(weights), a
    for it, wgt in zip(items, weights):
        d = (b - a) * wgt / total
        it["start"], it["end"] = t, t + d
        t += d


def align(script_text: str, transcript: list[dict]) -> tuple[list[dict], dict]:
    display = script_words(script_text)
    if not display:
        raise ValueError("script is empty")
    s_subs: list[dict] = []
    for di, d in enumerate(display):
        for p in norm_parts(d) or [d.lower()]:
            s_subs.append({"n": p, "di": di, "start": None, "end": None})
    t_subs = _explode(transcript)
    if not t_subs:
        raise ValueError("transcript has no usable words")

    sm = difflib.SequenceMatcher(None, [s["n"] for s in s_subs], [t["n"] for t in t_subs], autojunk=False)
    corrections, dropped, untimed = [], [], []
    matched = 0
    ops = sm.get_opcodes()
    for k, (tag, i1, i2, j1, j2) in enumerate(ops):
        if tag == "equal":
            for s, t in zip(s_subs[i1:i2], t_subs[j1:j2]):
                s["start"], s["end"] = t["start"], t["end"]
            matched += i2 - i1
        elif tag == "replace":
            _spread(s_subs[i1:i2], t_subs[j1]["start"], t_subs[j2 - 1]["end"])
            # partial credit: 'systemise' for 'systemize' is a spelling, not a mismatch
            sim = difflib.SequenceMatcher(None, "".join(s["n"] for s in s_subs[i1:i2]),
                                          "".join(t["n"] for t in t_subs[j1:j2]), autojunk=False).ratio()
            matched += (i2 - i1) * (sim if sim >= 0.6 else 0.0)
            heard = " ".join(transcript[i]["text"] for i in sorted({t["src"] for t in t_subs[j1:j2]}))
            wrote = " ".join(display[i] for i in sorted({s["di"] for s in s_subs[i1:i2]}))
            corrections.append({"heard": heard, "script": wrote, "at": round(t_subs[j1]["start"], 3)})
        elif tag == "insert":
            heard = " ".join(transcript[i]["text"] for i in sorted({t["src"] for t in t_subs[j1:j2]}))
            dropped.append({"heard": heard, "at": round(t_subs[j1]["start"], 3)})
        elif tag == "delete":
            # script words the transcript never heard: place them in the gap around them
            prev_end = next((s["end"] for s in reversed(s_subs[:i1]) if s["end"] is not None), None)
            nxt = t_subs[j1]["start"] if j1 < len(t_subs) else None
            a = prev_end if prev_end is not None else (nxt if nxt is not None else 0.0)
            b = nxt if nxt is not None else a
            _spread(s_subs[i1:i2], a, b)
            untimed.append({"script": " ".join(display[i] for i in sorted({s["di"] for s in s_subs[i1:i2]})),
                            "gap_s": round(max(0.0, b - a), 3), "at": round(a, 3)})

    out: list[dict] = []
    for di, d in enumerate(display):
        parts = [s for s in s_subs if s["di"] == di]
        start = min(p["start"] for p in parts)
        end = max(p["end"] for p in parts)
        out.append({"text": d, "start": round(start, 3), "end": round(max(start, end), 3)})
    # keep the sequence monotonic (spreads near replaced spans can overlap by a hair)
    for a, b in zip(out, out[1:]):
        if b["start"] < a["start"]:
            b["start"] = a["start"]
        if b["end"] < b["start"]:
            b["end"] = b["start"]

    ratio = matched / len(s_subs)
    report = {
        "script_words": len(display),
        "transcript_words": len(transcript),
        "match_ratio": round(ratio, 3),
        "corrections": corrections,
        "dropped_transcript_words": dropped,
        "unheard_script_words": untimed,
        "verdict": "ok" if ratio >= LOW_MATCH else "low-match",
    }
    return out, report


# ---------------------------------------------------------------- cues

_END = re.compile(r"[.!?…]['\")\]]*$")
_SOFT = re.compile(r"[,;:—-]['\")\]]*$")


def build_cues(words: list[dict], max_chars: int, max_dur: float, max_gap: float) -> list[dict]:
    cues: list[dict] = []
    cur: list[dict] = []

    def flush():
        if cur:
            cues.append({"start": cur[0]["start"], "end": cur[-1]["end"],
                         "text": " ".join(w["text"] for w in cur), "words": list(cur)})
            cur.clear()

    for i, w in enumerate(words):
        if cur:
            length = len(" ".join(x["text"] for x in cur)) + 1 + len(w["text"])
            if (length > max_chars or w["end"] - cur[0]["start"] > max_dur
                    or w["start"] - cur[-1]["end"] > max_gap):
                flush()
        cur.append(w)
        text_len = len(" ".join(x["text"] for x in cur))
        if _END.search(w["text"]) or (_SOFT.search(w["text"]) and text_len >= max_chars * 0.5):
            flush()
    flush()
    return cues


def _ts(t: float) -> str:
    ms = int(round(max(0.0, t) * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def write_srt(cues: list[dict], path: Path) -> None:
    blocks = [f"{i}\n{_ts(c['start'])} --> {_ts(c['end'])}\n{c['text']}\n" for i, c in enumerate(cues, 1)]
    path.write_text("\n".join(blocks), encoding="utf-8")


# ---------------------------------------------------------------- main

def _summarise(label: str, rep: dict) -> None:
    print(f"[{label}] {rep['script_words']} script words, match {rep['match_ratio']:.0%} ({rep['verdict']}), "
          f"{len(rep['corrections'])} corrected, {len(rep['dropped_transcript_words'])} dropped, "
          f"{len(rep['unheard_script_words'])} unheard", file=sys.stderr)
    for c in rep["corrections"][:12]:
        print(f"    {c['at']:7.2f}s  heard {c['heard']!r} -> {c['script']!r}", file=sys.stderr)
    if len(rep["corrections"]) > 12:
        print(f"    ... {len(rep['corrections']) - 12} more in the report", file=sys.stderr)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    src = ap.add_argument_group("input (pick one pair)")
    src.add_argument("--audio-meta", type=Path, help="media-use audio_meta.json (voices[].words)")
    src.add_argument("--request", type=Path, help="media-use audio request JSON (voices[].text)")
    src.add_argument("--words", type=Path, help="transcript JSON or .srt")
    src.add_argument("--script", type=Path, help="script text file")
    ap.add_argument("--out", type=Path, help="aligned words output (default: <input>.aligned.json)")
    ap.add_argument("--in-place", action="store_true",
                    help="with --audio-meta: rewrite it, keeping the original as <name>.transcribed.json")
    ap.add_argument("--srt", type=Path, help="write caption cues as SRT")
    ap.add_argument("--cues", type=Path, help="write caption cues as JSON")
    ap.add_argument("--report", type=Path, help="write the alignment report JSON")
    ap.add_argument("--max-chars", type=int, default=42, help="caption line length cap (default 42)")
    ap.add_argument("--max-dur", type=float, default=3.5, help="caption duration cap in s (default 3.5)")
    ap.add_argument("--max-gap", type=float, default=0.6, help="pause that always starts a new cue (default 0.6 s)")
    args = ap.parse_args(argv)

    try:
        if args.audio_meta:
            if not args.request:
                ap.error("--audio-meta needs --request (the file holding voices[].text)")
            meta = json.loads(args.audio_meta.read_text(encoding="utf-8-sig"))
            req = json.loads(args.request.read_text(encoding="utf-8-sig"))
            # media-use requests hold lines[] (older shapes: voices[]); workflow metas key voices by
            # id (engine) or by frame number (product-launch / faceless-explainer: id "01" -> frame 1)
            texts = {str(l["id"]): l.get("text", "") for l in (req.get("lines") or req.get("voices") or []) if "id" in l}
            reports, all_words = {}, []
            for v in meta.get("voices", []):
                vid = str(v["id"]) if "id" in v else None
                if vid is None and "frame" in v:
                    vid = next((k for k in texts if k.isdigit() and int(k) == int(v["frame"])), str(v["frame"]))
                if vid not in texts or not texts[vid].strip():
                    raise ValueError(f"voice {vid!r}: no script text in {args.request}")
                words = [c for c in (_clean_word(w) for w in v.get("words") or []) if c]
                if not words:
                    raise ValueError(f"voice {vid!r}: no timed words in {args.audio_meta}")
                aligned, rep = align(texts[vid], words)
                v["words"] = [{"id": f"w{i}", **w} for i, w in enumerate(aligned)]
                reports[vid] = rep
                all_words.extend(aligned)
                _summarise(vid, rep)
            if args.in_place:
                backup = args.audio_meta.with_name(args.audio_meta.stem + ".transcribed.json")
                backup.write_text(args.audio_meta.read_text(encoding="utf-8-sig"), encoding="utf-8")
                out = args.audio_meta
                print(f"original transcript kept in {backup.name}", file=sys.stderr)
            else:
                out = args.out or args.audio_meta.with_name(args.audio_meta.stem + ".aligned.json")
            out.write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
            verdicts = [r["verdict"] for r in reports.values()]
            report_obj = {"voices": reports}
        elif args.words and args.script:
            transcript = read_transcript(args.words)
            all_words, rep = align(args.script.read_text(encoding="utf-8-sig"), transcript)
            _summarise(args.script.name, rep)
            out = args.out or args.words.with_name(args.words.stem + ".aligned.json")
            out.write_text(json.dumps({"words": all_words}, indent=2, ensure_ascii=False), encoding="utf-8")
            verdicts = [rep["verdict"]]
            report_obj = rep
        else:
            ap.error("give --audio-meta with --request, or --words with --script")
    except (OSError, ValueError, KeyError, json.JSONDecodeError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    print(f"aligned words -> {out}", file=sys.stderr)
    if args.srt or args.cues:
        cues = build_cues(all_words, args.max_chars, args.max_dur, args.max_gap)
        if args.srt:
            write_srt(cues, args.srt)
            print(f"{len(cues)} cues -> {args.srt}", file=sys.stderr)
        if args.cues:
            args.cues.write_text(json.dumps(cues, indent=2, ensure_ascii=False), encoding="utf-8")
    if args.report:
        args.report.write_text(json.dumps(report_obj, indent=2, ensure_ascii=False), encoding="utf-8")
    if "low-match" in verdicts:
        print(f"warning: under {LOW_MATCH:.0%} of the script matched the transcript; "
              "check the transcript belongs to this script", file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
