"""Finite checks for 'Twelve black squares suffice ...', using only the paper.
Run with Python 3.9 or newer. No external libraries or data files are needed.
"""

from collections import defaultdict
from itertools import product

SEED = [
    (-2, 1),
    (1, 9),
    (1, 11),
    (2, -11),
    (2, -3),
    (2, 0),
    (2, 11),
    (3, -10),
    (4, 10),
    (9, -2),
    (9, 4),
    (11, -1),
]
A = [6, 4, 8, 6, 3, 6, 4, 6, 5, 5, 7, 6, 5, 6, 4, 6]
LENGTHS = [69, 76, 69, 32, 203, 44, 211, 44, 181, 44, 181, 32, 211, 76, 203, 76]
CUTS = [(-19, 18), (-13, 19)]
EAST, NORTH = (1, 0), (0, 1)


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def advance(z, h, turn):
    a, b = h
    dx, dy = (-b, a) if turn == "L" else (b, -a)
    return (z[0] + dx, z[1] + dy), (dx, dy)


def replay():
    black = set(SEED)
    require(len(black) == len(SEED) == 12, "initial board")
    z, h = (0, 0), NORTH
    turns, read = [], set()
    for t in range(17393 + 4536):
        if t == 17393:
            require((z, h) == ((33, 4), EAST), "start of Q0")
            before = black.copy()
        turn = "L" if z in black else "R"
        if t >= 17393:
            turns.append(turn)
            read.add(z)
        black.symmetric_difference_update([z])
        z, h = advance(z, h, turn)
    require((z, h) == ((37, 4), EAST), "end of Q0")
    return "".join(turns), read, before, black


def decode(turns):
    v = turns[:32]
    w = []
    t = 0
    for a, n in zip(A, LENGTHS):
        require(turns[t : t + 32 * a] == v * a, "decomposition")
        t += 32 * a
        w.append(turns[t : t + n])
        t += n
    require(t == len(turns) == 4536 and len(w) == 16, "length")
    require(v[6] == "L" and w[0][6] == "R", "seventh turns")
    z, h = (0, 0), EAST
    for turn in v:
        z, h = advance(z, h, turn)
    require((z, h) == ((0, 4), EAST), "displacement of V")
    return v, w


def sites(m, v, w):
    # Prescribed walk, ignoring board colours. Label each position in V
    # within its run by the same label for every copy of V in that run.
    groups = defaultdict(set)
    z, h = (33 + 4 * m, 4), EAST
    for i, a in enumerate(A):
        for j in range(a + m):
            for r, turn in enumerate(v):
                groups[i, "V", r].add(z)
                z, h = advance(z, h, turn)
        for r, turn in enumerate(w[i]):
            groups[i, "W", r].add(z)
            z, h = advance(z, h, turn)
    require((z, h) == ((37 + 4 * m, 4), EAST), "lap endpoint")
    return groups


def fold(z):
    return tuple(
        t + 4 if t < lo else t - 4 if t >= hi else t for t, (lo, hi) in zip(z, CUTS)
    )


def pullback(points):
    # The only possible preimages of coordinate t are t-4, t, and t+4.
    return {
        (x + i, y + j)
        for x, y in points
        for i, j in product((-4, 0, 4), repeat=2)
        if fold((x + i, y + j)) == (x, y)
    }


def main():
    turns, read, before, after = replay()
    v, w = decode(turns)
    e0, e1 = sites(0, v, w), sites(1, v, w)
    require(e0.keys() == e1.keys(), "labels")
    require(len(e0) == 16 * 32 + sum(LENGTHS), "label count")
    require(set().union(*e0.values()) == read, "footprint")
    for label in e0:
        require(pullback(e0[label]) == e1[label], f"fold at {label}")
    print("E1 = preimage(E0) for all", len(e0), "labels.")
    delta = after ^ pullback(before)
    cover = set()
    for z in delta:
        z = fold(z)
        while z not in cover:
            cover.add(z)
            z = fold(z)
    require((len(delta), len(cover), len(read)) == (283, 361, 1600), "counts")
    require(cover.isdisjoint(read), "future discrepancy")
    print("|D| = 283, |S| = 361, |R0| = 1600, |S intersection R0| = 0.")
    print("PASS. These finite checks support the induction in the note.")


if __name__ == "__main__":
    main()
