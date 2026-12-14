"""Seeded, finite experiments on tightening a fixed bonus. All choices are synthetic."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, permutations
import json
from pathlib import Path

import oracle

VERSION = "incentives/v1"
FEATURES = ("higher_total", "higher_cost", "gap_below_bonus", "first_meets_low",
            "first_fails_high", "second_meets_high", "second_meets_low",
            "lower_own", "higher_supplier", "weight_above_half")
PILOT = dict(baseline=[80, 20], targets_pct=[3, 5], bonus=5,
             menu=[[82, 0, 1], [70, 30, 4]])
DESIGN = dict(fit=160, challenge_per_size=64, menu_sizes=[2, 3, 4],
              statement="A particular ordered pair must switch, still earn the bonus "
                        "and increase total emissions under every fixed tie order.",
              grammar=list(FEATURES), selection="shortest exact conjunction, then feature order")


def digest(value):
    text = json.dumps(value, sort_keys=True, separators=(",", ":"))
    return sha256(text.encode("utf-8")).hexdigest()


def sample(seed, phase, trial, n):
    """Domain-separated counter draws. Integer grids deliberately include ties."""
    key = f"{VERSION}/{seed}/{phase}/{trial}/{n}"
    values = iter(sha256(key.encode("ascii")).digest())

    def draw(lower, upper):
        return lower + next(values) % (upper - lower + 1)

    own, supplier = draw(50, 120), draw(5, 55)
    low = draw(1, 20)
    high = low + draw(1, 25)
    bonus = draw(1, 9)
    menu = [[own - draw(-12, 48), draw(0, 95), draw(0, 10)] for _ in range(n)]
    # Oversample the region where private costs and displaced emissions diverge.
    if trial % 2 == 0:
        menu[0] = [own - draw(-3, 20), draw(0, supplier), draw(0, 2)]
        menu[1] = [own - draw(19, 46), supplier + draw(5, 64), draw(1, 7)]
    return dict(baseline=[own, supplier], targets_pct=[low, high], bonus=bonus, menu=menu)


def probes(case):
    """Every equality and an interior representative of each intervening cell."""
    o, s = case["baseline"]
    points = {Q(0), Q(1)}
    for own, supplier, _ in case["menu"]:
        for target in case["targets_pct"]:
            slope = 100 * supplier - (100 - target) * s
            if slope:
                root = Q((100 - target) * o - 100 * own, slope)
                if 0 <= root <= 1:
                    points.add(root)
    edges = sorted(points)
    return sorted(points | {(a + b) / 2 for a, b in zip(edges, edges[1:])})


def features(case, w):
    o, s = case["baseline"]
    (a, b, c), (x, y, z) = case["menu"]
    first = 100 * (1 - Q(a + b*w, o + s*w))
    second = 100 * (1 - Q(x + y*w, o + s*w))
    low, high = case["targets_pct"]
    return (x+y > a+b, z > c, z-c < case["bonus"], first >= low, first < high,
            second >= high, second >= low, x < a, y > b, w > Q(1, 2))


def fit(cases):
    # Collapse duplicate feature vectors. Retain all observation counts.
    rows = Counter()
    for case in cases:
        for w in probes(case):
            rows[features(case, w), oracle.forced_pair(case, w) == (0, 1)] += 1
    positives = sum(count for (_, yes), count in rows.items() if yes)
    if not 0 < positives < sum(rows.values()):
        raise ArithmeticError("training lacks both outcomes")
    for length in range(len(FEATURES) + 1):
        winners = [ids for ids in combinations(range(len(FEATURES)), length)
                   if all(all(row[k] for k in ids) == yes for row, yes in rows)]
        if winners:
            return dict(rows=sum(rows.values()), positives=positives,
                        shortest_matches=len(winners),
                        selected=[FEATURES[k] for k in winners[0]])
    raise ArithmeticError("no exact fit in fixed grammar")


def pair_interval(case, i, j, *, screen_competitors=True):
    """Intersection of the exact eligibility and strict winner half-spaces."""
    menu = case["menu"]
    (a, b, c), (x, y, z) = menu[i], menu[j]
    floor = min(p[2] for p in menu) if screen_competitors else c
    if x+y <= a+b or z <= c or z >= floor + case["bonus"]:
        return None
    base_own, base_supply = case["baseline"]
    lo, hi, left, right = Q(0), Q(1), True, True
    for chosen, target in zip((i, j), case["targets_pct"], strict=True):
        for k, (own, supplier, cost) in enumerate(menu):
            if not screen_competitors and k not in (i, j):
                continue
            if cost > menu[chosen][2]:
                continue
            # Chosen must meet target. Any equally cheap or cheaper rival must miss it.
            strict = k != chosen
            sign = -1 if strict else 1
            intercept = sign * ((100-target)*base_own - 100*own)
            slope = sign * ((100-target)*base_supply - 100*supplier)
            if slope == 0:
                if intercept < 0 or (intercept == 0 and strict):
                    return None
                continue
            cut = Q(-intercept, slope)
            if slope > 0 and cut >= lo:
                left = (cut > lo or left) and not strict
                lo = cut
            if slope < 0 and cut <= hi:
                right = (cut < hi or right) and not strict
                hi = cut
    if lo > hi or (lo == hi and not (left and right)):
        return None
    return (lo, hi, left, right)


def contains(interval, w):
    if interval is None:
        return False
    lo, hi, left, right = interval
    return (w > lo or (left and w == lo)) and (w < hi or (right and w == hi))


def describe(interval):
    if interval is None:
        return None
    lo, hi, left, right = interval
    return ("[" if left else "(") + str(lo) + ", " + str(hi) + ("]" if right else ")")


def controls():
    baseline = dict(baseline=[80, 20], targets_pct=[15, 25], bonus=5,
                    menu=[[68, 20, 1], [50, 65, 4]])
    tie = dict(baseline, bonus=3)
    loss = dict(baseline, targets_pct=[12, 13], menu=[[68, 20, 3], [80, 20, 0]])
    checks = {
        "fixed_interval": describe(pair_interval(PILOT, 0, 1)) == "[22/97, 6/19)",
        "left_closed": oracle.forced_pair(PILOT, Q(22, 97)) == (0, 1),
        "right_open": oracle.forced_pair(PILOT, Q(6, 19)) is None,
        "interior_only": [oracle.forced_pair(PILOT, w) for w in (0, Q(1, 4), 1)]
                         == [None, (0, 1), None],
        "boardroom": oracle.forced_pair(baseline, 0) == (0, 1),
        "tie": len(oracle.outcomes(tie, 0)) == 2 and pair_interval(tie, 0, 1) is None,
        "loss_despite_full_coverage": oracle.outcomes(loss, 1) == {(0, 1, True, False)}
                                      and pair_interval(loss, 0, 1) is None,
    }
    if not all(checks.values()):
        raise ArithmeticError(checks)
    return checks


def inspect_challenges(seed, rule, seen):
    counts = Counter()
    examples = {}
    log = []
    indices = [FEATURES.index(k) for k in rule["selected"]]
    for n in DESIGN["menu_sizes"]:
        for trial in range(DESIGN["challenge_per_size"]):
            case = sample(seed, "challenge", trial, n)
            fingerprint = digest(case)
            if fingerprint in seen:
                raise ArithmeticError("duplicate menu across experiment")
            seen.add(fingerprint)
            exact, naive = {}, {}
            for i, j in permutations(range(n), 2):
                exact[i, j] = pair_interval(case, i, j)
                naive[i, j] = pair_interval(case, i, j, screen_competitors=False)
            counts["menus"] += 1
            observations = []
            for w in probes(case):
                counts["weights"] += 1
                actual = oracle.forced_pair(case, w)
                hits = [pair for pair, span in exact.items() if contains(span, w)]
                observations.append([str(w), actual, hits])
                snap = {"inputs": case, "trial": trial, "weight": str(w),
                        "observed_pair": actual}
                if hits != ([actual] if actual else []):
                    counts["interval_errors"] += 1
                    examples.setdefault("interval_error", {**snap, "predicted": hits})
                if actual:
                    counts["paid_reversals"] += 1
                    span = exact[actual]
                    if span and span[0] > 0 and span[1] < 1:
                        counts["interior_reversals"] += 1
                        examples.setdefault("interior", {**snap, "interval": describe(span)})
                if n == 2:
                    row = features(case, w)
                    guess = all(row[k] for k in indices)
                    counts["rule_rows"] += 1
                    counts["rule_positives"] += int(actual == (0, 1))
                    if guess != (actual == (0, 1)):
                        counts["rule_errors"] += 1
                        examples.setdefault("rule_error", {**snap, "predicted": guess})
                else:
                    for pair, span in naive.items():
                        if contains(span, w) and actual != pair:
                            counts["pair_only_false_positives"] += 1
                            examples.setdefault("ignored_rival", {**snap, "naive_pair": pair,
                                                                  "naive_interval": describe(span)})
            log.append([fingerprint, observations])
    for key in ("rule_errors", "interval_errors", "paid_reversals", "interior_reversals",
                "pair_only_false_positives"):
        counts.setdefault(key, 0)
    return dict(counts=dict(counts), first_examples=examples, trial_digest=digest(log))


def run(seed):
    if type(seed) is not int or not 0 <= seed < 2**63:
        raise ValueError("seed must be an integer in [0, 2^63)")
    design_digest = digest(DESIGN)
    fit_cases = [sample(seed, "fit", i, 2) for i in range(DESIGN["fit"])]
    rule = fit(fit_cases)
    seen = {digest(c) for c in fit_cases}
    if len(seen) != len(fit_cases):
        raise ArithmeticError("duplicate training menu")
    locked = digest(rule)
    held = inspect_challenges(seed, rule, seen)
    if digest(DESIGN) != design_digest or digest(rule) != locked:
        raise ArithmeticError("protocol or candidate changed during evaluation")
    scores = held["counts"]
    status = ("implementation_disagreement" if scores["interval_errors"] else
              "candidate_refuted" if scores["rule_errors"] else
              "finite_checks_only" if 0 < scores["rule_positives"] < scores["rule_rows"]
              else "inconclusive")
    return {"protocol": VERSION, "seed": seed, "design": DESIGN, "design_digest": design_digest, "rule_digest": locked,
            "input_type": "synthetic", "rule": rule, "fit_digest": digest(fit_cases),
            "challenge": held, "controls": controls(), "status": status,
            "novelty": "unassessed", "empirical_status": "no_observations",
            "source_sha256": {p.name: sha256(p.read_bytes()).hexdigest() for p in
                              (Path(__file__), Path(oracle.__file__))}}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", required=True, type=int)
    args = parser.parse_args()
    try:
        result = run(args.seed)
    except (ArithmeticError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, sort_keys=True, indent=2))
    if result["status"] == "implementation_disagreement":
        raise SystemExit(2)
