"""Exact enumeration of all distinct, unordered project pairs."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from random import Random

SEED = 20261230
ps = (Fraction(0), Fraction(1,2), Fraction(4,5), Fraction(99,100), Fraction(1))
states = (Fraction(1), Fraction(1,4))
targets = (3,5)

def payoffs(o,s,c):
    return tuple((5 if 100*(o + w*s) <= (100-t)*(80+20*w) else 0) - c
                 for w in states for t in targets)

def count():
    projects = list(product(range(70,91), range(31), range(1,6)))
    Random(SEED).shuffle(projects)
    data = [(o+s, payoffs(o,s,c)) for o,s,c in projects]
    hist = {0:Counter(), 1:Counter()}
    tested = 0
    for (x,a), (y,b) in combinations(data,2):
        tested += 1
        chosen = []
        floor = 5
        for first,second in zip(a,b):
            if first == second or max(first,second) <= 0:
                break
            chosen.append(x if first > second else y)
            floor = min(floor, max(first,second))
        else:
            h3,h5,l3,l5 = chosen
            change = h5-h3,l5-l3
            for u in hist:
                if floor > u:
                    hist[u][change] += 1
    assert tested == len(data)*(len(data)-1)//2
    print('pairs', tested)
    for u,counts in hist.items():
        print('u',u,'valid',sum(counts.values()),'unchanged',counts[0,0])
        for p in ps:
            print('p',p, 'positive',sum(n for (h,l),n in counts.items() if p*h+(1-p)*l>0))
        assert all(h<=0 and (l<=0 or h==0) for h,l in counts)
        print('positive low-state increments', sorted((l,n) for (h,l),n in counts.items() if l>0))

if __name__ == '__main__':
    count()
