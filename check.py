"""Finite regression tests for Section 1. No external dependencies."""
from fractions import Fraction as Q
from itertools import accumulate, combinations

C = {0, 1, 4}


def admissible(a):
    if not a or a[0] <= 0 or any(i >= j for i, j in zip(a, a[1:])):
        return False
    targets = set(a)
    for i, v in enumerate(a):
        total = v
        for j in range(i + 1, len(a)):
            total += a[j]
            if total > a[-1]:
                break
            if total in targets:
                return False
    return True


def invariant(a):
    return admissible(a) and a[0] == 1 and all(s % 5 in C for s in accumulate(a))


def mass(a):
    return sum((Q(1, v) for v in a), Q(0))


def splice(old, b, U, Y):
    assert invariant(old) and sum(old) * 2 <= U and 100 <= U <= Y
    assert admissible(b) and U <= b[0] <= b[-1] <= Y
    u = Q(U)
    start = end = 0
    while start < len(b):
        while end < len(b) and b[end] < 5*u/4:
            end += 1
        if end - start > 3*Y/u:
            break
        start = end
        u *= Q(5, 4)
    out = old.copy()
    if start < len(b):
        g = -int(-(3*u) // 1)
        g += (-sum(old)-g) % 5
        out.append(g)
        h = -int((-2*Y) // u)
        assert end-start >= h+1
        e = 0
        for i, v in enumerate(b[start:], 1):
            f = 0 if i <= h else (-1)**(i-h-1)
            out.append(5*v + f-e)
            e = f
    assert invariant(out) and out[-1] <= 5*Y+2
    assert mass(out[len(old):]) >= mass(b)/5 - Q(3*Y, U*U)
    return out


if __name__ == "__main__":
    count = 0
    for old in ([1], [1, 3], [1, 4]):
        for n in range(1, 11):
            for subset in combinations(range(100, 110), n):
                splice(old, list(subset), 100, 110)
                count += 1
    print("Exhaustive subset and prefix cases:", count)
    a = [1]
    for _ in range(4):
        U = max(101, 2*sum(a)+1)
        base = (5*U+3)//4
        a = splice(a, [U] + list(range(base, base+18)) + [2*U+3], U, 3*U)
    print("Four successive splices:", len(a), "terms")
    # Include separated cells with nontrivial internal sums.
    b = list(range(1000, 1150))
    for v in range(2000, 7001, 37):
        if admissible(b+[v]):
            b.append(v)
    print("Multi-cell test:", len(splice([1], b, 1000, 7000)), "terms")

