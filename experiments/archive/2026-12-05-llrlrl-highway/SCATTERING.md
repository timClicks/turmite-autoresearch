# Two independently delayable single-cell switches for LLRLRL

The [minimal six-cell port](HALF-PLANE-PORT.md#minimum-with-a-transient-six-cells) enters the exact blank-start period-220 highway. Add one coloured cell to change it to period 244, and another to return to the original cyclic read word. All cells are placed at initialization and every read stays in y ≤ 0. This is a six-colour example of the kind of scattering studied by [Hao Ke](https://www.kehao.me/papers/langtons-ant-four-cell-port/). It concerns controlled switching between cyclic words, not the discovery of a new period; [prior work lists both periods](https://arxiv.org/html/2409.10124#S3).

| Added cell (x,y,colour) | First read | Updates to exact onset | Result | Sweep comparisons |
| --- | ---: | ---: | --- | ---: |
| (197,−211,1) | 22,826 | 289 | Least period 244 | 47 |
| (402,−416,2) | 47,736 | 17 | Least period 220, original word at phase 106 | 36 |

Each periodic state translates by d = (2,−2) per period. With only the first cell added, the period-244 state persists indefinitely. With both added, it ends at the second contact. The period-220 word after that contact is the *same exact* cyclic word as in the blank-start replay, not just the same period. The lag pairs immediately before the respective onsets are 0 vs 2 and 0 vs 5.

## Independent delays

For nonnegative integers k and l, shift the first cell by k d and the second by (k+l) d. The first contact occurs at 22,826 + 220k; the second occurs at 47,736 + 220k + 244l. The local switch traces, cyclic words and switch durations are unchanged up to translation. For example, with k = l = 100, the two contacts are at 44,826 and 94,136 and the original word resumes at 94,153.

**Finite certificate.** For the first switch, take the incoming period beginning one period before contact. Use the unmodified six-cell run for its board states. Let U₁ be the union of forward d-rays from every read cell of the two-switch baseline, beginning at that incoming period and continuing through one full period after the final onset. In the first incoming period the ant ends with the same heading and its position shifted by d. On U₁ the initial and shifted final colours agree. Both board states have finite nonzero support; the checker compares the 41 potentially nonzero aligned pairs on this set. Translation by d maps U₁ into itself. So any number of extra incoming periods preserves the required colours at all later read sites and on the full final sweep, in coordinates shifted by k d.

For the second switch use the incoming period immediately before the second contact, with board states from the one-addition run. Define U₂ the same way on the shorter suffix. It is a subset of U₁; its corresponding equality has 45 potentially nonzero aligned pairs. The first delay therefore transports the entire second interface. The second equality permits another l incoming periods, translating that interface by l d without changing the first switch.

The checker also verifies that the two placement rays are disjoint and avoid the six starting cells. Before the first contact the baseline reads neither placement ray; up to the second contact the one-addition run reads no cell on the second placement ray. These checks include the incoming periods. Their inserted copies cannot touch a cell placed farther along the relevant rays: subtracting the copy's shift would give a forbidden forward-ray read in the baseline. Consequently the defects are not read early and at the intended contact they have their original colours. Since d points inward, all inserted copies and shifted suffixes remain in the half-plane. The final sweep equality persists by the same translated-footprint induction as for the original port.

[The verifier](scripts/verify_scattering.py) checks both enlarged-set equalities, both baseline onsets, and full spliced traces and final certificates for four delayed pairs. The finite replays test the implementation; the enlarged-set equalities and induction justify arbitrary delays. This does not establish which other period pairs can be connected, or that the round trip is minimal.

## Repeating the round trip in fixed spatial slots

At update 22,621 the six-cell baseline is at (197,−208), facing east, in phase 106. From that entry there are two ways to advance by D = (208,−208), ending in the same pose relative to the slot and the same phase:

| Slot | Added cells | Updates |
| --- | --- | ---: |
| Pure | None; 104 period-220 cycles | 22,880 |
| Scattering | Both cells in the table above; round trip and one guard cycle | 25,352 |

For any finite binary sequence, number the slots starting at zero. To select a scattering slot j, translate both added cells by jD; set all selected cells before starting the ant. A pure slot needs no added cells. For N slots with w scattering choices, the ending update is 22,621 + 22,880N + 2,472w. The exact period-220 highway continues after the last slot.

**Why the slots compose.** Use the common read region consisting of all forward D-translates of both finite slot footprints, plus the infinite d-sweep of the pure highway at phase 106. The set is closed under adding D. Compare the clean entry board with each slot's output translated back by D. In each comparison all 38 potentially nonzero colour pairs in the common region agree, and the output ant has the translated starting pose. The prefix misses all patch cells and their forward D-translates. Both slots miss all patches in strictly later slots, by exact ray tests. Thus future patches can be treated as overlays until their own slot. Ignoring those overlays, the agreed colours suffice to run either slot and recover the same clean interface; applying this successively proves the result for any finite sequence. The pure sweep in the interface and the period-220 certificate ensure that the restored highway persists, including if the sequence is empty.

**Why phase alone is insufficient.** If the scattering slot ends immediately at the returning phase, using shift (206,−206) instead, the interface differs at normalized cell (195,−210): its entry colour is 2 and aligned output is 0. Two successive unguarded slots diverge from the predicted trace at update 48,221, at (401,−416) facing west. This checks that the omitted cycle matters for these templates, not that one cycle is a general minimum guard.

[The slot verifier](scripts/verify_slots.py) checks the two exact interfaces, the ray exclusions, the failed unguarded repeat, and a 12-slot mixed run. That run uses 18 nonzero cells, matches the concatenated read-and-pose traces through update 312,013, and then matches another 100 pure periods.

## Compact slots

The long slot is not needed to demonstrate a full round trip. Keep the first added cell at (197,−211), and move the second cell back along its d-ray to (204,−218), still with colour 2. This removes 99 period-244 cycles. The first contact and slow onset are unchanged; the second contact is at update 23,580, after 465 reads of the certified slow word. Phase 106 returns at 23,597. With one pure guard cycle both choices advance by (10,−10); the pure choice takes 1,100 updates, and scattering takes 1,196.

For a shorter slot, move the second cell to (202,−216). That cuts the slow segment to 221 reads, less than a complete period-244 cycle, before returning to phase 106. Both choices now advance by (8,−8) in 880 or 952 updates.

The same proof applies separately to each compact template. The checker verifies the early reads against the one-addition run, certifies the exact return, and checks 38 potentially nonzero pairs on each common interface. The same 12-slot mixture ends at update 36,397 for the 10-cell-per-axis variant, or 33,613 for the 8-cell-per-axis variant, before another 100 pure periods. The shorter unguarded repeats diverge in both cases. The variants compare different spacings, not a minimum over all possible placements.
