#!/bin/sh
# Push the current feature branch with its data, outputs and PDF preview up to date.
#
#   1. refresh avabench/ from AvaBench-Project (scripts/sync_data.py)
#   2. regenerate figures, tables and plotted data from avabench/
#   3. commit any change from 1-2 as one data commit
#   4. compile with TeXLite and require 0 LaTeX errors
#   5. git push (the pre-push hook re-checks 1-2)
#   6. publish the PDF on the pdf-preview branch
set -eu
root=$(git rev-parse --show-toplevel)
cd "$root"
branch=$(git rev-parse --abbrev-ref HEAD)
case "$branch" in
    main|HEAD|pdf-preview)
        echo "push.sh pushes feature branches; changes reach main through pull requests" >&2
        exit 1 ;;
esac
if ! git diff --quiet || ! git diff --cached --quiet; then
    echo "commit or stash your changes first" >&2
    exit 1
fi
py=figures/.venv/bin/python
[ -x "$py" ] || { echo "missing $py; run scripts/setup.sh" >&2; exit 1; }

set +e
python3 scripts/sync_data.py
rc=$?
set -e
case $rc in
    0) ;;
    2) echo "using the committed snapshot" ;;
    *) exit "$rc" ;;
esac
"$py" scripts/check_generated.py --write
if [ -n "$(git status --porcelain -- avabench figures findings explainability)" ]; then
    git add -A -- avabench figures findings explainability
    git commit -q -m "data: sync AvaBench core results and regenerate outputs" -m "Written by scripts/push.sh."
    echo "committed data and output changes:"
    git show --stat --format= HEAD | sed 's/^/  /'
    echo "check whether the text quotes any changed number before merging"
fi
python3 scripts/check_tex.py
scripts/publish_pdf.sh --compile-only
git push -u origin "$branch"
scripts/publish_pdf.sh --no-compile
