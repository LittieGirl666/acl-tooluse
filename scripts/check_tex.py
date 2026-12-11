#!/usr/bin/env python3
"""Static checks of the LaTeX sources that need no TeX installation.

Errors (exit 1):
  - acl.sty or acl_natbib.bst differs from the ACL release used by the paper
  - main.tex no longer loads the ACL style through its version switch, or the switch names no ACL version
  - a citation key is missing from references.bib
  - a \\ref target has no \\label
Warnings (reported only): contrast and hedging phrases in sections/*.tex, which the paper's
style avoids except in quoted model input.
Note: the version main.tex builds (review, preprint or final); the ACL submission needs review.

  python3 scripts/check_tex.py
"""

from __future__ import annotations

import hashlib
import re
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
TEMPLATE = {
    "acl.sty": "19dfeddc2c0e448f3926a0bef048a9db3f3611b46265b760caabd7ada4f361de",
    "acl_natbib.bst": "6fbb306202290f4b68e74ac1460a8b27398500cb6dfeb4492e74c457eae7cd1e",
}
REQUIRED_LINES = [r"\documentclass[11pt]{article}", r"\usepackage[\paperversion]{acl}"]
VERSION = re.compile(r"^\\providecommand\{\\paperversion\}\{([^}]*)\}", re.MULTILINE)
VERSIONS = ("review", "preprint", "final")
CITE = re.compile(r"\\(?:cite|citep|citet|citealp|citealt|citeauthor|citeyear|citeyearpar|nocite)\*?"
                  r"(?:\[[^\]]*\]){0,2}\{([^}]*)\}")
REF = re.compile(r"\\(?:ref|eqref|pageref|autoref|cref|Cref)\{([^}]*)\}")
LABEL = re.compile(r"\\label\{([^}]*)\}")
STYLE = re.compile(r"rather than|, not |\bhowever\b|\balthough\b", re.IGNORECASE)
VERBATIM = re.compile(r"\\begin\{(Verbatim|verbatim|lstlisting)\}.*?\\end\{\1\}", re.DOTALL)


def tex_files():
    for path in sorted(REPO.rglob("*.tex")):
        rel = path.relative_to(REPO)
        if rel.parts[0] not in {"avabench", "figures"} and not rel.parts[0].startswith("."):
            yield rel


def strip_comments(text: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", text)


def main() -> int:
    errors, warnings = [], []
    for name, digest in TEMPLATE.items():
        if hashlib.sha256((REPO / name).read_bytes()).hexdigest() != digest:
            errors.append("%s differs from the ACL template; the template must stay unchanged" % name)
    main_tex = (REPO / "main.tex").read_text()
    for line in REQUIRED_LINES:
        if line not in main_tex:
            errors.append("main.tex no longer contains %s" % line)
    version = VERSION.search(main_tex)
    version = version.group(1).strip() if version else None
    if version not in VERSIONS:
        errors.append("main.tex must set \\paperversion to one of %s" % ", ".join(VERSIONS))

    bib = set(re.findall(r"@\w+\s*\{\s*([^,\s]+)\s*,", (REPO / "references.bib").read_text()))
    labels, refs, cites = set(), [], []
    for rel in tex_files():
        text = strip_comments((REPO / rel).read_text(errors="replace"))
        labels.update(LABEL.findall(text))
        for m in REF.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            refs.extend((rel, line, k.strip()) for k in m.group(1).split(","))
        for m in CITE.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            cites.extend((rel, line, k.strip()) for k in m.group(1).split(",") if k.strip())
        if rel.parts[0] == "sections":
            body = VERBATIM.sub(lambda v: "\n" * v.group(0).count("\n"), text)
            for m in STYLE.finditer(body):
                warnings.append("%s:%d: '%s'" % (rel, body.count("\n", 0, m.start()) + 1, m.group(0)))
    for rel, line, key in cites:
        if key not in bib:
            errors.append("%s:%d: citation key '%s' is not in references.bib" % (rel, line, key))
    for rel, line, key in refs:
        if key not in labels:
            errors.append("%s:%d: \\ref target '%s' has no \\label" % (rel, line, key))

    for w in warnings:
        print("  style: " + w)
    for e in errors:
        print("  error: " + e)
    if version in VERSIONS and version != "review":
        print("  note: main.tex builds the %s version; switch \\paperversion to review for submission" % version)
    print("tex check: %d citations, %d references; %d errors, %d style notes"
          % (len(cites), len(refs), len(errors), len(warnings)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
