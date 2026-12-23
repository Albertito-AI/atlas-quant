"""Python 3 stdlib. Exact scores in quarter units. No network or file inputs."""
from itertools import product, permutations
from collections import Counter
from random import Random

SEED = 20261223
projects = list(product(range(70,91), range(31), range(6)))
Random(SEED).shuffle(projects)
orders = list(permutations(range(3)))
def bonus(o,s,t,k,mean):
    if mean:
        return 20 * (100*(16*o+(4+3*k)*s) <= (100-t)*(16*80+20*(4+3*k)))
    return 5*(k*(o+s<=100-t)+(4-k)*(4*o+s<=(329 if t==3 else 323)))
def count(k,mean=False):
    groups=Counter()
    for o,s,c in projects:
        x,y=(bonus(o,s,t,k,mean)-4*c for t in (3,5))
        groups[o+s,x,y]+=1
    return sum(na*nb for (pa,x,y),na in groups.items() if x>0
               for (pb,v,w),nb in groups.items() if pb>pa and w>0 and x>v and w>y)
def verify(k):
    # Independent direct legal test at both weights, all six priority orders.
    scores=Counter()
    for o,s,c in projects:
        def score(t):
            return 5*sum(n for n,d in [(k,1),(4-k,4)]
                         if 100*(d*o+s)<=(100-t)*(80*d+20))-4*c
        scores[o+s,score(3),score(5)]+=1
    def forced(x,y,v,w):
        return all(max(order,key=(x,v,0).__getitem__)==0 and
                   max(order,key=(y,w,0).__getitem__)==1 for order in orders)
    cache={}
    total=0
    for (pa,x,y),na in scores.items():
        for (pb,v,w),nb in scores.items():
            if pb<=pa: continue
            key=(x,y,v,w)
            if key not in cache: cache[key]=forced(*key)
            total+=na*nb*cache[key]
    return total
print('p numerator /4, lottery, mean')
for k in range(5):
    n=count(k)
    assert n==verify(k)
    print(k,n,count(k,True))
for pair in [((80,16,1),(75,23,2)), ((79,15,1),(75,20,2))]:
    print(pair)
    for mean in [False,True]:
        print('mean' if mean else 'lottery',
              [[bonus(o,s,t,2,mean)-4*c for o,s,c in pair]+[0] for t in (3,5)])
