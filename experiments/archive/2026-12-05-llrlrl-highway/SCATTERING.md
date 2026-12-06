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
