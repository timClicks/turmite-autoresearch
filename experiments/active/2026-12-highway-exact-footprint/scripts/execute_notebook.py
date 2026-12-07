# /// script
# requires-python = ">=3.12"
# dependencies = ["nbformat==5.11.1", "nbconvert==7.17.2", "ipykernel==7.4.0"]
# ///
"""Executes notebook.ipynb in place from a clean kernel (reads committed results only).
usage (repo root): uv run --script experiments/active/2026-12-highway-exact-footprint/scripts/execute_notebook.py
Dependencies come from this PEP 723 header, not from uv.lock. Top-level versions are pinned to those that executed the
committed notebook (2026-12-07, uv cache env); execute_notebook.py.lock (uv lock --script) pins the rest. Full list of the
versions in that 2026-12-07 env: execute_notebook.versions.txt."""
from pathlib import Path

import nbformat
from nbconvert.preprocessors import ExecutePreprocessor

nb_path = Path(__file__).resolve().parents[1] / "notebook.ipynb"
nb = nbformat.read(nb_path, as_version=4)
ExecutePreprocessor(timeout=600, kernel_name="python3").preprocess(nb, {"metadata": {"path": str(nb_path.parents[3])}})
nbformat.write(nb, nb_path)
print("executed", nb_path)
