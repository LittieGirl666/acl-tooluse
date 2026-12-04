#!/usr/bin/env python3
"""Put each sentence of sections/*.tex on its own line.

One sentence per line keeps pull-request diffs and review comments at sentence level. The
rewrite only turns the space between two sentences into a newline. TeX reads a single newline
inside a paragraph as a space, so the typeset paper does not change; the script refuses any
edit that does more than that. It leaves verbatim, tabular and math environments, comments
and lines with \\verb untouched.

  python3 scripts/split_sentences.py           rewrite sections/*.tex in place
  python3 scripts/split_sentences.py --check   exit 1 if a line still holds several sentences
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKIP_ENVS = ("Verbatim", "verbatim", "lstlisting", "tabular", "tabular*", "tabularx", "array",
             "equation", "equation*", "align", "align*")
ENV = re.compile(r"\\(begin|end)\{([^}]*)\}")
# Words whose final period does not end a sentence.
ABBREV = {"e.g", "i.e", "al", "etc", "vs", "cf", "fig", "figs", "eq", "eqs", "sec", "no", "approx", "resp", "dr", "st"}
CLOSERS = ")]}'\""


def code_part(line: str) -> int:
    """Index where the comment of a line starts (len(line) if none)."""
    i = 0
    while True:
        j = line.find("%", i)
        if j < 0:
            return len(line)
        k, slashes = j - 1, 0
        while k >= 0 and line[k] == "\\":
            slashes, k = slashes + 1, k - 1
        if slashes % 2 == 0:
            return j
        i = j + 1


def in_math(text: str, pos: int) -> bool:
    count = 0
    for m in re.finditer(r"(?<!\\)\$", text[:pos]):
        count += 1
    return count % 2 == 1


def split_points(line: str):
    end = code_part(line)
    for i in range(1, end - 1):
        if line[i] != " " or line[i - 1] == " " or line[i + 1] == " ":
            continue
        j = i - 1
        while j >= 0 and line[j] in CLOSERS:
            j -= 1
        if j < 0 or line[j] not in ".?!":
            continue
        nxt = line[i + 1]
        if not (nxt.isupper() or (nxt == "\\" and i + 2 < end and line[i + 2].isalpha())):
            continue
        word = re.search(r"([A-Za-z.]+)$", line[:j])
        if word:
            w = word.group(1).lower().rstrip(".")
            if w in ABBREV or (len(w) == 1 and w.isalpha()):
                continue
        if line[j] == "." and j > 0 and line[j - 1].isdigit() and i + 1 < end and line[i + 1].isdigit():
            continue
        if in_math(line, i):
            continue
        yield i


def process(text: str):
    """Return (new_text, number_of_splits)."""
    out, depth, splits = [], [], 0
    for line in text.split("\n"):
        skip = bool(depth) or line.lstrip().startswith("%") or "\\verb" in line or "&" in line or "\\\\" in line
        for m in ENV.finditer(line):
            name = m.group(2)
            if name in SKIP_ENVS:
                if m.group(1) == "begin":
                    depth.append(name)
                    skip = True
                elif depth and depth[-1] == name:
                    depth.pop()
                    skip = True
        if skip:
            out.append(line)
            continue
        chars = list(line)
        for i in split_points(line):
            chars[i] = "\n"
            splits += 1
        out.append("".join(chars))
    return "\n".join(out), splits


def only_spaces_to_newlines(old: str, new: str) -> bool:
    return len(old) == len(new) and all(a == b or (a == " " and b == "\n") for a, b in zip(old, new))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    total = 0
    for path in sorted((REPO / "sections").glob("*.tex")):
        old = path.read_text()
        new, n = process(old)
        if not only_spaces_to_newlines(old, new):
            sys.exit("internal error: %s would change more than whitespace" % path)
        total += n
        if n:
            print("%s: %d sentence breaks%s" % (path.relative_to(REPO), n, "" if a.check else " added"))
            if not a.check:
                path.write_text(new)
    print("%d sentence breaks %s" % (total, "needed" if a.check else "added"))
    return 1 if (a.check and total) else 0


if __name__ == "__main__":
    sys.exit(main())
