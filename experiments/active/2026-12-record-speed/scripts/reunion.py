"""Which first shared departure produces different turns after reunion?"""
import hashlib
import json

from single_mark import Ant, HERE, PORT, ideal, pose


def replay(rule, start, saved):
    original = Ant(rule, *start)
    for _ in range(saved["entry_time"]):
        original.step()
    assert list(pose(original)) == saved["entry"]
    copy = Ant(rule, original.cells, original.pos, original.h)
    assert copy.cells.pop(tuple(saved["mark"])) == saved["colour"]
    split = saved["changed_update"]
    for _ in range(saved["entry_time"], split):
        assert original.step() == copy.step()
    pair = original, copy
    # Independent check on both branches via visit counts and complex rotations.
    directions = (-1j, 1, 1j, -1)
    histories = []
    for ant in pair:
        counts = ant.cells.copy()
        p, v = complex(*ant.pos), directions[ant.h]
        trace = []
        for _ in range(split, saved["end"]):
            q = (int(p.real), int(p.imag))
            c = counts.get(q, 0) % len(rule)
            trace.append((q, directions.index(v), c))
            counts[q] = c+1
            v *= 1j if rule[c] == "R" else -1j
            p += v
        histories.append(trace)
    matches = [i for i, (x, y) in enumerate(zip(*histories)) if i and x[:2] == y[:2]]
    assert matches[0]-1 == saved["first_match"]
    meet = matches[0]
    for _ in range(meet):
        for ant in pair:
            ant.step()
    assert pose(original) == pose(copy)
    rear = histories[0][meet-1][0]
    assert rear == histories[1][meet-1][0]
    assert complex(*rear) + directions[original.h] == complex(*original.pos)
    boards = [ant.cells.copy() for ant in pair]
    colours = [b.get(rear, 0) for b in boards]
    assert colours[0] != colours[1]
    reunion = pose(original)
    shared = []
    for i in range(meet, saved["end"]-split):
        assert pose(original) == pose(copy)
        site = original.pos
        reads = [ant.step()[2] for ant in pair]
        assert reads == [tr[i][2] for tr in histories]
        assert all(site == tr[i][0] for tr in histories)
        turns = "".join(rule[c] for c in reads)
        shared.append(dict(update=split+i, site=site, reads=reads, turns=turns))
        if turns[0] != turns[1]:
            assert original.pos != copy.pos
            break
    else:
        raise AssertionError("No second split observed")

    def restore(q):
        board = boards[1].copy()
        board[q] = boards[0].get(q, 0)
        patched = Ant(rule, board, reunion[:2], reunion[2])
        for j in range(len(shared)):
            patched.step()
            if pose(patched) != (*histories[0][meet+j+1][0], histories[0][meet+j+1][1]):
                return split+meet+j
        return None

    assert restore(site) is None
    return dict(reunion=reunion, rear=rear, rear_colours=colours, shared=shared,
                split_on_rear=site == rear, first_split_if_rear_restored=restore(rear),
                split_site_visits_before_reunion=[
                    [split+j for j, row in enumerate(tr[:meet]) if row[0] == site]
                    for tr in histories])


if __name__ == "__main__":
    raw = (HERE/"results/single_mark.json").read_bytes()
    saved = json.loads(raw)
    result = {"input_sha256": hashlib.sha256(raw).hexdigest()}
    for rule, start in [("LLRLRL", (PORT, (0, 0), 0)), ("RLRLLL", ideal())]:
        result[rule] = replay(rule, start, saved[rule])
        print(rule, result[rule])
    data = (json.dumps(result, indent=2, sort_keys=True)+"\n").encode()
    out = HERE/"results/reunion.json"
    if out.exists():
        assert out.read_bytes() == data
    else:
        with out.open("xb") as f:
            f.write(data)
