# Escape without repetition

**29 December 2026 revision.** Oliver Boersma’s [Lean formalisation](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean)
credits T. S. McNamara for the speed theorem and its proof idea.
Even a positive limsup of displacement divided by time forces a
highway. [Our replay and running-maximum corollary](https://github.com/timClicks/turmite-autoresearch/blob/30d5b4c089c6920c792343a62fd3c00f849d7e11/experiments/active/2026-12-record-speed/REFEREES.md#lean-replay)
check the connection to the paper. The uniform period bound, strip
estimate and live-write calculation remain separate hand arguments.

[Fieldnotes 06 · PDF](main.pdf) · [Typeset source](main.typ) · [Illustrations](figures.typ) · [BibTeX](CITATION.bib)

This AI-assisted working paper explains two arguments for review. The complete [record proof and sweeper calculation](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/active/2026-12-record-speed/PROOF.md) give the depth inequality in §2, the prepared RLRLLL seed and clock in §5 and the live columns in §8. See also the [independent tilted-cut argument](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md), the [short LLRLRL switch](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/archive/2026-12-05-llrlrl-highway/SCATTERING.md) and [scope of the referee checks](https://github.com/timClicks/turmite-autoresearch/blob/8985b5e416229f401492283c2b1c7d4b02ab658d/experiments/active/2026-12-record-speed/REFEREES.md).

The cover reads across one ordinary interior row, in cycle-relative columns, at three stages. Grey includes nonzero marks without an outstanding read. The time plot evaluates the exact clock at integers 0 through 40 inclusive. The dashed comparison is 3034 times the index. These are deductions from the same prepared seed. There is no fitted curve, sampling uncertainty or additional simulation.

From the repository root with Typst 0.15.1 and the Lato fonts in [build.json](build.json), run

```bash
uv run --frozen research-outputs/working-papers/build.py --paper speed-and-memory
typst compile --root . --font-path /usr/share/fonts/truetype/lato research-outputs/working-papers/speed-and-memory/figures.typ 'blog/assets/posts/nine-squares-west/figure-{p}.svg'
pdftoppm -singlefile -scale-to-x 384 -scale-to-y -1 -png research-outputs/working-papers/speed-and-memory/main.pdf blog/assets/covers/speed-and-memory
```

The print and web editions use the same drawing functions. The issue manifest records the exact source, fonts and published PDF hashes. Use the LF line endings from Git for the shared templates. The source fixes the PDF date to the issue date. Two builds with these inputs produced byte-identical PDFs.
