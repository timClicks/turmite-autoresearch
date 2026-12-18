# Focused research papers

Three working papers, first drafted 20 October 2026 and revised 18 December 2026. This edition uses existing results. The explanatory illustrations replay the original examples.

Each draft folder has a `CITATION.bib` with an `@unpublished` entry marked "Working paper": `mcnamara2026eighttimes`, `mcnamara2026costedge` and `mcnamara2026sharedbulk`.

This folder was `research-outputs/focused-papers/` until 2026-10-28. The drafts read the synthesis's figure recipes, numbers and bibliography from `../scholarly-articles/cube-root-growth/`, and the rule census and walker-reference datasets are in `../data-papers/`.

| Draft | Question | Reading copy |
|---|---|---|
| Eight times the steps | How widespread is calibrated cube-root growth, and where does the evidence stop? | [PDF](growth-census/main.pdf) |
| What does one new cell cost? | Which transport quantities can rules predict, and which mechanisms survive controls? | [PDF](boundary-transport/main.pdf) |
| Where ants and rotors part ways | How can ant and rotor bulk profiles agree while surface growth differs? | [PDF](ant-rotor-boundaries/main.pdf) |

Each folder contains editable Typst source, provenance and a PDF. The third paper is a developing comparison, not an interface-class claim. The transport draft explicitly distinguishes the original within-cohort prefix score from the later failed family hold-out.

## Editorial design

Write for a reader comfortable with a log plot who has never programmed an ant. Open with a title that names the puzzle and answer it in one to three sentences. Leave a clear gap before the first heading. Explain the observable before its symbol. Give the comparison, its scale and the limit of the inference together. Leave source history and publication status to the end.

The shared Typst file `editorial.typ` uses an asymmetric A4 grid. The outer rail carries section numbers, figure labels and folios. Use Lato for the text and compressed headline spacing only at display sizes. Set paragraphs flush left. Keep mathematical expressions in the Typst maths face and rule strings in DejaVu Sans Mono.

### Figures

Use `plates.py` for the working-paper edition. Each chart should answer one comparison.

- Set a short horizontal measure above each panel. Place units beside the measure and use the caption for window definitions, sample sizes and uncertainty. Label curves at their ends when space permits.
- Use light horizontal guides, a dark baseline and no bounding box. A dashed guide marks a theoretical reference. Put the slope in the heading when it would cross the traces.
- Use cobalt for ants, vermilion for rotors and graphite for controls in walker comparisons. In a chart comparing models or rules, identify the groups explicitly. Cell maps use a separate palette. White is unvisited, grey is a visited blank and a black outline marks the boundary in the edge diagram.
- Keep vector text and lines. Preserve the original scales, exclusions, image normalisations and bin edges. Check the rendered page at reading size, particularly the labels on log axes and the smallest panels.

## Build and check

Run from the repository root with Typst 0.15.1, Lato and DejaVu Sans Mono available. For an ordinary text edit the committed PDFs in `fig/` are sufficient.

```bash
uv run --frozen research-outputs/working-papers/build.py
```

The build records diagnostics, inputs and PDF hashes in `build.json`. The same command builds the [technical notes](../technical-notes/README.md). For Lato, pass `--font-path PATH` if installed outside `/usr/share/fonts/truetype/lato`. Matplotlib uses system Lato for the new cover and Arial for the original panels (`FIELDNOTES_FONTS`, default `/mnt/c/Windows/Fonts`).

To rebuild the illustrations, first prepare the snapshot grids in `GAL` (default `~/gal`) using the commands in [gallery.py](../scholarly-articles/cube-root-growth/gallery.py) and [textbook_figs.py](../scholarly-articles/cube-root-growth/textbook_figs.py). The scripts need both sets of grids. Use the locked project environment.

```bash
PYTHONHASHSEED=0 uv run --frozen research-outputs/working-papers/plates.py
uv run --frozen research-outputs/working-papers/cover.py
uv run --frozen research-outputs/working-papers/build.py
```

The plotter runs the synthesis recipes in a temporary directory. It exports only the working-paper PDFs here. The two scales in the census histogram use the non-builder population and 0.01 bins from [gap_robustness.py](../../experiments/archive/2026-10-alpha-gap/scripts/gap_robustness.py). See the [synthesis README](../scholarly-articles/cube-root-growth/README.md) for data provenance. The original editorial snapshot remains in `provenance/synthesis-source.typ.txt`.

### Reading the December revision

The census uses the [data paper’s partition](../data-papers/rule-census/README.md). Of 578 detector stops or escapes, seven late escapes remained in the 3512-rule census. Removing 571 accounts for all 4083 rules exactly once. The [calibration script](../../experiments/archive/2026-10-calib-instrument-calibration/scripts/calibrate.py) excludes eight flagged rules from the histogram and dispersion comparison. The headline median keeps them.

The census cover uses a common lattice pitch with white for colour zero, including revisited blanks. The [archived probe](../../experiments/_lib/analyse_probe.py) uses the ending exponent. The control and current simulator use the starting exponent. The new control plot reads eight seeds in each of eleven windows directly from the [archived CSV](../../experiments/archive/2026-10-kappa-uniform-baseline/results/mf_walker.csv).

## Scope and publication gates

The three outputs share data and some methods. They must not be presented as independent replications. Detailed registration records and full controls remain in the original supplementary audit. All drafts need author review, final archive/DOI and disclosure statements, and a scientific reconciliation before submission. The current research frontier is newer than some paragraphs inherited from the synthesis; this split does not claim a comprehensive incorporation of every ongoing experiment.

Verification is editorial: compile all sources, check internal references, render every page in contact sheets, inspect cover/reading/figure pages at larger scale, and record output hashes. No simulator, estimator or experimental result was changed; Rust tests were not rerun for these manuscript-only changes.
