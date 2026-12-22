"""Independent literal rank insertions into a fully named tree. No external dependencies."""
from collections import Counter
from itertools import product
import json
N=Counter()
def trees(n):
    for lo in product(*(range(n+1-d) for d in range(1,n+1))):
        E=[(u,u+d)for d,u in enumerate(lo,1)]
        deg=Counter(i for e in E for i in e)
        if len(deg)<n+1:continue
        T={0}
        while True:
            W=T|{a for e in E if T.intersection(e) for a in e}
            if W==T:break
            T=W
        if len(T)==n+1:
            yield E,deg

def options(Q,E,p,inner):
    # Q is the current list of immutable names in order. p is a name.
    for t in range(int(inner),len(Q)+1-int(inner)):
        S=Q[:t]+[len(Q)]+Q[t:]
        rank=dict(zip(S,range(len(S))))
        F=E+[(p,len(Q))]
        if sorted(abs(rank[u]-rank[v])for u,v in F)==list(range(1,len(S))):
            yield S,F,rank,t

def scan(Q,E,U,base,prices,word,fold,rem,locks=()):
    if not rem:return
    n=base
    for i,p in enumerate(U):
        if word[-3:]==[i]*3:continue
        for S,F,r,t in options(Q,E,p,True):
            N['steps']+=1
            z=len(Q)
            g=sum(x<n for x in S[:t])
            D=sum((a<g)==(b<g) for a,b in E[:n-1])
            pure=word+[i]
            assert len(pure)==z-n+1
            # All hypotheses use T=len(current prefix) wherever possible
            T=len(pure)
            assert D==sum(abs(r[a]-r[b])<abs(r[p]-t) for a,b in E[:n-1])
            if p<n:
                isfold=False
            else:
                f=E[p-1][0]
                isfold=min(r[f],r[p])<t<max(r[f],r[p])
                if f>=n and isfold and fold[p-n]:
                    N['double_fold']+=1
                    assert min(prices[p-n],prices[f-n],D)<=T
                if D>T:
                    N['high_continuation']+=1
                    if not isfold:
                        N['high_escape']+=1
                        assert prices[p-n]<D
                        helper=[b for b in range(p+1,z)
                                if min(t,r[p])<r[b]<max(t,r[p]) and min(r[b],r[E[b-1][0]])<t<max(r[b],r[E[b-1][0]])]
                        assert helper
                        for b in helper:
                            assert b in U and prices[b-n]==D
                        locks=locks+((z,D),)
            newlocks=tuple((v,d)for v,d in locks if v<=z and d>T)
            for v,d in newlocks:
                assert D>=d and z-v<=5
                N['lock_lifetime_'+str(z-v)]+=1
            V=list(U);V[i]=z
            scan(S,F,V,n,prices+[D],pure,fold+[isfold],rem-1,newlocks)
            if newlocks and newlocks[-1][0]==z:
                locks=locks[:-1]

def test_pins(Q,E,U,hist,rem):
    # all three actual arm lengths >=2
    r=dict(zip(Q,range(len(Q))))
    cuts=[t for t in range(1,len(Q)) if all((r[a]<t)!=(r[b]<t) for a,b in E)]
    N['pin_inputs']+=1
    for i,p in enumerate(U):
        if r[p] in (0,len(Q)-1) or any(r[p]in (t-1,t) for t in cuts):
            N['eligible']+=1
            assert all(j==i or hist.count(j)<=3 for j in range(3))
    for k in range(3):
        m=[hist.count(i) for i in range(3) if i!=k]
        assert min(m)<=8*hist.count(k)+11
    if not rem:return
    for i,p in enumerate(U):
        for S,F,_,_ in options(Q,E,p,False):
            V=list(U);V[i]=len(Q)
            test_pins(S,F,V,hist+[i],rem-1)
if __name__=='__main__':
    if not __debug__: raise RuntimeError("Please enable Python assertions")
    for n in range(3,10):
        for E,deg in trees(n):
            if max(deg.values())!=3 or list(deg.values()).count(3)!=1:continue
            x=next(i for i,v in deg.items()if v==3)
            U=sorted(i for i,v in deg.items()if v==1)
            if x*2>n:continue
            N['tripods']+=1
            scan(list(range(n+1)),E,U,n+1,[],[],[],7 if n<=7 else 5)
            if not any(x in e and any(u in e for u in U)for e in E):
                N['long_tripods']+=1
                test_pins(list(range(n+1)),E,U,[],6 if n<=8 else 4)
    tripod=N.copy()
    N.clear()
    # More general base K, three live anchors. This exercises Section 5 without
    # asserting it must occur on tripod bases.
    for n in (21,27,33):
        E=[(0,i)for i in range(1,n+1)]
        for q in range(1,n):
            scan(list(range(n+1)),E,[0,q,n],n+1,[],[],[],9)
            N['star_bases']+=1
    assert N['high_escape'] and N['lock_lifetime_1']
    print(json.dumps(dict(tripods=tripod,stars=N),indent=2))
