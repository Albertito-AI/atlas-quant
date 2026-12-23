"""Exact finite menus. CPython 3.11+, no external data. Seed 20261223, no draws."""
from bisect import bisect_left
from collections import defaultdict
from fractions import Fraction as F
from itertools import product, permutations

assert __debug__
probs = [F(0), F(1,4), F(1,2), F(3,4), F(4,5), F(9,10), F(99,100), F(1)]
targets = (3,5)
def pay(o,s,t,w):
    return 5 * (100*(o+w*s) <= (100-t)*(80+20*w))

def gross(project,p,average=False):
    o,s,_=project
    if average:
        return tuple(pay(o,s,t,p+(1-p)/4) for t in targets)
    return tuple(p*pay(o,s,t,1)+(1-p)*pay(o,s,t,F(1,4)) for t in targets)

def count(p,mincost,u,average=False):
    # Group by both payments and cost, then count lower physical totals by binary search.
    groups=defaultdict(list)
    for a in product(range(70,91),range(31),range(mincost,6)):
        groups[(*gross(a,p,average),a[2])].append(a[0]+a[1])
    for v in groups.values():
        v.sort()
    expected=certain=0
    for (x,y,c),low in groups.items():
        if x-c<=u:
            continue
        for (v,w,d),high in groups.items():
            if w-d<=u or not y-w<c-d<x-v:
                continue
            n=sum(bisect_left(low,h) for h in high)
            expected+=n
            if x==w==5:
                certain+=n
    return expected,certain

def forced(menu,p,u=0,average=False):
    # Choice before the draw. Option zero is exit. Project indices start at one.
    cash=[gross(a,p,average) for a in menu]
    net=[[u]+[v[t]-a[2] for v,a in zip(cash,menu)] for t in range(2)]
    return all(tuple(max(order,key=row.__getitem__) for row in net)==(1,2)
               for order in permutations(range(len(menu)+1)))

print('p minimum_cost exit expected certain mean')
for p in probs:
    for c,u in product((0,1),repeat=2):
        x,y=count(p,c,u)
        m,z=count(p,c,u,True)
        assert m==z and y<=x
        if p>=F(4,5):
            assert y==0
            if c or u:
                assert x==0
        print(p,c,u,x,y,m)
        if c==u==0 and p.denominator in (1,2,4):
            assert (x,m)==[(27850,27850),(39831,22570),(31538,12770),
                           (22176,2650),(0,0)][int(p*4)]

for p in probs:
    a=(80,5,1)
    b=(75,15,2)
    assert forced([a,b],p)==(p<F(4,5))
    assert not forced([a,b,(70,0,1)],p)
    assert not forced([a,b],p,3)
    delta=5*(1-p)/2
    assert forced([a,(75,15,1+delta)],p)==(p<1)
    # Rare full failure of a supplier-heavy option. Positive expected payment only.
    zero=[(80,16,0),(75,23,0)]
    assert forced(zero,p)==(F(1,2)<p<1)
    assert not forced(zero,p,1) if p>=F(4,5) else True

for menu,want in [([(80,16,1),(75,23,2)],True), ([(79,15,1),(75,20,2)],False)]:
    assert forced(menu,F(1,2))==want
    assert forced(menu,F(1,2),average=True)!=want
print('All priority, exit, rival, boundary and substitution controls passed.')
