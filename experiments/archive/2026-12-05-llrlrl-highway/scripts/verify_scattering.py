# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Certify two delayed single-cell scatterings of the minimal LLRLRL port."""
from verify_port import BLANK_WORD, observe, step
from verify_transient_port import PORT_6

if not __debug__:
    raise SystemExit("Run this verifier with Python assertions enabled.")

A, B = (197, -211), (402, -416)
CONTACT_A, CONTACT_B = 22826, 47736
ONSET_MID, ONSET_END = CONTACT_A + 289, CONTACT_B + 17
P, Q = 220, 244
ANCHOR_A, ANCHOR_B = CONTACT_A - P, CONTACT_B - Q


def shifted(point, n):
    x, y = point
    return x + 2*n, y - 2*n


def on_ray(point, anchor):
    x, y = point
    a, b = anchor
    return x >= a and (x-a) % 2 == 0 and x-a == b-y


def replay(seed, end, snapshots=()):
    g, s = seed.copy(), (0, 0, 0)
    trace, boards = [], {}
    for t in range(end + 1):
        assert s[1] <= 0
        trace.append(observe(g, s))
        if t in snapshots:
            boards[t] = {p: c for p, c in g.items() if c}
        if t < end:
            s = step(g, s)
    return trace, boards


def certify(boards, trace, t, period, generators):
    x, y, h, _ = trace[t]
    assert trace[t + period][:3] == (*shifted((x, y), 1), h)
    before = boards[t]
    after = {shifted(p, -1): c for p, c in boards[t + period].items()}
    cases = {p for p in before.keys() | after.keys()
             if any(on_ray(p, a) for a in generators)}
    assert all(before.get(p, 0) == after.get(p, 0) for p in cases)
    return len(cases)


def word_at(trace, t, period):
    word = "".join(str(obs[3]) for obs in trace[t:t + period])
    assert len(word) == period and all(word != word[k:] + word[:k] for k in range(1, period))
    return word


def run():
    assert not on_ray(A, B) and not on_ray(B, A)
    assert not any(on_ray(p, q) for p in PORT_6 for q in (A, B))
    plain, boards0 = replay(PORT_6, CONTACT_A, (ANCHOR_A, CONTACT_A))
    once, boards1 = replay(PORT_6 | {A: 1}, CONTACT_B, (ONSET_MID, ONSET_MID + Q, ANCHOR_B, CONTACT_B))
    twice, boards2 = replay(PORT_6 | {A: 1, B: 2}, ONSET_END + P, (ONSET_END, ONSET_END + P))
    assert plain[:CONTACT_A] == once[:CONTACT_A]
    assert once[:CONTACT_B] == twice[:CONTACT_B]
    assert plain[CONTACT_A] == (*A, 2, 0) and once[CONTACT_A] == (*A, 2, 1)
    assert once[CONTACT_B] == (*B, 0, 0) and twice[CONTACT_B] == (*B, 0, 2)
    assert once[ONSET_MID][:3] == (198, -213, 1)
    assert twice[ONSET_END][:3] == (403, -414, 1)
    assert (once[ONSET_MID - 1][3], once[ONSET_MID + Q - 1][3]) == (0, 2)
    assert (twice[ONSET_END - 1][3], twice[ONSET_END + P - 1][3]) == (0, 5)
    assert word_at(twice, ONSET_END, P) == BLANK_WORD[106:] + BLANK_WORD[:106]
    word_at(once, ONSET_MID, Q)

    def cells(trace):
        return {obs[:2] for obs in trace}

    mid = certify(boards1, once, ONSET_MID, Q, cells(once[ONSET_MID:ONSET_MID + Q]))
    end = certify(boards2, twice, ONSET_END, P, cells(twice[ONSET_END:ONSET_END + P]))
    assert (mid, end) == (47, 36)
    print(f"Unshifted: 220 -> 244 at {ONSET_MID}, then 244 -> 220 at {ONSET_END} (phase 106).")
    print(f"First reads of the added cells: {CONTACT_A}, {CONTACT_B}.")
    print(f"Outgoing sweep comparisons: {mid}, {end}.")

    # Incoming periods and the downstream paths they must preserve.
    sweep1 = cells(twice[ANCHOR_A:ONSET_END + P])
    sweep2 = cells(twice[ANCHOR_B:ONSET_END + P])
    assert sweep2 <= sweep1
    cert1 = certify(boards0, plain, ANCHOR_A, P, sweep1)
    cert2 = certify(boards1, once, ANCHOR_B, Q, sweep2)
    # The original prefixes avoid every possible forward placement before
    # contact; this also covers copies of the incoming periods during delays.
    assert not any(on_ray(p, q) for p in cells(plain[:CONTACT_A]) for q in (A, B))
    assert not any(on_ray(p, B) for p in cells(once[:CONTACT_B]))
    print(f"Incoming enlarged-sweep comparisons: {cert1}, {cert2}.")

    def translate(observation, n):
        x, y, h, c = observation
        return (*shifted((x, y), n), h, c)

    for k, ell in ((1, 0), (0, 1), (20, 30), (100, 100)):
        delay = P*k + Q*ell
        a, b = shifted(A, k), shifted(B, k + ell)
        assert len(PORT_6 | {a: 1, b: 2}) == 8
        trace, boards = replay(PORT_6 | {a: 1, b: 2}, ONSET_END + P + delay,
                               (ONSET_END + delay, ONSET_END + P + delay))
        expected = plain[:ANCHOR_A]
        for n in range(k):
            expected += [translate(obs, n) for obs in plain[ANCHOR_A:CONTACT_A]]
        expected += [translate(obs, k) for obs in twice[ANCHOR_A:ANCHOR_B]]
        for n in range(k, k + ell):
            expected += [translate(obs, n) for obs in once[ANCHOR_B:CONTACT_B]]
        expected += [translate(obs, k + ell) for obs in twice[ANCHOR_B:]]
        assert trace == expected
        assert trace[CONTACT_A + P*k] == (*a, 2, 1)
        assert trace[CONTACT_B + delay] == (*b, 0, 2)
        t = ONSET_END + delay
        assert certify(boards, trace, t, P, cells(trace[t:t + P])) == end
        print(f"Delays ({k}, {ell}): contacts {CONTACT_A + P*k}, {CONTACT_B + delay}; restored at {t}.")


if __name__ == "__main__":
    run()
