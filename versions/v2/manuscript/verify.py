"""Exact orbit tables for the two-variable rule. Python 3, standard library."""
from itertools import product


def evolve(word, cyclic, x, y):
    n = len(word)
    values = {"0": 0, "1": 1, "x": x, "y": y}
    live = {i for i, ch in enumerate(word) if values[ch]}
    for t in range(6):
        yield live
        if t == 5:
            break
        def bit(i):
            return (i % n if cyclic else i) in live
        sites = range(n) if cyclic else range(-2*(t+1), n+t+1)
        live = {i for i in sites if not bit(i-1)
                and ((bit(i) and not bit(i+1)) or bit(i+2))}


def table(word, cyclic, sites):
    orbits = [evolve(word, cyclic, x, y) for x, y in product(range(2), repeat=2)]
    return [[sum(1 << k for k, live in enumerate(states) if i in live)
             for i in sites] for states in zip(*orbits)]


ring = table("xy001", True, range(5))
line = table("1xy001xy001001", False, range(14))
assert table("xy001"*4, False, range(5, 10)) == ring
for label, rows in [("ring", ring), ("line", line)]:
    print(label)
    for t, row in enumerate(rows):
        print(t, " ".join(format(x, "X") for x in row))
    print("distinct", len(set(sum(rows, []))))
    assert set(sum(rows, [])) == set(range(16))

for word, horizon, expected in [
        ("x0y11101", 3, "013578ACEF"), ("1xy001", 2, "02345ABCDF")]:
    sites = range(-2*horizon, len(word)+horizon)
    rows = table(word, False, sites)[:horizon+1]
    print(word, "from site", sites.start)
    for t, row in enumerate(rows):
        print(t, "".join(format(x, "X") for x in row))
    digits = "".join(format(x, "X") for x in sorted(set(sum(rows, []))))
    assert digits == expected
    print("distinct", len(digits), digits)

