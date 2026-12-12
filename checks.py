"""Arithmetic checks for Distinct shifts to squares. Run python3 -IB checks.py.
This checks finite identities. It does not check the applications of Vojta's conjecture.
"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm
from pathlib import Path
import csv
ROOT=Path(__file__).resolve().parent
ST=Counter()
def require(ok,why):
    if not ok: raise ArithmeticError(why)
def is_square(x): return x>=0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator
def root(x):
    require(is_square(x),'expected nonnegative rational square')
    return F(isqrt(x.numerator),isqrt(x.denominator))
def bden(x):
    require(is_square(x.denominator),'square denominator')
    return isqrt(x.denominator)
def largest_square_root(n):
    g=1;j=2
    while j*j<=n:
        while n%(j*j)==0:g*=j;n//=j*j
        j=3 if j==2 else j+2
    return g
def supported_by(n,m):
    n,m=abs(n),abs(m)
    require(n*m>0,'supports use nonzero numbers')
    while (p:=gcd(n,m))>1:n//=p
    return n==1
def ht(x):
    return max(abs(x.numerator),x.denominator)
def cubic(x,d,e):
    return x*(x+d)*(x+e)
def ratio(x,d,e,g):
    a,b,c=(root(x+i) for i in [0,d,e])
    q=(b-a)/(c-a)
    bq=(b+a)/(c+a)
    require(q*bq==F(d,e),'conjugate ratio')
    z=max((q,bq),key=ht)
    require(z and z!=1 and d!=z*e,'ratio exclusions')
    delta=(d-e*z)/(z*(z-1))
    require(is_square(delta) and delta in ((c-a)**2,(c+a)**2),'difference square')
    require(x==(e*z*z-d)**2/(4*z*(z-1)*(d-e*z)),'recovery of X')
    A,B=z.numerator,z.denominator
    support=abs(A*B*(A-B))
    require(supported_by(support,g*d*e*(e-d)),'support of a ratio')
    h=gcd(d,e);d0,e0=d//h,e//h
    require(ht(F(d,e))<=ht(z)**2,'primitive height')
    require(B*(d0*B-e0*A)*A*(A-B)%h==0,'kernel divides product')
    require(e<=4*ht(z)**8,'uniform height inequality')
    require(support<=2*ht(z)**3,'support weight inequality')
    ST['rational ratios']+=1; ST['zero initial square']+=a==0
    ST['negative chosen ratio']+=z<0
    ST['second ratio chosen']+=z!=q
    return z
def pair(d,e,g,P,Q):
    sx,x,v,r=P; sy,y,w,t=Q
    n=abs(sx-sy)
    L=lcm(r,t);c=gcd(r,t)
    m=n//((g//L)**2)
    require(L*c==r*t and g%L==0 and n==m*(g//L)**2 and abs(x-y)*L*L==m>0,'gap reduction')
    require(supported_by(g,n*L),'support of the common scaling')
    ST['pairs']+=1
    ST['equal bases']+=r==t
    ST['unequal bases']+=r!=t
    ST['common factor in both bases']+=c>1
    ST['pair involving torsion']+=not v or not w
    ST['pairs with a negative shift']+=min(sx,sy)<0
    S=(x+y)*(x*y+d*e)+2*(d+e)*x*y
    lead=(x-y)**2
    tail=(x*y-d*e)**2
    require(S*S-4*cubic(x,d,e)*cubic(y,d,e)==lead*tail,'polynomial identity')
    scale=(r*t)**4
    require(all((z*scale).denominator==1 for z in (lead,2*S,tail)),'cleared coefficients')
    require(lead*scale==(m*c*c)**2,'leading coefficient')
    sums=[]
    for sign in (-1,1):
        slope=(v-sign*w)/(x-y)
        X=slope*slope-x-y-d-e
        Y=slope*(x-X)-v
        require(cubic(X,d,e)==Y*Y and X==(S-2*sign*v*w)/lead,'signed group law')
        require(lead*X*X-2*S*X+tail==0,'quadratic in additions')
        sums.append(X)
        ST['signed additions']+=1
    u,v=map(bden,sums)
    require((m*c*c)%(u*v)==0,'product of both denominator bases')
    require(sums[0]*sums[1]*lead==tail and (sums[0]+sums[1])*lead==2*S,'multiplicities')
    ST['repeated roots']+=sums[0]==sums[1]
    ST['strict divisibility']+=m*c*c>u*v
    ST['equality in divisibility']+=m*c*c==u*v
def verify(u,v,w,values):
    require(u<v<w,'ordered offsets')
    g=largest_square_root(gcd(v-u,w-u))
    d,e=(v-u)//(g*g),(w-u)//(g*g)
    require(largest_square_root(gcd(d,e))==1,'normalization')
    ab=[];ratios=set()
    for s in sorted(values):
        x=F(u+s,g*g);Y=root(cubic(x,d,e));r=bden(x)
        require(g%r==0,'common denominator')
        ab.append((s,x,Y,r))
        if all(is_square(x+y) for y in [0,d,e]):
            z=ratio(x,d,e,g)
            require(z not in ratios,'injectivity')
            ratios.add(z)
        if Y:
            for a,b,c in [(0,d,e),(d,0,e),(e,0,d)]:
                # Translation by (-a,0) gives X' + a = (b-a)(c-a)/(X+a).
                X=(Y/(x+a))**2-x+a-d-e
                require((X+a)*(x+a)==(b-a)*(c-a),'translation by two-torsion')
                ST['torsion translations']+=1
        ST['abscissas']+=1
    for P,Q in combinations(ab,2):pair(d,e,g,P,Q)
def table():
    P=ROOT/'examples.tsv'
    if not P.exists():P=ROOT.parent/'release'/'examples.tsv'
    by_k=defaultdict(set);row={};total=0
    with P.open() as f:
        for t in csv.DictReader(f,delimiter='\t'):
            k,a,b,c,m,n,x,y,z=map(int,t.values())
            require(0<a<b<c and n!=0 and (x*x,y*y,z*z)==(a*b+n,a*c+n,b*c+n),'integer roots')
            require(row.setdefault(k,(a,b,c,m))==(a,b,c,m) and n not in by_k[k],'unique')
            by_k[k].add(n);total+=1
    require(total==441 and set(row)==set(range(11,32)),'table range')
    for k in sorted(row):
        a,b,c,m=row[k]
        require(min(map(abs,by_k[k]))==m and len(by_k[k])==k,'table contents')
        verify(a*b,a*c,b*c,by_k[k]|{0})
    print('21 examples, 441 nonzero shifts and 1323 integer square equations')
    print('Including shift 0 as a product square',dict(ST))
def small():
    ST.clear()
    for d,e in combinations(range(1,36),2):
        xs=[x for x in range(-e,301) if is_square(cubic(x,d,e))]
        for f in (1,12,25):
            verify(0,f*f*d,f*f*e,[x*f*f for x in xs])
    print('Signed examples and scalings',dict(ST))
    for name in ['zero initial square','pairs with a negative shift','pair involving torsion','repeated roots','strict divisibility','equality in divisibility','equal bases','unequal bases','second ratio chosen']:
        require(ST[name]>0,'missing test '+name)
def ratio_family():
    ST.clear()
    for a,b,c in combinations(range(0,40),3):
        d0,e0=b*b-a*a,c*c-a*a
        g=largest_square_root(gcd(d0,e0))
        d,e=d0//g**2,e0//g**2
        ratio(F(a*a,g*g),d,e,g)
    print('All ordered triples of distinct nonnegative roots below 40',dict(ST))
if __name__=='__main__':
    table();small();ratio_family()
    print('PASS')
