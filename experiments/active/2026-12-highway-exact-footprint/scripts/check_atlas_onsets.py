"""Check the credited P308 and P2788 blank-start onset fixtures using Method B."""
import json
from pathlib import Path

from hwy import method_b, plan_from_board, run


def check(case):
    rule, period = case["rule"], case["period"]
    dx, dy = case["drift"]
    path, pose, colour = case["onsets"]
    start = path - 1
    x0, y0 = case["top_left"]
    board = {(x0+x, y0+y): int(digit, 16)
             for y, row in enumerate(case["rows"])
             for x, digit in enumerate(row) if digit != "0"}
    ant = tuple(case["last_failed"][0][0][:3])
    _, _, trace = run(rule, board, ant, colour-start+period+1)

    # The finite prefix bridges the blank-start boundary to the certified suffix.
    failures = [[], [], []]
    for i in range(colour-start+1):
        x, y, h, c = trace[i]
        xx, yy, hh, cc = trace[i+period]
        moved = (xx-x, yy-y) == (dx, dy)
        for errors, agrees in zip(failures, (moved, moved and hh==h, moved and hh==h and cc==c)):
            if not agrees:
                errors.append(i)
    for errors, first, pair in zip(failures, (path, pose, colour), case["last_failed"], strict=True):
        last = max(errors)
        assert start + last + 1 == first
        assert [list(trace[last]), list(trace[last+period])] == pair

    for t in sorted({path, pose, colour-1, colour}):
        grid, head, _ = run(rule, board, ant, t-start)
        plan = plan_from_board(rule, grid, head, period)
        assert tuple(plan["v"]) == (dx, dy)
        result = method_b(rule, grid, plan)
        # Method B requires the incoming heading to close even for ok_position.
        assert (result["ok_position"], result["ok_colour"]) == (t >= pose, t >= colour)
    print(f'{rule}: P{period} path={path} pose={pose} colour={colour}')


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without Python -O")
    data = Path(__file__).resolve().parents[1] / "results" / "atlas_onsets.json"
    cases = json.loads(data.read_text())
    assert [case["period"] for case in cases] == [308, 2788]
    for case in cases:
        check(case)
