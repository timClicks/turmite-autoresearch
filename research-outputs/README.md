# Research outputs

Publishable writing and datasets built from committed experiment results. Nothing here runs new simulations; scripts read `experiments/*/*/results/` (see `AGENTS.md`). The folder contains three writing formats and two stand-alone datasets.

| Folder | Contents |
|---|---|
| [`scholarly-articles/`](scholarly-articles/) | Full scholarly manuscripts. [`cube-root-growth/`](scholarly-articles/cube-root-growth/README.md) is the synthesis: Typst source, figure and number scripts, `fig/`, `refs.bib`, and the reproducibility audit (`audit.typ`, `supplementary/`). |
| [`working-papers/`](working-papers/README.md) | Six Fieldnotes papers share a Typst template and build records. The first three draw on the synthesis. [When the board invents a highway](working-papers/board-size-highways/main.pdf) audits false detections. [A highway after a billion steps](working-papers/llrlrl-blank-start/main.pdf) follows one candidate through a proof of persistence. [Escape without repetition](working-papers/speed-and-memory/README.md) links Oliver Boersma’s Lean proof that linear escape forces a highway. |
| [`technical-notes/`](technical-notes/README.md) | One to three pages per calculation. [Why a uniform walker looks drawn to the edge](technical-notes/edge-occupation/main.pdf) derives a correction and checks it against eight seeded runs. |
| [`data-papers/`](data-papers/README.md) | Datasets meant to be cited on their own: [`rule-census/`](data-papers/rule-census/README.md) and [`walker-reference/`](data-papers/walker-reference/README.md), each with its build script, build record and README. Each still needs a describing data paper. |

Each working paper, scholarly article and dataset folder has a `CITATION.bib` with a BibTeX entry for that item (`@misc` for the synthesis and the datasets, `@unpublished` for the working papers). The repository-level `CITATION.cff` gives the synthesis as the preferred citation.

Before 2026-10-28 the synthesis lived in `research-outputs/cube-root-growth-paper/` (datasets in its `supplementary/`) and the focused drafts in `research-outputs/focused-papers/`. The old-to-new map is `experiments/_migration/2026-10-28-research-outputs-split.tsv`. Generated hash records, build logs and frozen provenance snapshots made before the move still name the old paths, as they record what was hashed at the time.

Build the synthesis from the repository root:

```bash
typst compile --root . research-outputs/scholarly-articles/cube-root-growth/main.typ
typst compile --root . research-outputs/scholarly-articles/cube-root-growth/supplementary/reproducibility-audit.typ
uv run --frozen research-outputs/working-papers/build.py   # working papers; see working-papers/README.md for fonts
```
