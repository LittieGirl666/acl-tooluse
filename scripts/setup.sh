#!/bin/sh
# One-time setup of a clone: enable the pre-push checks and create the figure environment.
set -eu
root=$(git rev-parse --show-toplevel)
cd "$root"
git config core.hooksPath .githooks
echo "hooks: .githooks enabled"
if [ -x figures/.venv/bin/python ]; then
    echo "figures/.venv: present"
else
    python3.11 -m venv figures/.venv 2>/dev/null || python3 -m venv figures/.venv
    figures/.venv/bin/python -m pip install -q -r figures/requirements.txt
    echo "figures/.venv: created from figures/requirements.txt"
fi
