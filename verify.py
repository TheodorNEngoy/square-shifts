"""Integer-only reproduction of the finite examples, with no third-party dependencies.
Run python3 verify.py from any working directory. All nine columns of examples.tsv
are plain integers. A missing or repeated offset, wrong root, wrong minimum, or
missed extra solution within the stated complete list is treated as an error.
"""
import csv, math, pathlib, sys

def require(ok,msg):
    if not ok:raise ValueError(msg)

def divisors(n):
    p=2;out=[1]
    while p*p<=n:
        if n%p==0:
            base=out.copy();power=1
            while n%p==0:
                n//=p;power*=p
                out.extend(power*k for k in base)
        p=3 if p==2 else p+2
    if n>1:out+= [n*k for k in out]
    return out

def all_shifts(a,b,c):
    """Use the second gap Z²-X²=b(c-a), independent of the generator's first gap."""
    require(0<a<b<c,'unordered triple')
    E=b*(c-a); D=a*(c-b)
    out={}
    # i=Z-X, j=Z+X. Both nonnegative roots. The case X=0 is included.
    for i in divisors(E):
        j=E//i
        if i>j or (i+j)%2:continue
        X,Z=(j-i)//2,(j+i)//2
        Y=math.isqrt(X*X+D)
        n=X*X-a*b
        if n!=0 and Y*Y==X*X+D:out[n]=(X,Y,Z)
    return out

def read(path):
    with open(path,encoding='ascii',newline='') as f:
        reader=csv.reader(f,delimiter='\t')
        require(next(reader)==['k','a','b','c','smallest_abs','n','root_ab','root_ac','root_bc'],'invalid headers')
        grouped={}
        for fields in reader:
            k,a,b,c,m,n,x,y,z=map(int,fields)
            require(n!=0 and min(x,y,z)>=0,'zero shift or negative root')
            require((a*b+n,a*c+n,b*c+n)==(x*x,y*y,z*z),f'bad square at k={k}, n={n}')
            key,seen=grouped.setdefault(k,((a,b,c,m),{}))
            require(key==(a,b,c,m) and n not in seen,'changed triple or repeated shift')
            seen[n]=(x,y,z)
    return grouped
def verify(path):
    data=read(path);count=0;cache={}
    require(set(data)==set(range(11,32)),'expected exactly the rows 11 through 31')
    for k,((a,b,c,m),seen) in sorted(data.items()):
        require(len(seen)>=k and min(map(abs,seen))==m,'count or minimum mismatch')
        if (a,b,c) not in cache: cache[a,b,c]=all_shifts(a,b,c)
        require(seen==cache[a,b,c],f'incomplete list for {a,b,c}')
        count+=len(seen)
        print(f'k={k:2d}   {len(seen):2d} shifts    min |n| = {m:>15,d}    {a}, {b}, {c}')
    print(f'PASS | {len(data)} rows, {count} listed shifts with {3*count} square equations. All lists complete for their triples.')
if __name__=='__main__':
    verify(pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).resolve().with_name('examples.tsv'))

