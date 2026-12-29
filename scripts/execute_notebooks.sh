#!/usr/bin/env bash
# Execute notebooks in place, English and Japanese, to store their outputs (GitHub and Colab show
# the stored outputs before anyone runs the cells). One notebook per process.
#
#   scripts/execute_notebooks.sh                    every tutorial and case study
#   scripts/execute_notebooks.sh 00_quickstart bfi  some notebooks
#   JOBS=6 scripts/execute_notebooks.sh             six notebooks at a time
#
# - FLEXPYIRT_PROGRESS=0: flexpyirt's progress lines go to standard error and carry times, which
#   would be stored with the outputs and differ in every run. Tutorial 0 tells the reader so.
# - The benchmark notebooks (perf_*) are not run unless named: their stored times are those of the
#   machine named in the README, and perf_mhrm reads the progress lines, so execute it with
#   `uv run jupyter nbconvert --to notebook --execute --inplace` instead.
# - Uses the environment as it is (uv run --no-sync), as scripts/run_notebooks.sh does.
set -u
if [ $# -gt 0 ]; then
    stems=("$@")
else
    stems=()
    for path in notebooks/*.ja.ipynb; do
        stem=$(basename "$path" .ja.ipynb)
        case "$stem" in perf_*) ;; *) stems+=("$stem") ;; esac
    done
fi

paths=()
for stem in "${stems[@]}"; do paths+=("notebooks/$stem.ipynb" "notebooks/$stem.ja.ipynb"); done

execute() {
    if FLEXPYIRT_PROGRESS=0 uv run --no-sync jupyter nbconvert --to notebook --execute --inplace \
        --ExecutePreprocessor.timeout=3600 --log-level=ERROR "$1" &&
        uv run --no-sync python - "$1" <<'EOF'; then
import json
import re
import sys

# Keep the metadata as Colab writes it, so that a run changes only the outputs.
path = sys.argv[1]
with open(path, encoding="utf-8") as f:
    notebook = json.load(f)
notebook["metadata"]["language_info"] = {"name": "python"}
# A warning names the file it was raised in: drop the local path of the environment.
for cell in notebook["cells"]:
    for output in cell.get("outputs", []):
        if output["output_type"] == "stream":
            text = "".join(output["text"])
            text = re.sub(r"/\S+?/site-packages/", ".../site-packages/", text)
            output["text"] = text.splitlines(keepends=True)
with open(path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, ensure_ascii=False, indent=1)
    f.write("\n")
EOF
        echo "executed  $1"
    else
        echo "FAILED    $1"
        return 1
    fi
}
export -f execute

printf '%s\n' "${paths[@]}" | xargs -P "${JOBS:-1}" -I{} bash -c 'execute "$1"' _ {}
