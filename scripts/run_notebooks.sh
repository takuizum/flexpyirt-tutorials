#!/usr/bin/env bash
# Run the code of the notebooks, one notebook per process (a long-lived process that compiles the
# models of many notebooks can run into XLA errors).
#
#   scripts/run_notebooks.sh            all notebooks
#   scripts/run_notebooks.sh 2 3        the second of three parts (for CI)
#
# Uses the environment as it is (uv run --no-sync), so that CI can replace flexpyirt first.
set -u
part=${1:-1}
parts=${2:-1}
status=0
i=0
for path in notebooks/*.ja.ipynb; do
    stem=$(basename "$path" .ja.ipynb)
    i=$((i + 1))
    if [ $(((i - 1) % parts + 1)) -ne "$part" ]; then continue; fi
    echo "=== $stem"
    uv run --no-sync pytest -q -m slow "tests/test_notebooks.py::test_notebook_code_runs[$stem]" || status=1
done
exit $status
