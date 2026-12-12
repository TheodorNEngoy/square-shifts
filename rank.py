"""Lower bound for the rank by the two square-class maps, via Legendre symbols.
For a split cubic Y²=X(X+d)(X+e), the two maps at the roots 0,-d
are homomorphisms to Q*/Q*². At a root, replace the zero factor
by the product of the other two factors. E(Q)/2E(Q) has dimension r+2.
The input abscissas have been translated and, for Elkies, scaled by 4.
Source for both starting curves: https://web.math.pmf.unizg.hr/~duje/tors/z2z2.html
"""
from math import isqrt
from fractions import Fraction as Q
from pathlib import Path
def check(value, why):
    if not value:raise ArithmeticError(why)
def verify(path):
    lines=Path(path).read_text().splitlines()
    d,e=map(int,lines[0].split());check(0<d<e,'unordered differences')
    xs=[Q(a) for a in lines[1:]]+[Q(0),Q(-d)]
    check(len(set(xs))==len(xs)==17,'incomplete or repeated points')
    rows=[]
    for x in xs:
        z=x*(x+d)*(x+e)
        check(z>=0 and isqrt(z.numerator)**2==z.numerator and isqrt(z.denominator)**2==z.denominator,'nonsquare ordinate')
        # Use representatives in Z* by multiplying each rational by a square.
        rows.append([a.numerator*a.denominator for a in [x if x else Q(d*e),x+d if x!=-d else Q(-d*(e-d))]])
    basis={};used=[]
    for p in range(3,10001,2):
        if any(p%j==0 for j in range(3,isqrt(p)+1,2)):continue
        for col in [0,1]:
            if any(row[col]%p==0 for row in rows):continue
            v=sum((pow(row[col],(p-1)//2,p)==p-1)<<i for i,row in enumerate(rows))
            while v:
                pivot=v.bit_length()-1
                if pivot not in basis:
                    basis[pivot]=v;used.append((p,col));break
                v^=basis[pivot]
            if len(basis)==17:break
        if len(basis)==17:break
    print(Path(path).name,'independent columns',len(basis),'rank at least',len(basis)-2,used)
    return len(basis)
if __name__=='__main__':
    import sys
    paths=sys.argv[1:] or [Path(__file__).with_name(n+'.txt') for n in ('elkies','li')]
    for name in paths:
        if verify(name)!=17:raise SystemExit('Incomplete independence check')

