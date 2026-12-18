# Can a finite seed supply its own delays?

18 December 2026. Two different obstructions apply. One counts coloured
cells for a prescribed path. The other rules out aperiodic progress with
bounded passages even if every intermediate path is redesigned.

## 1. Exact cost even if only positions are observed

Fix the initial pose and the [compact construction](SCATTERING.md#compact-slots)
including its prefix through time 22,621. Prescribe every position through
the end of N slots with w slow choices. The least initial support is **6 + 2w**.
No assumption about the board outside the observed path is necessary.

* At least six initially nonzero sites must have been read before entry.
  Otherwise erase the unread sites and apply the [five-cell exit bound](HALF-PLANE-PORT.md#exhaustive-lower-bound)
  to the same prefix, which stays inside beyond 7,922 updates.
* Put A = (197,−211), B = (202,−216), D = (8,−8). No earlier part of
  the prescribed path reads A+jD or B+jD before slot j. The prefix misses
  both forward progressions and each of the two template footprints misses
  all positive translates. These tests involve only positions. The two
  progressions are disjoint since their x residues differ modulo eight.
* At the first two departures from A+jD in a slow slot, offsets 205 and
  209, consecutive position differences give left then right. A blank site
  would give left then left under LLRLRL. At B+jD the first turn at offset
  715 is right, also impossible from zero. So each slow slot consumes two
  distinct initially nonzero sites in addition to the prefix cost. The
  construction attains this lower bound, including when w = 0.

The [position checker](scripts/verify_slot_cost.py) extracts turns by signed
cross products and lists all compatible starting colours in its
[output](results/verify_slot_cost.txt). The full slow word at A is LRLR
and forces 1. At B either 2 or 4 is locally possible. Both pure controls
give LLR, forcing 0. This is a support theorem, not a uniqueness theorem.
It excludes **even periodic** infinite use of the slow template from a finite
seed. A finite preparatory detour cannot supply infinitely many sites either.
Dropping the prescribed prefix loses the six-cell term.

## 2. A criterion for eventual translation

Consider a single deterministic square-grid ant with q cyclic colours,
both turn directions in its rule, and finite initial support. At time t
before reading, retain exactly the currently nonzero sites that the ant
will read at some time s ≥ t. Call their maximum Manhattan distance from
the ant R(t), with empty maximum zero. This uses the actual infinite future.
It is a proof device, not a finite-time detector.

**Claim.** The ant eventually follows a translating highway if and only if
R(t) is bounded at infinitely many times by one fixed constant. Otherwise
R(t) tends to infinity. For a non-highway, the number of times R(t) ≤ r is
at most 4 q^(1+2r(r+1)) for any nonnegative integer r.

**Proof.** Erasing the other nonzero sites preserves the entire future.
A first differing read would have to be at an erased site, which by definition
the unchanged path never reads. Translate the resulting configuration to
the ant's origin and include its heading. A radius-r diamond has 1+2r(r+1)
sites. Two identical retained states force identical futures up to translation,
including all colours, turns and moves. The shift cannot be zero. A bounded
tail is impossible for a nontrivial ant (Gajardo, Lutfalla and Rao,
[§2](https://arxiv.org/html/2409.10124#S2)). This proves the count and
the sufficient direction by pigeonhole.

Conversely, sample a highway at its period boundaries. Its finite read
footprint F translates by a nonzero vector d. Two copies separated by k
periods can intersect only if k times the Manhattan length of d is at most
the diameter of F. The finite support present at highway onset eventually
lies outside all future footprints. Thus only boundedly many recent copies
can have written nonzero sites that will be read again. This bounds R at
the sampled times. ∎

There is a temporal consequence. Beyond the first reads of the finitely
many coloured seed sites that are ever read, each retained site is the
product of an earlier write. A retained site at distance r requires a
previous departure at least r steps ago and a next visit at least r steps
ahead. Its consecutive visits span the cut with gap at least 2r. Therefore
on a non-highway, **every sufficiently late cut** is crossed by a return
of arbitrarily large prescribed span carrying a nonzero colour. A single
long return, or a collection of long returns between long clean intervals,
does not establish aperiodicity.

## 3. Consequence for any bounded passage design

Suppose that at increasing times t_j the ant is at p_j = p_0 + jD for
fixed nonzero D, and each passage stays within distance b of its starting
point. Bounded durations imply this condition by unit speed, but no time
bound is needed. Neither identical headings nor a rule for recognising
the joins is needed for the motion theorem.

At a sufficiently late join n, the finite board at t_0 lies outside all
future passage balls. Any retained site z was therefore written during
some passage i < n and will be read during some passage j ≥ n. It lies
within b of both p_i and p_j. Since p_n is on that segment, convexity of
the Manhattan ball about z puts p_n within b of z too. Hence R(t_n) ≤ b,
so §2 forces a highway. The duration bound 952 is already sufficient.
Moreover a passage returning to bounded spatial range cannot implement
an unbounded wait there. A fixed finite ball has only finitely many local
boards, positions and headings. A repeated state before leaving traps
the ant in a bounded loop, which is impossible.

**Reading the schedule.** A deterministic finite-state observer reading
headings, turns or colours of an eventual highway has eventually periodic
input and hence eventually periodic output. For example it can track
displacement to the next target within the bounded passage and mark first
arrival. With infinitely many marks the successive gaps eventually repeat.
Allowing an outside observer to select among revisits can inject their
own choices. Even then the physical velocity must converge to a rational
vector. If times are 880 or 952, any such segmentation must have a limiting
slow fraction, necessarily rational, by the join-time formula. Frequency
convergence alone would not prove periodicity of the chosen labels.

**What remains open here.** A finite seed producing genuinely aperiodic
delays on the fixed sequence of targets would require unbounded spatial
detours, with old nonzero writes awaiting rereads across every late cut.
This does not rule out positive mean speed with rare large excursions,
nor settle the existence of such an LLRLRL seed. For a finite trace,
recording the largest distance to a known future reread gives a lower
bound on R(t). A low observed value near the horizon proves nothing.

**Later on 18 December 2026.** The [tilted-cut argument](FORWARD-SPEED.md)
rules out those rare excursions at positive upper forward speed. The
sublinear case remains open for LLRLRL.
