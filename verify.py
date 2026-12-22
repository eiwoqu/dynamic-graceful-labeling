"""Replay two paid boundaries and every named leaf deletion in the example."""
import json
from collections import deque
from pathlib import Path

if not __debug__:
    raise RuntimeError("Please enable assertions")

x = (-1, 0)


def parent(v):
    i, j = v
    return (i, j - 1) if j > 1 else x


def check(order, lengths):
    ranks = {v: i for i, v in enumerate(order)}
    members = {(i, j) for i, n in enumerate(lengths) for j in range(1, n + 1)}
    assert len(order) == len(ranks) and set(ranks) == members | {x}
    diffs = sorted(abs(ranks[v] - ranks[parent(v)]) for v in members)
    assert diffs == list(range(1, len(order)))


def make_order(lengths, i, labels):
    a, b = [j for j in range(3) if j != i]
    core = [(a, k) for k in range(lengths[a], 0, -1)] + [x]
    core += [(b, k) for k in range(1, lengths[b] + 1)]
    assert sorted(labels) == list(range(len(core))) and labels[lengths[a]] == 0
    assert sorted(abs(s - t) for s, t in zip(labels, labels[1:])) == list(range(1, len(core)))
    result = deque(v for _, v in sorted(zip(labels, core)))
    for j in range(1, lengths[i] + 1):
        (result.append if j % 2 else result.appendleft)((i, j))
    check(result, lengths)
    return result


def replay():
    paths = json.loads(Path(__file__).with_name("paths.json").read_text())
    assert len(paths) == 3
    C = 40
    B = 1860 + 18*C
    A = 3612 + 4*(B+C+1)
    assert (A, B, C) == (14096, 2580, 40)
    lengths = [A+2, B+2, C+2]
    previous = None
    paid = removed = 0
    for i, labels in enumerate(paths):
        order = make_order(lengths, i, labels)
        if previous is not None:
            # This replaces the order on the last deletion of the preceding batch.
            paid += (previous != order)
        while lengths[i] > 2:
            leaf = (i, lengths[i])
            if order[0] == leaf:
                assert order[-1] == parent(leaf)
                order.popleft()
            else:
                assert order[-1] == leaf and order[0] == parent(leaf)
                order.pop()
            # Deleting one extreme removes the maximum and leaves all other
            # differences unchanged. No reconstruction of the order is needed.
            lengths[i] -= 1
            removed += 1
        check(order, lengths)
        previous = order
    assert lengths == [2, 2, 2] and removed == 16716 and paid == 2
    print(f"initial edges = {removed+sum(lengths)}, deletions = {removed}, paid = {paid}")


if __name__ == "__main__":
    replay()
