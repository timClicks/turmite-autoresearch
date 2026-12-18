# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
"""Recover constraints on initially coloured sites from positions alone."""
from verify_slots import A, B, ENTRY, PORT_6, on_slot_ray, replay, shifted

if not __debug__:
    raise SystemExit("Enable assertions.")


def departures(points, site):
    """Positive cross product is clockwise because south is positive."""
    turns = []
    for t in range(ENTRY, len(points) - 1):
        x, y = points[t]
        if (x, y) != site:
            continue
        a, b = points[t - 1]
        c, d = points[t + 1]
        cross = (x-a)*(d-y) - (y-b)*(c-x)
        assert abs(cross) == 1
        turns.append((t - ENTRY, "R" if cross > 0 else "L"))
    return turns


def check():
    second = shifted(B, -100)
    patch = {A: 1, second: 2}
    assert (second[0] - A[0]) % 8 != 0
    for slow, duration in ((False, 880), (True, 952)):
        trace, _ = replay(PORT_6 | (patch if slow else {}), ENTRY + duration)
        points = [row[:2] for row in trace]
        assert points[ENTRY] == (197, -208) and points[-1] == (205, -216)
        for site in patch:
            assert not any(on_slot_ray(p, site, 4) for p in points[:ENTRY])
            assert not any(on_slot_ray(p, site, 4, first=1) for p in points[ENTRY:-1])
            visits = departures(points, site)
            possible = [c for c in range(6)
                        if all("LLRLRL"[(c+i) % 6] == turn
                               for i, (_, turn) in enumerate(visits))]
            print("slow" if slow else "pure", site, visits, possible)
            assert (patch[site] if slow else 0) in possible
            assert possible == ([0] if not slow else [1] if site == A else [2, 4])
            if slow:
                assert 0 not in possible
                assert "".join(turn for _, turn in visits).startswith("LR" if site == A else "R")


if __name__ == "__main__":
    check()
