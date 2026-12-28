# Referee report and response · 18 December 2026

**Disposition.** Retain both positive-speed proofs and the prepared
RLRLLL live-write theorem. Correct the reference for the pose, the
statement about observation times and the notation for the initial
coordinates. No counterexample to the stated main results was found.
These are AI reviews. No human peer review or priority determination
is claimed.

Three agents independently examined one argument each at
[the record and sweeper revision](https://github.com/timClicks/turmite-autoresearch/blob/0199dbc858b57dc9b84aeda060002a484edc408d/experiments/active/2026-12-record-speed/PROOF.md)
or [the tilted revision](https://github.com/timClicks/turmite-autoresearch/blob/0199dbc858b57dc9b84aeda060002a484edc408d/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md).
They were asked to construct counterexamples, identify hidden
assumptions and suggest repairs. They worked separately with inherited
conversation context. Three fresh agents without that conversation
then reviewed the revised arguments, one each. The fresh readers
suggested further refinements, including the fast-trace corollary
and the sharper tile count. This is a synthesis of their findings.
All changes here are deductive. The concurrent erasure measurements
are separate and play no role in the proofs.

## 1. Can an arbitrarily long return break the record count?

[Revised proof §§1–4](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/active/2026-12-record-speed/PROOF.md).
A head could carry information back from far beyond the plane being
recorded. That information is already in the finite read word,
including the reads outside the retained region. The word plus
starting state determines the final centring even with unbounded
transverse position. Autonomy matters. An external clock prescribing
a wait at each power of two and eastward moves otherwise would escape
at speed one with no periodic tail.

The dangerous overcount is billing one deep return once per earlier
record at every scale. The revised proof exhibits the charge
(n, scale) ↦ (i, b+i−n+1). For passage i these are distinct depths
within one scale and disjoint across scales. This argument also works
for a finite block of levels wherever it begins beyond the seed.

At a strip cut, equal lists of states alone miss transverse
communication. Normalising each entry height by the first one at
that cut restores the whole relative input. Summing short-list
exclusions sharpens the time bound. The fixed-target radius argument
now uses only a finite prefix and nested translates, eliminating its
old assumption about future excursions.

## 2. Can widely separated entries exchange information?

[Revised proof](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md).
Yes for a bad direction. The archived [column walker](https://github.com/timClicks/turmite-autoresearch/blob/0199dbc858b57dc9b84aeda060002a484edc408d/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED-REVIEW.md)
can cross twice and recover a mark arbitrarily far away along the cut.
A generic tilt is essential to this particular proof. The record
argument does not need such a choice.

For a generic tilt the lower-bounded isolated run visits only
finitely many positions in a bounded height band, although it may
visit them arbitrarily often. The original subsequence argument
survives. We replaced it with a finite tree of first reads. It
accounts for marks in arbitrary transverse positions, full
overwrites including zero, and thresholds approaching the minimum
height. Only writes made inside the cut contribute. In particular
a long current episode cannot exit just beyond observation if its
duration already exceeds the bound for finite episodes.

**What the proofs jointly add.** The tree gives a finite list of
possible permanent traces for the first k entries, uniformly over
the level beyond the seed. This list need not be computable by
building the tree. The record bound instead forces a certificate
in a sufficiently fast block of a specified finite size. For a
fixed machine and rational ε > 0, every velocity of infinity norm
at least ε therefore has a representative in a computable finite
list of periodic traces. It is the **period** and size of a sufficient
starting patch that are bounded. Neither proof bounds the transient
of every seed by a seed-independent constant. A finite later switch
can be placed arbitrarily far away.

## 3. Are the marks real, and are the observation times autonomous?

[Revised proof §§5, 7–8](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/active/2026-12-record-speed/PROOF.md).
The archived theorem named forever_ideal states only the board
condition. It cannot alone support the claimed pose. Applying forever
with good_ideal supplies both. The strict-prefix theorem prevents an
early arrival at the next westward boundary. The every-ninth-record
observer recovers the exact triple joins.

An initial colour is excluded until a genuine nonzero write occurs.
The common bulk restriction ensures the two old columns were actually
written in the preceding cycle. The exact visit counts prevent a
wrap to zero. Excluding the head row avoids an incomplete two-step
crossing. Counting at the pre-read cut includes the next read at that
instant. A write older than sixteen cycles cannot be live, since its
horizontal read window is already disjoint from the current one and
all later ones.

The elementary budget already gives square-root order. A separate
audit of the intermediate downward and upward tiles sharpens the
bound to at least m−4 witness rows for m bulk rows. It also yields
the within-cycle profiles and limiting extrema in §8. These are
physical dependencies of the read trace, with no claim that each
write changes the next turn or represents a distinct bit.

## Verification boundary

Run from the checkout root with the archived Lean toolchain available.

```sh
LEAN_NUM_THREADS=3 bash experiments/active/2026-12-record-speed/scripts/check_joins.sh
```

[RecordJoins.lean](scripts/RecordJoins.lean) checks the triple clock and
pose on the ideal plane, the proper-prefix coordinate bound for an
embedded cycle, the three sets of row literals and a five-count parity
implication. The [runner](scripts/check_joins.sh) copies the archived
Lean sources to a fresh scratch directory. It checks their build and
axioms without overwriting archived output. The reduction of the
dynamics to these lemmas, the asymptotic memory arguments and both
speed theorems remain hand proofs.

## Lean replay

**29 December 2026.** The last sentence above records the position on
18 December. Oliver Boersma has since formalised the general speed
theorem in [Steady.lean](https://github.com/oliverboersma/langtons-ant-4x4/blob/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean).
He credits T. S. McNamara for the theorem and the record and retreat
argument in [§§1–2](https://github.com/timClicks/turmite-autoresearch/blob/de818dd1d193580089bdfe5ceeb354ad03c3d71e/experiments/active/2026-12-record-speed/PROOF.md).
The [independent replay report](https://github.com/nasqret/langton/issues/1#issuecomment-8133209858)
describes a check with Lean 4.37.1 by Bartosz Naskręcki’s agent.

We checked the pinned Git blob locally with Lean 4.35.0. To reproduce
from the repository root with that toolchain installed, fetch the
source into an empty build directory and check its identity before use.

```sh
set -e
mkdir -p target/steady
curl -fsSL https://raw.githubusercontent.com/oliverboersma/langtons-ant-4x4/5596abe20bf15174450d7d2b05ef32931a3fd680/lean/Steady.lean -o target/steady/Steady.lean
test "$(git hash-object --no-filters target/steady/Steady.lean)" = 4222b98c0a8e6dd9df3f23b5cbc180d3b25520e0
export LEAN_PATH=target/steady
lean +leanprover/lean4:v4.35.0 -o target/steady/Steady.olean target/steady/Steady.lean
lean +leanprover/lean4:v4.35.0 experiments/active/2026-12-record-speed/scripts/SteadyRadius.lean
```

Both files passed. The five upstream axiom reports and our
[`steadyRadius`](scripts/SteadyRadius.lean) list only `propext`,
`Classical.choice` and `Quot.sound`. Boersma's `steady` bounds each
current coordinate in absolute value. Our corollary bounds *every*
displacement from the initial position at times s ≤ t by t/C for all
sufficiently large t, for each positive integer C. Apply the pointwise
bound with 2C and absorb both the fixed offset and the finite early
prefix into the threshold.

The particular constants in the depth inequality, the fast-trace list,
the strip bound, the tilted-cut proof and the sweeper memory estimates
remain separate arguments. A Lean replay is distinct from human peer review.
