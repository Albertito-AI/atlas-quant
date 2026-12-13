import unittest
from domain import EXAMPLE, analyse


class LedgerTests(unittest.TestCase):
    def test_entry_after_weekend(self):
        self.assertEqual(analyse(EXAMPLE)["issues"], [])

    def test_two_sided_cost(self):
        # Sell 500, buy 500. The gross is 1,000 and a 10 bp fee costs one unit.
        report = analyse(dict(EXAMPLE, pretrade_equity=2000, posttrade_equity=1999,
                              turnover=0.5))
        self.assertEqual(report["issues"], [])
        self.assertEqual(report["expected_cost"], 1)
        wrong = analyse(dict(EXAMPLE, transaction_cost=0.5, posttrade_equity=1000.5))
        self.assertEqual(wrong["issues"], ["check_per_side_cost"])

    def test_does_not_accept_same_or_later_close(self):
        wrong = analyse(dict(EXAMPLE, decision_date=EXAMPLE["date"]))
        self.assertIn("check_next_observation_execution", wrong["issues"])
        wrong = analyse(dict(EXAMPLE, dates=["2026-01-09", "2026-01-10", "2026-01-12"]))
        self.assertIn("check_next_observation_execution", wrong["issues"])

    def test_bad_dates(self):
        report = analyse(dict(EXAMPLE, dates=["2026-02-31", "2026-01-12"]))
        self.assertIn("check_calendar_format_and_order", report["issues"])

    def test_no_trades(self):
        report = analyse(dict(EXAMPLE, posttrade_equity=1001, traded_notional=0,
                              transaction_cost=0, turnover=0))
        self.assertEqual(report["issues"], [])

    def test_bad_equity_and_turnover(self):
        report = analyse(dict(EXAMPLE, pretrade_equity=0))
        self.assertIsNone(report["expected_turnover_fraction"])
        self.assertIn("equity_must_be_positive", report["issues"])
        self.assertIn("check_self_financing", report["issues"])
        self.assertIn("check_gross_turnover", report["issues"])
