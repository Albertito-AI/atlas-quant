"""Finite regressions, adversarial mutations and a separate small-grid check."""
from fractions import Fraction as Q
from itertools import permutations, product
import unittest
from unittest.mock import patch

import discover as d
import oracle


class IncentiveTests(unittest.TestCase):
    def test_controls_and_rational_boundaries(self):
        self.assertTrue(all(d.controls().values()))
        region = d.pair_interval(d.PILOT, 0, 1)
        self.assertEqual(region, (Q(22, 97), Q(6, 19), True, False))
        for numerator in range(1001):
            w = Q(numerator, 1000)
            self.assertEqual(d.contains(region, w), 227 <= numerator <= 315)
            self.assertEqual(oracle.forced_pair(d.PILOT, w) == (0, 1),
                             227 <= numerator <= 315)

    def test_fixed_priority(self):
        equal = dict(d.PILOT, menu=[[10, 20, 1], [10, 24, 1]])
        self.assertEqual(oracle.outcomes(equal, 0),
                         {(0, 0, True, True), (1, 1, True, True)})

    def test_ignored_rival_blocks_switch(self):
        case = dict(d.PILOT, menu=d.PILOT["menu"] + [[40, 0, 0]])
        self.assertTrue(d.contains(d.pair_interval(case, 0, 1, screen_competitors=False), Q(1, 4)))
        self.assertIsNone(d.pair_interval(case, 0, 1))
        self.assertIsNone(oracle.forced_pair(case, Q(1, 4)))

    def test_small_grid(self):
        # Exactly 2,430 comparisons. Include a zero bonus and constant eligibility.
        for costs, bonus, third in product(product(range(3), repeat=3), range(3),
                                           [(0, 0), (8, 2), (6, 5)]):
            menu = [[o, s, c] for (o, s), c in zip([(7, 0), (4, 5), third], costs)]
            case = dict(menu=menu, baseline=[8, 2], targets_pct=[10, 30], bonus=bonus)
            spans = {pair: d.pair_interval(case, *pair) for pair in permutations(range(3), 2)}
            for w in (Q(k, 9) for k in range(10)):
                hits = [p for p, span in spans.items() if d.contains(span, w)]
                pair = oracle.forced_pair(case, w)
                self.assertEqual(hits, [pair] if pair else [])

    def test_empty_signal_fails_closed(self):
        with self.assertRaises(ArithmeticError):
            d.fit([dict(d.PILOT, bonus=0)])

    def test_adversarial_rule_and_checker(self):
        forged = {"selected": []}
        rec = d.inspect_challenges(3, forged, set())
        self.assertGreater(rec["counts"]["rule_errors"], 0)
        with patch.object(d, "pair_interval", return_value=None):
            with self.assertRaises(ArithmeticError):
                d.controls()
            rec = d.inspect_challenges(3, forged, set())
            self.assertGreater(rec["counts"]["interval_errors"], 0)

    def test_record(self):
        record = d.run(20261214)
        self.assertEqual(record, d.run(20261214))
        self.assertEqual(record["rule"]["selected"], list(d.FEATURES[:6]))
        self.assertEqual(record["challenge"]["counts"]["interval_errors"], 0)
        self.assertEqual(record["status"], "finite_checks_only")
        self.assertEqual(record["novelty"], "unassessed")
        self.assertNotEqual(d.sample(1, "fit", 0, 2), d.sample(1, "challenge", 0, 2))
        self.assertNotEqual(d.sample(1, "fit", 0, 2), d.sample(2, "fit", 0, 2))
        for bad in [-1, 2**63, 0.0, True]:
            with self.assertRaises(ValueError):
                d.run(bad)


if __name__ == "__main__":
    unittest.main()
