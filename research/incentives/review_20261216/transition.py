"""Synthetic two-date comparisons. Payoffs in money, emissions in physical units."""
from collections import Counter
from fractions import Fraction as F
from itertools import product

Q = F(1, 4)
D = [(3, Q), (5, Q), (3, 1), (5, 1)]
rows = tuple(product(range(70, 91), range(31)))


def passes(row, policy):
    own, supply = row[:2]
    target, weight = policy
    return own + weight*supply <= F(100-target,100)*(80+weight*20)


def census(first, second, outside):
    # Count ordered physical pairs by eligibility at the two endpoints.
    table = {r: (passes(r, first), passes(r, second)) for r in rows}
    groups = Counter((table[y][0], table[x][1]) for x in rows if table[x][0]
                     for y in rows if table[y][1] and sum(y)>sum(x))
    total = Counter()
    for (also_y, also_x), n in groups.items():
        for a,b in product(range(6), repeat=2):
            if 5-a > max(outside,5*also_y-b) and 5-b > max(outside,5*also_x-a):
                total['more' if b>a else 'less' if b<a else 'equal'] += n
    return dict(total)


def choice(menu, policy, outside=0):
    paid = [passes(r,policy) for r in menu]
    u = [5*e-r[2] for r,e in zip(menu,paid)] + [outside]
    return ''.join(k for k,v in zip('ABC'[:len(menu)]+'O',u) if v==max(u))


def check():
    for i,j in [(0,1),(2,3),(0,3),(0,2),(1,3),(3,0)]:
        print(i,j, [census(D[i],D[j],u) for u in (0,1)])
    for i,j,want in [(0,1,{'more':27850}), (2,3,{}), (0,3,{'less':188240})]:
        if census(D[i],D[j],0) != want:
            raise ValueError('blind comparison')
    a,b = (79,10,3),(85,6,1)
    for menu,u,want in [
            ([a,b],0,['A','O','B','B']),
            ([a,b],2,['AO','O','B','B']),
            ([a,(85,6,3)],0,['A','O','AB','AB']),
            ([a,(85,6,4)],0,['A','O','A','A']),
            ([a,b,(87,9,0)],0,["A","CO","C","B"]),
            ([a,b,(70,0,0)],0,['C','C','C','C']),
            ([(82,0,1),(70,30,4)],0,['A','B','A','A'])]:
        got = [choice(menu,d,u) for d in D]
        print(menu,'outside',u,'winners',got)
        if got != want:
            raise ValueError(want)
    # Boundary tests including equality and a time-varying cost confound.
    if not passes((85,10),D[3]) or passes((85,11),D[3]):
        raise ValueError('inclusive cap')
    if choice([a,(85,6,4)],D[2])!='A' or choice([a,b],D[3])!='B':
        raise ValueError('cost confound')
    print('Cost change 4 to 1 at full coverage permits A to B')


if __name__ == '__main__':
    check()
