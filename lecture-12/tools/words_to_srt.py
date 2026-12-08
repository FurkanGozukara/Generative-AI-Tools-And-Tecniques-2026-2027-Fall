"""Lecture 12 course helper: turn word timings from a forced aligner into readable phrase captions (SRT).

The aligner gives one time per word but drops punctuation and capitals. This helper takes the corrected transcript as the
spelling to show, matches its words in order to the aligned words, and groups them into short phrases: a cue ends at a sentence
end, at a pause, at a comma once the phrase is long enough, or before it grows past two lines.

  python words_to_srt.py <words.json> <corrected.txt> <captions.srt> [--line 42] [--min 1.0] [--gap 0.6]
"""
import argparse
import json
import re
import sys


def norm(s):
    return re.sub(r"[^0-9a-z]", "", s.lower())


def match(words, aligned):
    """Give each corrected word the start of its first aligned token and the end of its last one."""
    out, j = [], 0
    for w in words:
        target, got, start, end = norm(w), "", None, None
        if not target:
            continue
        while j < len(aligned) and len(got) < len(target):
            tok = norm(aligned[j]["text"])
            if tok:
                if start is None:
                    start = float(aligned[j]["start"])
                got += tok
                end = float(aligned[j]["end"])
            j += 1
        if got != target:
            sys.exit(f"The corrected text and the aligned words differ at '{w}' (aligned: '{got}'). "
                     "Align the same corrected text you pass here.")
        out.append({"text": w, "start": start, "end": max(end, start)})
    return out


def group(items, line, gap):
    cues, cur = [], []
    for i, it in enumerate(items):
        cur.append(it)
        text = " ".join(x["text"] for x in cur)
        nxt = items[i + 1] if i + 1 < len(items) else None
        pause = nxt is not None and nxt["start"] - it["end"] >= gap
        too_long = nxt is not None and len(text) + 1 + len(nxt["text"]) > 2 * line
        sentence_end = it["text"][-1] in ".?!"
        comma_break = it["text"][-1] in ",;:" and len(text) >= line // 2
        if nxt is None or pause or too_long or sentence_end or comma_break:
            cues.append(cur)
            cur = []
    return cues


def wrap(text, line):
    if len(text) <= line:
        return text
    words, best = text.split(), None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        score = max(len(a), len(b))
        if best is None or score < best[0]:
            best = (score, a + "\n" + b)
    return best[1]


def stamp(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("words")
    ap.add_argument("corrected")
    ap.add_argument("out")
    ap.add_argument("--line", type=int, default=42)
    ap.add_argument("--min", type=float, default=1.0)
    ap.add_argument("--gap", type=float, default=0.6)
    a = ap.parse_args()
    aligned = json.loads(open(a.words, encoding="utf-8").read())
    if aligned and isinstance(aligned[0], list):
        aligned = aligned[0]
    words = open(a.corrected, encoding="utf-8").read().split()
    items = match(words, aligned)
    cues = group(items, a.line, a.gap)
    lines = []
    for n, cue in enumerate(cues, 1):
        start = cue[0]["start"]
        end = cue[-1]["end"] + 0.2
        nxt = cues[n][0]["start"] if n < len(cues) else None
        end = max(end, start + a.min)
        if nxt is not None:
            end = min(end, nxt)
        lines += [str(n), f"{stamp(start)} --> {stamp(end)}", wrap(" ".join(x["text"] for x in cue), a.line), ""]
    open(a.out, "w", encoding="utf-8").write("\n".join(lines))
    print(f"{len(cues)} captions written to {a.out}")
    for n, cue in enumerate(cues, 1):
        print(f"  {n}: {' '.join(x['text'] for x in cue)}")


if __name__ == "__main__":
    main()
