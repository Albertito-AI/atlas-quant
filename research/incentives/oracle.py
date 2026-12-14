"""Independent exhaustive choice oracle for small synthetic menus."""
from itertools import permutations


def outcomes(case, weight):
    """Enumerate both decisions using each fixed total priority order.

    Return the project indices and bonus eligibility at the two targets.
    All comparisons use scaled integer levels, with no division or interval code.
    """
    x, y = weight.numerator, weight.denominator
    own, suppliers = case["baseline"]
    reference = own * y + suppliers * x
    menu = case["menu"]
    levels = [100 * (y * o + x * s) for o, s, _ in menu]
    payoffs = []
    for target in case["targets_pct"]:
        limit = (100 - target) * reference
        payoffs.append([((case["bonus"] if z <= limit else 0) - row[2], z <= limit)
                        for z, row in zip(levels, menu, strict=True)])
    results = set()
    for order in permutations(range(len(menu))):
        low, high = (max(order, key=lambda k: scores[k][0]) for scores in payoffs)
        results.add((low, high, payoffs[0][low][1], payoffs[1][high][1]))
    return results


def forced_pair(case, weight):
    """Only a unique transition under every priority counts."""
    options = outcomes(case, weight)
    if len(options) != 1:
        return None
    i, j, low_paid, high_paid = options.pop()
    totals = [own + supplier for own, supplier, _ in case["menu"]]
    if low_paid and high_paid and totals[j] > totals[i]:
        return (i, j)
    return None
