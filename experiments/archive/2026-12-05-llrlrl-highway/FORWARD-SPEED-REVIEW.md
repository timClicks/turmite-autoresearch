# Can distant crossings communicate?

18 December 2026. Review of [the original argument at 55539dcb](https://github.com/timClicks/turmite-autoresearch/blob/55539dcb0f8e954cdc36cb761ec1d7deb2b65d5a/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md).
An independent AI referee read the proof without the author’s conversation.
The referee and the author found no gap for an autonomous single head on
a passive tape. This is a mathematical review, with no formal verification
or external peer review. The [revised proof](FORWARD-SPEED.md) makes the
transition map explicit and adopts the referee’s minimum argument in §3.

## A counterexample to separation for an arbitrary direction

For the larger class of walkers in the theorem, two entries per vertical
cut can suffice for arbitrarily distant communication. Here is one orbit
from a finite seed. Use blank, bottom and top symbols. Put a top at (0,1)
and start at (0,0) by stepping east. Repeat these instructions, preserving
symbols unless a write is specified.

1. On entering the new column, write bottom and step west.
2. Walk north in the old column until reading top. Step north once more,
   then east into the new column.
3. Write top and step south. Continue south until reading bottom, then
   step east to begin the next iteration.

Each instruction needs only a finite control state. Inductively column n
gets a bottom at (n,0) and a top at (n,n+1). For each n ≥ 1 the half-plane
x ≥ n is entered exactly twice. On the second entry the head finds the
first entry's mark n+1 steps later. Erasing that mark would send the
head south forever. The walker takes order n² time to reach column n,
so it violates no speed conclusion. This example concerns the general
model and makes no claim about realisability by LLRLRL.

For h = x + s y the isolated second episode writes top then walks south
forever. Its heights are −st, so its interval I is exactly (−∞,0].
The vertical cut uses the excluded endpoint s = 0. This is why an
argument based only on the number of crossings and distance would fail.

## What the proof actually needs

* **Information carried outside.** The state returned by the exterior may
  depend on every earlier visit. Fix the list of entry states by subselection,
  never the exterior history. The absolute position is invisible to the
  autonomous rule. Offsets to nearby entries are fixed on the subsequence.
* **A long prior episode.** At induction step i only episodes before i
  are known to have fixed finite traces. This suffices to put every
  previous write in one bounded height band. Starting the argument at
  the last entry without the induction would be circular.
* **Interaction at a very late time.** For a bounded-below isolated run,
  the entire set of sites it ever visits in the band is finite. Thus
  all sufficiently distant writes miss it at once. For an unbounded-below
  run only a fixed prefix up to forced exit matters. In either case a
  hypothetical first contact follows the isolated path until contact.
* **A drifting threshold.** The exit decision can jump as the threshold
  changes. No limit of thresholds is used.
  The isolated path either falls below all thresholds in a finite prefix
  or attains its minimum at a finite time. That time bounds every finite
  exit, including for thresholds arbitrarily close to the minimum.
* **An exit after the observation ends.** The finite-exit bound is for
  the complete trajectory. The observed last episode eventually lasts
  longer than that bound. This justifies using limsup.

## A second route in this repository

The concurrent [record-depth proof, §§1–2](https://github.com/timClicks/turmite-autoresearch/blob/f8bdbfd8fddafdab4fa4a110cf079e6ad24b11b7/experiments/active/2026-12-record-speed/PROOF.md)
avoids the separation claim entirely. At a record reached quickly from
a recent record, the entire forward half-plane has only finitely many
possible centred patterns. A repeat forces translation unless a retreat
escapes that half-plane. Charging those retreats to disjoint depth ranges
rules out a linear time budget in the absence of translation. This provides
a cross-check on the conclusion, separate from the audit of §3.

## Literature check

Two searches covered generalised ants, turmites, highway speed, ballistic
and sublinear escape, moving-head Turing machines, crossing sequences,
finite configurations and average movement. The closest results found were
as follows.

* [Jeandel, Theorem 13](https://arxiv.org/pdf/1302.1170#page=12) uses crossing
  sequences on a one-dimensional tape. Some ultimately periodic
  configuration achieves maximum speed. Our quantifier concerns each
  finite seed with positive upper speed, and periodicity of its future
  trace. The unbounded transverse coordinate is the new obstacle relative
  to that argument.
* [Barbieri, Kari and Salo, §2.3](https://villesalo.com/article/TGoRTMSGaC.pdf)
  average displacement over a uniform distribution of tapes and states.
  This does not give a conclusion for a specified finite perturbation.
* [Gajardo, Lutfalla and Rao, Theorem 3](https://arxiv.org/pdf/2409.10124#page=12)
  construct infinitely many LLRLRL highways. Existence of those examples
  leaves the behaviour of other positive-speed starts undecided.
* [Sideways on the highways](https://arxiv.org/abs/2505.05426) exhibits
  different emergent behaviours from finite configurations for other
  generalised ants. The speed hypothesis matters.

No equivalent planar implication was found in the sources checked.
Priority remains unestablished. In particular, a result under different
terminology in automata theory could have been missed.

## 18 December 2026 · Second adversarial pass

The [revised proof](https://github.com/timClicks/turmite-autoresearch/blob/a0a2fb728da55bb8eeaf0fd5943293493ce16589/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md)
uses a finite first-read tree to cover all missing-mark placements.
The subsequence argument remains available [at the reviewed revision](https://github.com/timClicks/turmite-autoresearch/blob/0199dbc858b57dc9b84aeda060002a484edc408d/experiments/archive/2026-12-05-llrlrl-highway/FORWARD-SPEED.md).
The [joint report](../../active/2026-12-record-speed/REFEREES.md)
explains the scope of both proofs, why the column example still matters,
and the uniform fast-trace consequence.
