# Fieldnotes technical notes

A short series for readers who want to check a calculation or reuse a method. Each note fits on one to three pages. Open with a specific puzzle and a one-to-three-sentence answer. Define the quantities locally, show the calculation, then give a control or failure case and a route to the evidence.

## 01   Why a uniform walker looks drawn to the edge

[Two-page PDF](edge-occupation/main.pdf) · [Typst](edge-occupation/main.typ) · [Source experiment](../../experiments/archive/2026-10-kappa-uniform-baseline/README.md)

The first page derives a discrete reference and its continuous approximation. The second checks the size of the correction and shows how to change window lengths. The comparison reuses measurements in [What does one new cell cost?](../working-papers/boundary-transport/main.pdf).

- The [control summary](../../experiments/archive/2026-10-kappa-uniform-baseline/results/analysis.txt) reports eight seeds, 2026101601 through 2026101608, and eleven windows per seed. Its window index is the starting exponent. The [analysis code](../../experiments/archive/2026-10-kappa-uniform-baseline/scripts/analyse.py) uses the average fitted exponents to evaluate the benchmark.
- The [census build record](../data-papers/rule-census/rule_census.build.json) supplies the percentile graphic. Its archived source labels windows by the ending exponent. The [cross-check](../../experiments/archive/2026-10-kappa-uniform-baseline/results/census_spread.txt) records the fraction at or above one. The final window spans steps from 2²⁵ to 2²⁶.
- The short-window expression follows by changing the lower integration limit. It assumes the same scaling over the chosen interval. No new trajectories or fitted results were needed.

## Build

Use Typst 0.15.1 with Lato installed. From the repository root run

```sh
typst compile --root . research-outputs/technical-notes/edge-occupation/main.typ
```

The [shared builder](../working-papers/build.py) compiles the whole series and records the source, data and PDF hashes alongside the working papers. Add new notes as `technical-notes/<slug>/main.typ` using [series.typ](series.typ) and [press.typ](../press.typ). Check the rendered page count, intervening whitespace, and individual axis labels before committing.
