#!/usr/bin/env bash
# Run the notebooks on a real Google Colab VM (CPU), each in a fresh kernel, with the Colab CLI
# (`uv tool install google-colab-cli`; sign in once with `colab sessions`).
#
#   scripts/run_on_colab.sh                       every notebook, flexpyirt from PyPI
#   scripts/run_on_colab.sh 00_quickstart bfi     some notebooks
#   FLEXPYIRT='flexpyirt[plot] @ git+https://github.com/takuizum/flexpyirt@develop' \
#       scripts/run_on_colab.sh                   with another flexpyirt, installed beforehand
#
# This is the check that the notebooks work with what Colab ships (its Python, pandas, numpy and
# JAX differ from a local environment). The English notebooks are run; the Japanese ones have the
# same code. The executed copies and logs go to colab-output/ (not committed). The VM is released
# at the end, also after a failure.
set -u
session="flexpyirt-tutorials-$$"
out=colab-output
mkdir -p "$out"

if [ $# -gt 0 ]; then
    stems=("$@")
else
    stems=()
    for path in notebooks/*.ja.ipynb; do stems+=("$(basename "$path" .ja.ipynb)"); done
fi

colab new -s "$session" || exit 1
trap 'colab stop -s "$session"' EXIT

if [ -n "${FLEXPYIRT:-}" ]; then
    # The install cell of the notebooks keeps a flexpyirt that is already there.
    colab install -s "$session" "$FLEXPYIRT" </dev/null || exit 1
fi

failed=()
for stem in "${stems[@]}"; do
    cp "notebooks/$stem.ipynb" "$out/$stem.ipynb"
    colab restart-kernel -s "$session" >/dev/null
    start=$SECONDS
    # --timeout: seconds without output; the longest cells fit many models silently.
    if colab exec -s "$session" -f "$out/$stem.ipynb" --timeout 1800 </dev/null >"$out/$stem.log" 2>&1; then
        echo "passed  $stem ($((SECONDS - start)) s)"
    else
        echo "FAILED  $stem ($((SECONDS - start)) s), see $out/$stem.log"
        failed+=("$stem")
    fi
done

if [ ${#failed[@]} -gt 0 ]; then
    echo "failed: ${failed[*]}"
    exit 1
fi
