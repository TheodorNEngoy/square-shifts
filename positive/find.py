"""Reconstruct the example using only the gap parameters and a denominator bound."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd, isqrt

D, F, K = 85215, 243423, 31


def rational_root(q):
    if q >= 0:
        r = Q(isqrt(q.numerator), isqrt(q.denominator))
        if r * r == q:
            return r


def squares(d, f, bound):
    """Collect x^2 where x=X/k>0 and x^2+d, x^2+f are rational squares."""
    values = []
    for k in range(1, bound + 1):
        h = k*k*d
        for p in range(1, isqrt(h) + 1):
            q, rem = divmod(h, p)
            if rem or p == q or (q-p) % 2:
                continue
            # p = Y-X, q = Y+X, giving Y^2-X^2=d*k^2.
            X = (q-p) // 2
            if gcd(X, k) == 1 and isqrt(X*X+k*k*f)**2 == X*X+k*k*f:
                values.append(Q(X, k)**2)
    return sorted(values)


def scale(entries, shifts):
    roots = [rational_root(a*b+n) for a, b in combinations(entries, 2) for n in shifts]
    if None in roots:
        raise ArithmeticError("Invalid rational reconstruction")
    L = 1
    for q in list(entries) + roots:
        L = L * q.denominator // gcd(L, q.denominator)
    nums = sorted(v*L for v in entries)
    ns = [u*L*L for u in shifts]
    if any(r.denominator != 1 for r in nums+ns):
        raise ArithmeticError("Nonintegral value after scaling")
    return tuple(map(int, nums)), tuple(map(int, ns))


def reconstruct(values):
    # Look for six DISTINCT pair products. For positive numbers the pair
    # with smallest and largest product must be opposite, and so on.
    for a, b, c, d, e, f in combinations(values, 6):
        den = a+f-b-e
        if not den:
            continue
        U = (a*f-b*e)/den
        if not 0 < U < a:
            continue
        h, r, s, S, R, H = (w-U for w in (a, b, c, d, e, f))
        if h*H != r*R or r*R != s*S:
            continue
        for t, T in ((s, S), (S, s)):
            A = rational_root(h*r/T)
            if A:
                entries = (A, h/A, r/A, t/A)
                if len(set(entries)) == 4:
                    yield scale(entries, (U, U+D, U+F))


if __name__ == "__main__":
    values = squares(D, F, K)
    print("Base roots:", *(rational_root(v) for v in values))
    solutions = sorted(set(reconstruct(values)))
    if not solutions:
        raise ArithmeticError("No solution")
    for entries, shifts in solutions:
        print("Numbers:", *entries)
        print("Shifts:", *shifts)
