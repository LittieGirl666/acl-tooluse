#!/usr/bin/env python3
"""Check that every generated figure, table and plotted-data file matches its script.

Runs each script in figures/src in a temporary copy of the repository layout, reading the
data snapshot in avabench/ (or $AVABENCH_ROOT), and compares what it writes with the
committed files.

  figures/.venv/bin/python scripts/check_generated.py           compare (exit 1 on differences)
  figures/.venv/bin/python scripts/check_generated.py --no-pdf  skip figure PDFs (they embed
                                                                 system fonts, so CI cannot match them)
  figures/.venv/bin/python scripts/check_generated.py --write   regenerate in place
"""

from __future__ import annotations

import argparse
import filecmp
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPTS = ["fig_structural", "fig_semantic", "fig_mechanism", "tab_behavior", "tab_mechanism", "tab_validation",
           "tab_conditions"]
OUTPUT_DIRS = ["figures", "figures/data", "findings/tables", "explainability/mechanism/tables"]


def run_scripts(root: Path, env: dict) -> None:
    src = root / "figures" / "src"
    for name in SCRIPTS:
        proc = subprocess.run([sys.executable, f"{name}.py"], cwd=src, env=env,
                              stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True)
        if proc.returncode:
            sys.exit("%s.py failed:\n%s" % (name, proc.stderr[-2000:]))


def outputs(root: Path, pdf: bool):
    for d in OUTPUT_DIRS:
        folder = root / d
        if not folder.is_dir():
            continue
        for f in sorted(folder.iterdir()):
            if f.is_file() and f.suffix in {".csv", ".tex", ".pdf"} and (pdf or f.suffix != ".pdf"):
                if f.name != "fig1.pdf":  # drawn by hand, not generated
                    yield f.relative_to(root)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true", help="regenerate in place instead of comparing")
    ap.add_argument("--no-pdf", action="store_true", help="do not compare figure PDFs")
    a = ap.parse_args()

    env = dict(os.environ, MPLBACKEND="Agg")
    env.setdefault("AVABENCH_ROOT", str(REPO / "avabench"))
    if a.write:
        run_scripts(REPO, env)
        print("regenerated %d scripts in place (data: %s)" % (len(SCRIPTS), env["AVABENCH_ROOT"]))
        return 0

    with tempfile.TemporaryDirectory(prefix="acl-regen-") as tmp:
        root = Path(tmp)
        shutil.copytree(REPO / "figures" / "src", root / "figures" / "src",
                        ignore=shutil.ignore_patterns("__pycache__"))
        run_scripts(root, env)
        produced = list(outputs(root, not a.no_pdf))
        problems = []
        for rel in produced:
            committed = REPO / rel
            if not committed.exists():
                problems.append("not committed: %s" % rel)
            elif not filecmp.cmp(root / rel, committed, shallow=False):
                problems.append("differs: %s" % rel)
        for p in problems:
            print("  " + p)
        print("generated outputs: %d checked, %s" % (len(produced), "%d problems" % len(problems) if problems else "all match"))
        if problems:
            print("run `figures/.venv/bin/python scripts/check_generated.py --write` and commit the results")
        return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
