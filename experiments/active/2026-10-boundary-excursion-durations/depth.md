# How much of a long excursion is spent deep inside?

18 December 2026 · Q36 · Geometric counterexample

Even knowing the complete set of sites touched during an excursion can leave
the fraction of time spent deep inside uncertain by almost one. This holds
with the same duration, entry and exit headings, and visited territory.

## A corridor two cells wide

Take an integer m ≥ 4. Start with the filled lattice square
0 ≤ x ≤ 4m+2, |y| ≤ 2m+1. As in [the instrument](../../../examples/boundary_excursions.rs),
boundary sites have an unvisited cardinal neighbour. Count interior step
**starts**. The square stays fixed because a step from an interior site
can only land on a visited site. Its area divided by boundary count is
L = (4m+3)² / (16m+8).

Enter from (0,0) heading east to (1,0). Read each letter below as one
compass step, with north increasing y. Exponents mean repetition.

```text
outbound block  A = N E S E
return block    B = N W S W
square lap      C = N W S E

near trip       A C^(m²) A^(m−1) B^m N W
far trip        A^m C^(m²) B^m N W
```

Every turn is a quarter turn, including at block joins. A advances two
columns, B retreats two, and C restores both position and eastward heading.
Both trips first hit the boundary at (0,1), heading west. Both cover both
rows y = 0,1 in every column from 1 through 2m+1. The laps stay within
this strip. In it, graph distance to the nearest boundary site is min(x, 2m+1−y), so the maximum is 2m+1
at (2m+1,0) and depth greater than m means x > m throughout the strip.

## Count time beyond depth m

Both durations are T = 4m² + 8m + 2, quadratic in L. In the common route
without laps, each column contributes four step starts except the furthest,
which contributes two. Hence 4m+2 starts are deep. The near laps use
columns 2 and 3, the far laps 2m and 2m+1. The two deep fractions are

- near, (4m+2)/T → 0
- far, (4m²+4m+2)/T → 1.

Thus even a joint duration and maximum-depth record misses where the
time goes. Both paths loop. Even the far fraction alone cannot establish
diffusive motion.

## What kind of ant could do this?

For each m one can encode both finite paths in a single rule if initial
colours are free. For each path and each site, list the required L/R turns
in chronological order, including the entry turn from north to east at
(0,0). Concatenate all the lists into one rule. On each board initialise
each used site to the index of its own list's first letter. Every departure
increments just that site's index, so induction gives the prescribed path.
No site needs a turn beyond its list.

The rule can grow with m and the two initial colour fields can differ.
The visited mask is supplied separately. Reachability from a blank board
or from the registered patches is unknown. This construction says nothing
about the prevalence of either behaviour in the six measured rules.

For those ants the distinction is between **ever reaching** a depth and
**spending time** there. Within the same selected trips, compare the share
of steps belonging to trips that reach a threshold with the share of steps
actually beyond it. Their difference counts exactly the shallow time on
deep-reaching trips, divided by total selected time. Use the same strict
threshold for both and measure distance to all boundary sites, including
those beside holes. This is a question for future work, with no new ant
measurements here.
