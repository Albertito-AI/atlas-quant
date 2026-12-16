"""Frozen before execution. Python stdlib only, integer comparisons.
Seed 20261216. All ordered pairs in [70,90] x [0,30] x [0,5].
Outside participates in all six common priority orders.
"""
from itertools import permutations, product
from random import Random
SEED = 20261216
PROJECTS = list(product(range(70,91), range(31), range(6)))
Random(SEED).shuffle(PROJECTS)  # traversal only
ORDERS = list(permutations(range(3)))
def qualifies(p,t,d):
    o,s,_ = p
    return 100*(d*o+s) <= (100-t)*(80*d+20)
def count(d,e):
    rows = [(x,x[0]+x[1],qualifies(x,3,d),qualifies(x,5,e)) for x in PROJECTS]
    n = direct = 0
    physical = set()
    witness = None
    for x,a,u,v in rows:
        for y,b,r,s in rows:
            if b<=a or not u or not s: continue
            c,f=x[2],y[2]
            strict = c<5 and f<5 and (not r or c<f) and (not v or f<c)
            # Direct selection under each common priority, including outside.
            U=(5-c,5*r-f,0)
            V=(5*v-c,5-f,0)
            forced=all(max(order,key=U.__getitem__)==0 and max(order,key=V.__getitem__)==1
                       for order in ORDERS)
            assert strict==forced
            if (d,e)==(4,1):
                assert forced == (4*y[0]+y[1]>=330 and f<c<5)
            n += strict
            direct += forced
            if forced:
                physical.add((x[:2],y[:2]))
                if witness is None: witness=(x,y)
    print('denominators',d,e,'physical',len(physical),'strict',n,'direct',direct,'first',witness)
if __name__=='__main__':
    for ds in ((4,1),(1,1),(4,4)): count(*ds)
