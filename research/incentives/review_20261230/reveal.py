"""Fictional menus. Deterministic extremum search. Seed 20261230. Python 3.11+."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from collections import defaultdict,Counter

assert __debug__
points=list(product(range(70,91),range(31)))
def eligible(o,s):
    return (o+s<=97,o+s<=95,4*o+s<=329,4*o+s<=323)

def pairs(u):
    # Choose the quarter winner X then Y, with X cleaner.
    d=Counter()
    for o,s in points:
        if not (324<=4*o+s<=329 and o+s<=95):
            continue
        for a,b in points:
            if 4*a+b<=323 and a+b>o+s:
                d[a+b-o-s]+=1
    k=sum(1 for a,b in combinations(range(1,6),2) if b<5-u)
    print('exit',u,'physical',sum(d.values()),'price pairs',k,'total',sum(d.values())*k)
    assert sum(d.values())==2601 and k==(6 if u==0 else 3)
    return sorted((v,n*k) for v,n in d.items())

def extrema(u,mincost):
    # A type records four qualification bits and a price. One representative
    # per endpoint of its physical total interval suffices for a fractional maximum.
    ends=defaultdict(list)
    for o,s in points:
        for c in range(mincost,5-u):
            ends[eligible(o,s),c].append((o+s,o,s,c))
    ranges={k:sorted({min(v),max(v)}) for k,v in ends.items()}
    best={}
    examples={}
    # Each state is full loose, full tight, light loose, light tight.
    roles=[[k for k in ends if k[0][j]] for j in range(4)]
    for keys in product(*roles):
        z,w,x,y=keys
        if z==w or x==y: continue
        menu=list(dict.fromkeys(keys))
        if any(other[0][j] and other[1]<=a[1]
               for j,a in enumerate(keys) for other in menu if other!=a):
            continue
        for choice in product(*(ranges[k] for k in menu)):
            pick=dict(zip(menu,choice))
            a,b,c,d=(pick[r][0] for r in keys)
            if a<=b or d<=c: continue
            threshold=F(d-c,d-c+a-b)
            size=len(menu)
            if threshold>best.get(size,0):
                best[size]=threshold
                examples[size]=[pick[r][1:] for r in keys]
    for n in sorted(best):
        print('exit',u,'mincost',mincost,'winners',n,'threshold',best[n],examples[n])
    return best

def winners(menu,u,p,revealed=True):
    # Direct contract, exit at index zero. Every fixed priority is tried.
    def net(a,t,d):
        o,s,c=a
        return 5*(100*(d*o+s)<=(100-t)*(d*80+20))-c
    scores=[]
    for d in (1,4):
        for t in (3,5):
            scores.append([u]+[net(a,t,d) for a in menu])
    if not revealed:
        scores=[[p*a+(1-p)*b for a,b in zip(scores[i],scores[i+2])] for i in range(2)]
    return {tuple(max(order,key=v.__getitem__) for v in scores)
            for order in permutations(range(len(menu)+1))}

for u in (0,1):
    print('increments',pairs(u))
    for low in (0,1):
        expected={3:F(8,9)}
        if u+low<=1: expected[4]=F(22,23)
        else: expected[4]=F(7,8)
        assert extrema(u,low)==expected

original=[(80,5,1),(75,15,2)]
for p in [F(0),F(1,2),F(4,5),F(99,100),F(1)]:
    assert winners(original,0,p)=={(1,1,1,2)}
    print('p',p,'expected change',5*(1-p),'before disclosure',sorted(winners(original,0,p,False)))
assert winners(original,0,F(4,5),False)=={(1,1),(1,2)}
assert winners(original,0,F(99,100),False)=={(1,1)}
assert len(winners(original,3,0))==2
assert len(winners([(80,5,1),(75,15,1)],0,0))==2

three=[(82,14,1),(77,18,2),(73,30,3)]
four=[(82,14,1),(82,13,2),(81,0,3),(73,30,4)]
for u in (0,1):
    assert winners(three,u,0)=={(1,2,2,3)}
assert winners(four,0,0)=={(1,2,3,4)}
assert winners(four,1,0)=={(1,2,3,4),(1,2,3,0)}
assert winners([(o,s,c-1) for o,s,c in four],1,0)=={(1,2,3,4)}
print('All priority and timing checks passed')
tight=[(78,18,1),(78,17,3),(76,20,2),(73,30,3)]
assert winners(tight,1,0)=={(1,2,3,4)}
print('Four different winners at exit 1, positive costs, confirmed')
