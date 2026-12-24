"""Evaluate the ball allowance at the final first hit for each start."""
from itertools import groupby
from score import RULES, records


def allowance(p, j):
    w = [0, 2, 4, 6, 3][p]
    return 350 + 98 * w * ((j + 50)**2 + 2450)


def final_hits():
    for p, (word, group) in enumerate(groupby(records(), lambda r: r[0])):
        assert word == RULES[p]
        _, m, t, _, b = list(group)[-1]
        j = max(range(1, m//2 + 1), key=lambda j: b[j] - allowance(p, j))
        yield word, m, t, j, b[j], allowance(p, j), b[j] - allowance(p, j)


if __name__ == "__main__":
    print("rule,m,t,j,ball,allowance,excess")
    for row in final_hits():
        print(*row, sep=",")
