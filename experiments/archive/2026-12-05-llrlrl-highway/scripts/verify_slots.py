# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Verify compatible pure and scattering slots for LLRLRL."""
from verify_scattering import A, B, CONTACT_A, CONTACT_B, ONSET_END, ONSET_MID, P, Q, PORT_6, certify, on_ray, replay, shifted, word_at
from verify_port import BLANK_WORD

if not __debug__:
    raise SystemExit("Run this verifier with Python assertions enabled.")

ENTRY = 22621
MIXED = (0, 1, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0)


def on_slot_ray(point, origin, stride, first=0):
    offset = point[0] - origin[0]
    return offset >= 2 * stride * first and offset % (2 * stride) == 0 and offset == origin[1] - point[1]


def translated(observations, n):
    return [(*shifted((x, y), n), h, c) for x, y, h, c in observations]


def aligned_differences(start, finish, stride, region):
    aligned = {shifted(p, -stride): c for p, c in finish.items()}
    checked = {p for p in start.keys() | aligned.keys() if region(p)}
    changed = {p: (start.get(p, 0), aligned.get(p, 0)) for p in checked
               if start.get(p, 0) != aligned.get(p, 0)}
    return len(checked), changed


def make_region(pure_period, slots, stride):
    period_cells = {observation[:2] for observation in pure_period}
    slot_cells = {observation[:2] for slot in slots for observation in slot}
    return lambda p: (any(on_ray(p, a) for a in period_cells)
                      or any(on_slot_ray(p, a, stride) for a in slot_cells))


def place(bits, stride, patch):
    seed = PORT_6.copy()
    for j, which in enumerate(bits):
        if which:
            for p, c in patch.items():
                q = shifted(p, stride * j)
                assert q not in seed
                seed[q] = c
    return seed


def verify_variant(removed, stride):
    second = shifted(B, -removed)
    patch = {A: 1, second: 2}
    contact = CONTACT_B - removed * Q
    onset = ONSET_END - removed * Q
    guarded_end = onset + P
    pure_end = ENTRY + stride * P
    pure, b0 = replay(PORT_6, pure_end + P, (ENTRY, ENTRY + P, pure_end))
    scatter, b1 = replay(PORT_6 | patch, guarded_end + P, (onset, guarded_end, guarded_end + P))
    once, _ = replay(PORT_6 | {A: 1}, contact)
    assert once[:contact] == scatter[:contact]
    assert once[contact] == (*second, 0, 0) and scatter[contact] == (*second, 0, 2)
    assert scatter[CONTACT_A] == (*A, 2, 1)
    assert (scatter[onset - 1][3], scatter[onset + P - 1][3]) == (0, 5)
    assert certify(b1, scatter, onset, P, {obs[:2] for obs in scatter[onset:onset + P]}) == 36
    assert pure[:ENTRY] == scatter[:ENTRY]
    pose = (197, -208, 1)
    assert pure[ENTRY][:3] == scatter[ENTRY][:3] == pose

    pure_period = pure[ENTRY:ENTRY + P]
    word = BLANK_WORD[106:] + BLANK_WORD[:106]
    assert word_at(pure, ENTRY, P) == word
    certify(b0, pure, ENTRY, P, {obs[:2] for obs in pure_period})
    assert word_at(pure, pure_end, P) == word_at(scatter, guarded_end, P) == word
    end_pose = (*shifted(pose[:2], stride), pose[2])
    assert pure[pure_end][:3] == scatter[guarded_end][:3] == end_pose

    slots = (pure[ENTRY:pure_end], scatter[ENTRY:guarded_end])
    assert tuple(map(len, slots)) == (22880 - removed * P, 25352 - removed * Q)
    region = make_region(pure_period, slots, stride)
    for finish in (b0[pure_end], b1[guarded_end]):
        assert aligned_differences(b0[ENTRY], finish, stride, region) == (38, {})
    assert not any(on_slot_ray(p, q, stride) for p in PORT_6 for q in patch)
    assert not on_ray(A, second) and not on_ray(second, A)
    assert not any(on_slot_ray(obs[:2], q, stride) for obs in pure[:ENTRY] for q in patch)
    assert not any(on_slot_ray(obs[:2], q, stride, first=1)
                   for slot in slots for obs in slot for q in patch)
    print(f"Second cell {second}: first read {contact}, restored at {onset}; "
          f"{contact - ONSET_MID} slow-word reads.")
    print(f"Slot displacement {shifted((0, 0), stride)}; durations {len(slots[0])} and "
          f"{len(slots[1])}; 38 comparisons each.")

    expected = pure[:ENTRY]
    for j, which in enumerate(MIXED):
        expected += translated(slots[which], stride * j)
    total = len(expected)
    assert total == ENTRY + 6 * (len(slots[0]) + len(slots[1]))
    for j in range(100):
        expected += translated(pure_period, stride * len(MIXED) + j)
    seed = place(MIXED, stride, patch)
    assert len(seed) == 18
    trace, _ = replay(seed, len(expected))
    assert trace[:-1] == expected
    assert trace[total][:3] == (*shifted(pose[:2], stride * len(MIXED)), pose[2])
    assert trace[-1][:3] == (*shifted(pose[:2], stride * len(MIXED) + 100), pose[2])
    print(f"12 mixed slots (18 coloured cells): {total} updates, then 100 pure periods.")

    short_stride = stride - 1
    short_slot = scatter[ENTRY:onset]
    short_region = make_region(pure_period, (pure[ENTRY:pure_end - P], short_slot), short_stride)
    _, changed = aligned_differences(b0[ENTRY], b1[onset], short_stride, short_region)
    assert changed == {(195, -210): (2, 0)}
    too_short = scatter[:onset] + translated(short_slot, short_stride)
    actual, _ = replay(place((1, 1), short_stride, patch), len(too_short) - 1)
    first_diff = next(i for i, (a, b) in enumerate(zip(too_short, actual)) if a != b)
    assert first_diff == onset + 468
    assert actual[first_diff][:3] == (*shifted((195, -210), short_stride), 3)
    print(f"Unguarded stride {shifted((0, 0), short_stride)}: one mismatched colour pair; "
          f"replay diverges at {first_diff}.")


if __name__ == "__main__":
    for removed, stride in ((99, 5), (100, 4), (0, 104)):
        verify_variant(removed, stride)
