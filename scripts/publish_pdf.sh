#!/bin/sh
# Compile the paper with TeXLite and publish the PDF on the pdf-preview branch.
#
#   scripts/publish_pdf.sh                compile, then publish previews/<branch>.pdf
#   scripts/publish_pdf.sh --compile-only compile and require 0 LaTeX errors
#   scripts/publish_pdf.sh --no-compile   publish the last compiled PDF
#
# pdf-preview holds a single commit that is force-pushed on every publish, so PDFs never
# enter the history of the paper branches. GitHub renders the PDF in the browser.
# TEXLITE_DIR points to the TeXLite checkout (default: ~/projects/texlite).
set -eu
root=$(git rev-parse --show-toplevel)
cd "$root"
mode=${1:-}
pdf="$root/.texlite/out/main.pdf"

if [ "$mode" != "--no-compile" ]; then
    texlite_dir=${TEXLITE_DIR:-$HOME/projects/texlite}
    log=$(mktemp)
    if ! (cd "$texlite_dir" && python3 -m texlite compile "$root") >"$log" 2>&1; then
        cat "$log"; rm -f "$log"
        echo "TeXLite compile failed" >&2
        exit 1
    fi
    summary=$(grep 'pages=' "$log" | tail -1)
    errors=$(printf '%s' "$summary" | grep -o 'errors=[0-9]*' | cut -d= -f2)
    rm -f "$log"
    echo "TeXLite:$summary"
    if [ "${errors:-1}" != 0 ]; then
        echo "LaTeX errors: fix them before pushing" >&2
        exit 1
    fi
fi
[ "$mode" = "--compile-only" ] && exit 0
[ -f "$pdf" ] || { echo "no compiled PDF at $pdf" >&2; exit 1; }

branch=$(git rev-parse --abbrev-ref HEAD)
head=$(git rev-parse --short HEAD)
name=$(printf '%s' "$branch" | tr '/' '-')
slug=$(git remote get-url origin | sed -E 's#^(git@github\.com:|https://github\.com/)##; s#\.git$##')
stamp=$(date -u +%Y-%m-%dT%H:%MZ)

index=$(mktemp -u)
trap 'rm -f "$index"' EXIT
export GIT_INDEX_FILE="$index"
if git fetch -q origin "+refs/heads/pdf-preview:refs/remotes/origin/pdf-preview" 2>/dev/null; then
    git read-tree refs/remotes/origin/pdf-preview
else
    git read-tree --empty
fi
git update-index --add --cacheinfo "100644,$(git hash-object -w "$pdf"),previews/$name.pdf"
meta=$(printf '%s\t%s\t%s\n' "$branch" "$head" "$stamp" | git hash-object -w --stdin)
git update-index --add --cacheinfo "100644,$meta,previews/$name.txt"
tab=$(printf '\t')
readme=$({
    echo "# PDF previews"
    echo
    echo "Compiled with TeXLite by \`scripts/publish_pdf.sh\`. This branch holds one commit that is"
    echo "replaced on every publish; it is not part of the paper history."
    echo
    echo "| Branch | Commit | Compiled (UTC) | PDF |"
    echo "|---|---|---|---|"
    git ls-files -s previews | awk '$4 ~ /\.txt$/ {print $2}' | while read -r blob; do
        git cat-file -p "$blob"
    done | sort | while IFS="$tab" read -r br commit when; do
        file=$(printf '%s' "$br" | tr '/' '-')
        echo "| \`$br\` | $commit | $when | [previews/$file.pdf](previews/$file.pdf) |"
    done
} | git hash-object -w --stdin)
git update-index --add --cacheinfo "100644,$readme,README.md"
tree=$(git write-tree)
commit=$(printf 'PDF preview: %s at %s\n' "$branch" "$head" | git commit-tree "$tree")
unset GIT_INDEX_FILE
if ! out=$(git push -q -f origin "$commit:refs/heads/pdf-preview" 2>&1); then
    printf '%s\n' "$out" >&2
    exit 1
fi
echo "PDF preview: https://github.com/$slug/blob/pdf-preview/previews/$name.pdf"
