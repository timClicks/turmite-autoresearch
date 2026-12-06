# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Verify compatible pure and scattering slots for LLRLRL."""
from verify_scattering import A, B, ONSET_END, P, PORT_6, certify, on_ray, replay, shifted, word_at
from verify_port import BLANK_WORD

ENTRY = 22621
CYCLES = 104
GUARDED_END = ONSET_END + P
PATCH = {A: 1, B: 2}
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


def place(bits, stride):
    seed = PORT_6.copy()
    for j, which in enumerate(bits):
        if which:
            for p, c in PATCH.items():
                q = shifted(p, stride * j)
                assert q not in seed
                seed[q] = c
    return seed


def run():
    pure_end = ENTRY + CYCLES * P
    pure, b0 = replay(PORT_6, pure_end + P, (ENTRY, ENTRY + P, pure_end))
    scatter, b1 = replay(PORT_6 | PATCH, GUARDED_END + P, (ONSET_END, GUARDED_END))
    assert pure[:ENTRY] == scatter[:ENTRY]
    pose = (197, -208, 1)
    assert pure[ENTRY][:3] == scatter[ENTRY][:3] == pose

    pure_period = pure[ENTRY:ENTRY + P]
    word = BLANK_WORD[106:] + BLANK_WORD[:106]
    assert word_at(pure, ENTRY, P) == word
    certify(b0, pure, ENTRY, P, {obs[:2] for obs in pure_period})
    assert word_at(pure, pure_end, P) == word_at(scatter, GUARDED_END, P) == word
    end_pose = (*shifted(pose[:2], CYCLES), pose[2])
    assert pure[pure_end][:3] == scatter[GUARDED_END][:3] == end_pose

    slots = (pure[ENTRY:pure_end], scatter[ENTRY:GUARDED_END])
    assert tuple(map(len, slots)) == (22880, 25352)
    region = make_region(pure_period, slots, CYCLES)
    for finish in (b0[pure_end], b1[GUARDED_END]):
        assert aligned_differences(b0[ENTRY], finish, CYCLES, region) == (38, {})
    assert not any(on_slot_ray(p, q, CYCLES) for p in PORT_6 for q in PATCH)
    assert not on_ray(A, B) and not on_ray(B, A)
    assert not any(on_slot_ray(obs[:2], q, CYCLES) for obs in pure[:ENTRY] for q in PATCH)
    assert not any(on_slot_ray(obs[:2], q, CYCLES, first=1)
                   for slot in slots for obs in slot for q in PATCH)
    print("Slot displacement (208, -208); durations 22880 and 25352; 38 comparisons each.")

    expected = pure[:ENTRY]
    for j, which in enumerate(MIXED):
        expected += translated(slots[which], CYCLES * j)
    total = len(expected)
    assert total == 312013
    for j in range(100):
        expected += translated(pure_period, CYCLES * len(MIXED) + j)
    seed = place(MIXED, CYCLES)
    assert len(seed) == 18
    trace, _ = replay(seed, len(expected))
    assert trace[:-1] == expected
    assert trace[total][:3] == (2693, -2704, 1)
    assert trace[-1][:3] == (*shifted(pose[:2], CYCLES * len(MIXED) + 100), pose[2])
    print("12 mixed slots (18 coloured cells): 312013 updates, then 100 pure periods.")

    short_stride = CYCLES - 1
    short_slot = scatter[ENTRY:ONSET_END]
    short_region = make_region(pure_period, (pure[ENTRY:pure_end - P], short_slot), short_stride)
    _, changed = aligned_differences(b0[ENTRY], b1[ONSET_END], short_stride, short_region)
    assert changed == {(195, -210): (2, 0)}
    too_short = scatter[:ONSET_END] + translated(short_slot, short_stride)
    actual, _ = replay(place((1, 1), short_stride), len(too_short) - 1)
    first_diff = next(i for i, (a, b) in enumerate(zip(too_short, actual)) if a != b)
    assert first_diff == 48221 and actual[first_diff][:3] == (401, -416, 3)
    print("Unguarded stride (206, -206): one mismatched colour pair; replay diverges at 48221.")


if __name__ == "__main__":
    run()
