"""Keep the notebooks honest, in both languages.

- Every notebook has its counterpart (``X.ipynb`` <-> ``X.ja.ipynb``) with the same code
  (comments aside), and its first cell links to itself on Colab.
- The notebooks are committed executed (every code cell has run, without errors), because GitHub
  and Colab show the stored outputs before anyone runs them.
- The code runs top to bottom (slow: the models are fitted and most notebooks download their
  data). The cell tagged ``install`` is skipped: it installs flexpyirt from PyPI on Colab.
"""

from __future__ import annotations

import json
import re
import warnings
from pathlib import Path
from typing import Any

import pytest

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK_DIR = ROOT / "notebooks"
COLAB = "https://colab.research.google.com/github/takuizum/flexpyirt-tutorials/blob/main/notebooks/"
NOTEBOOKS = sorted(p.name for p in NOTEBOOK_DIR.glob("*.ipynb"))
STEMS = sorted({name.removesuffix(".ipynb").removesuffix(".ja") for name in NOTEBOOKS})


def _cells(name: str) -> list[dict[str, Any]]:
    cells: list[dict[str, Any]] = json.loads((NOTEBOOK_DIR / name).read_text(encoding="utf-8"))[
        "cells"
    ]
    return cells


def _source(cell: dict[str, Any]) -> str:
    src = cell["source"]
    return "".join(src) if isinstance(src, list) else str(src)


def _code_only(source: str) -> list[str]:
    """Return the cell's lines without comments and blank lines."""
    out = []
    for line in source.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        out.append(re.sub(r"\s+#.*$", "", line).rstrip())
    return out


def test_there_are_notebooks() -> None:
    assert STEMS, "notebooks/ has no notebooks"


@pytest.mark.parametrize("stem", STEMS)
def test_notebooks_come_in_pairs_with_the_same_code(stem: str) -> None:
    en, ja = f"{stem}.ipynb", f"{stem}.ja.ipynb"
    assert en in NOTEBOOKS, f"{ja} has no English counterpart"
    assert ja in NOTEBOOKS, f"{en} has no Japanese counterpart"
    en_code = [_code_only(_source(c)) for c in _cells(en) if c["cell_type"] == "code"]
    ja_code = [_code_only(_source(c)) for c in _cells(ja) if c["cell_type"] == "code"]
    assert en_code == ja_code, f"{en} and {ja} differ in their code"


@pytest.mark.parametrize("name", NOTEBOOKS)
def test_first_cell_opens_the_notebook_on_colab(name: str) -> None:
    first = _cells(name)[0]
    assert first["cell_type"] == "markdown"
    assert f"]({COLAB}{name})" in _source(first), f"{name} does not link to itself on Colab"


@pytest.mark.parametrize("name", NOTEBOOKS)
def test_second_cell_is_the_install_cell(name: str) -> None:
    second = _cells(name)[1]
    assert "install" in second["metadata"].get("tags", []), f"{name}: cell 1 is not tagged install"
    assert '%pip install -q "flexpyirt[plot]"' in _source(second)


@pytest.mark.parametrize("name", NOTEBOOKS)
def test_notebooks_are_committed_executed(name: str) -> None:
    code = [c for c in _cells(name) if c["cell_type"] == "code"]
    counts = [c["execution_count"] for c in code]
    assert all(n is not None for n in counts), f"{name} has cells that were not run"
    assert counts == sorted(counts), f"{name} was not run top to bottom"
    failed = [o for c in code for o in c["outputs"] if o["output_type"] == "error"]
    assert not failed, f"{name} has error outputs: {[o['ename'] for o in failed]}"


@pytest.mark.parametrize("name", NOTEBOOKS)
def test_markdown_has_no_control_characters(name: str) -> None:
    # A notebook written from Python without raw strings turns "\theta" into a tab and "\approx"
    # into a bell, and the formula silently breaks.
    bad = [
        i
        for i, c in enumerate(_cells(name))
        if c["cell_type"] == "markdown" and re.search(r"[\x00-\x09\x0b-\x1f]", _source(c))
    ]
    assert not bad, f"{name}: control characters in markdown cells {bad}"


@pytest.mark.parametrize("name", NOTEBOOKS)
def test_links_to_other_notebooks_resolve(name: str) -> None:
    text = "\n".join(_source(c) for c in _cells(name) if c["cell_type"] == "markdown")
    targets = re.findall(r"\]\(([\w.-]+\.ipynb)(?:#[^)]*)?\)", text)
    missing = sorted({t for t in targets if t not in NOTEBOOKS})
    assert not missing, f"{name} links to notebooks that do not exist: {missing}"
    if name.endswith(".ja.ipynb"):
        # The Japanese notebooks link to the Japanese versions, except for the language switch.
        english = sorted({t for t in targets if not t.endswith(".ja.ipynb")} - {_counterpart(name)})
        assert not english, f"{name} links to English notebooks: {english}"


def _counterpart(name: str) -> str:
    if name.endswith(".ja.ipynb"):
        return name.removesuffix(".ja.ipynb") + ".ipynb"
    return name.removesuffix(".ipynb") + ".ja.ipynb"


@pytest.mark.parametrize("name", ["README.md", "README.ja.md"])
def test_readme_lists_every_notebook(name: str) -> None:
    text = (ROOT / name).read_text(encoding="utf-8")
    missing = [nb for nb in NOTEBOOKS if f"]({COLAB}{nb})" not in text]
    assert not missing, f"{name} has no Colab link to {missing}"


@pytest.mark.slow
@pytest.mark.parametrize("stem", STEMS)
def test_notebook_code_runs(stem: str, capsys: pytest.CaptureFixture[str]) -> None:
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    from flexpyirt import errors

    namespace: dict[str, object] = {"__name__": f"notebooks:{stem}"}
    with warnings.catch_warnings():
        # The notebooks catch the warnings they explain; any other one is a failure.
        for category in ("ConvergenceWarning", "HeywoodWarning"):
            if hasattr(errors, category):
                warnings.simplefilter("error", getattr(errors, category))
        for i, cell in enumerate(_cells(f"{stem}.ipynb")):
            if cell["cell_type"] != "code" or "install" in cell["metadata"].get("tags", []):
                continue
            try:
                # dont_inherit: run the cells as a notebook does, without this module's
                # ``from __future__ import annotations``.
                code = compile(_source(cell), f"{stem}.ipynb[{i}]", "exec", dont_inherit=True)
                exec(code, namespace)
            except Exception as exc:  # pragma: no cover - the message is the point
                pytest.fail(f"{stem}.ipynb cell {i} failed: {type(exc).__name__}: {exc}")
    plt.close("all")
    capsys.readouterr()
