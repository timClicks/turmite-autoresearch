"""Verify shared Langton RL highway JSON with the existing exact footprint test."""
import argparse
import json
from pathlib import Path

from hwy import method_b, plan_from_board, run

PERIOD = 104


def point(pair):
    """Atlas east/north -> repository east/south, including the drift."""
    if not isinstance(pair, list) or len(pair) != 2 or any(type(i) is not int for i in pair):
        raise ValueError("expected a pair of integer coordinates")
    return pair[0], -pair[1]


def check(cert):
    """Return the earliest position and pose onsets, in completed moves."""
    if not isinstance(cert, dict) or not {"ant", "heading", "black", "T", "shift"} <= cert.keys():
        raise ValueError("expected ant, heading, black, T and shift")
    t, h = cert["T"], cert["heading"]
    if type(t) is not int or t < 0 or type(h) is not int or not 0 <= h < 4:
        raise ValueError("expected nonnegative integer T and heading 0..3")
    pose = (*point(cert["ant"]), h)
    drift = point(cert["shift"])
    if any(abs(d) != 2 for d in drift):
        raise ValueError("expected a diagonal shift of two cells on each axis")
    if not isinstance(cert["black"], list):
        raise ValueError("expected a list of black cells")
    board = {point(p): 1 for p in cert["black"]}
    if len(board) != len(cert["black"]):
        raise ValueError("duplicate black cell")

    # Compare every departure i < T with i+104, retaining one period across
    # chunks so a late certificate need not hold the whole transient in memory.
    tail = []
    path = pose_onset = 0
    for start in range(0, t, 65536):
        board, pose, block = run("RL", board, pose, min(65536, t - start))
        block = tail + block
        path, pose_onset = advance(block, start - len(tail), drift, path, pose_onset)
        tail = block[-PERIOD:]

    plan = plan_from_board("RL", board, pose, PERIOD)
    if plan["v"] != drift or not plan["closes"]:
        raise ValueError("pose does not repeat with the declared shift at T")
    if not method_b("RL", board, plan)["ok_colour"]:
        raise ValueError("future reads contradict the proposed highway")

    # The certificate covers i >= T. The last 104 prefix comparisons
    # straddle T, so include the certified period in the finite replay.
    _, _, first = run("RL", board, pose, PERIOD)
    return advance(tail + first, t - len(tail), drift, path, pose_onset)


def advance(trace, start, drift, path, pose_onset):
    for i, ((x, y, h, c), (xx, yy, hh, cc)) in enumerate(zip(trace, trace[PERIOD:]), start):
        if (xx - x, yy - y) != drift:
            path = pose_onset = i + 1
        elif (hh, cc) != (h, c):
            # For RL equal consecutive headings force equal read colours.
            pose_onset = i + 1
    return path, pose_onset


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    for source in args.files:
        try:
            path, pose = check(json.loads(source.read_text(encoding="utf-8")))
        except (OSError, ValueError) as error:
            parser.error(f"{source}: {error}")
        print(f"{source}: P104 position={path} pose={pose}")
