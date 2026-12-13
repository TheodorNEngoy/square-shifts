"""Recalculate the certificate, then determine every shift for these four integers."""
from itertools import combinations
from math import isqrt

A = (119164, 1026256, 21437500, 132137500)
N = (1323465775625, 23894842160000, 65800285040000)
TABLE = (
    (122292769984, 1202397, 4900728, 8119272),
    (2554578250000, 1969275, 5142900, 8267700),
    (15746033050000, 4131525, 6296100, 9030300),
    (22000363000000, 4829475, 6774600, 9370200),
    (135606902200000, 11701725, 12629400, 14191800),
    (2832697656250000, 53235525, 53447100, 53837700),
)


def require(ok):
    if not ok:
        raise ArithmeticError("Certificate check failed")


def square(z):
    return z >= 0 and isqrt(z) ** 2 == z


def factors_up_to_root(number):
    """Enumerate each divisor pair once, including equal factors."""
    rem, divisors, p = number, [1], 2
    while p * p <= rem:
        if rem % p == 0:
            original, power = divisors[:], 1
            while rem % p == 0:
                power *= p
                rem //= p
                divisors.extend(d * power for d in original)
        p += 1
    if rem > 1:
        divisors += [d * rem for d in divisors]
    for d in sorted(divisors):
        if d * d <= number:
            yield d, number // d


def first_roots(delta):
    """Return every x >= 0 with y^2 - x^2 = delta for an integer y >= 0."""
    require(delta > 0)
    for u, v in factors_up_to_root(delta):
        if (u + v) % 2 == 0:
            yield (v - u) // 2


def main():
    require(0 < A[0] < A[1] < A[2] < A[3] and 0 < N[0] < N[1] < N[2])
    products = [x * y for x, y in combinations(A, 2)]
    require(len(products) == len(TABLE) == 6)
    for p, row in zip(products, TABLE):
        require(row[0] == p and len(row) == 4)
        for n, z in zip(N, row[1:]):
            require(z > 0 and z * z == p + n)
        print(*row)
    print("PASS. All 18 square identities.")

    # Each n gives y^2 - x^2 = a(c-b), using just ab and ac.
    # There is no cutoff on n. Test the remaining products directly.
    roots = list(first_roots(products[1] - products[0]))
    candidates = sorted(x*x - products[0] for x in roots)
    shifts = [n for n in candidates if all(square(p + n) for p in products)]
    require(len(candidates) == 384 and tuple(shifts) == N)
    print("All integer shifts for this quadruple from", len(candidates), "candidates:", shifts)

    # An integer e extending this fixed example for u and v would have
    # ae + u = x^2 and ae + v = y^2. Test both shifts against all entries.
    for u, v in combinations(N, 2):
        possible = []
        for x in first_roots(v - u):
            e, r = divmod(x*x - u, A[0])
            if r == 0 and e not in A and e != 0:
                if all(square(a*e + n) for a in A for n in (u, v)):
                    possible.append(e)
        require(possible == [])
        print("Additional nonzero integer entries for", u, "and", v, ":", possible)


if __name__ == "__main__":
    main()
