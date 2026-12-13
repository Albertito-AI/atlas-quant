"""Independent reconciliation for a selected Atlas Quant backtest trade."""
from datetime import date
from math import isclose

DESCRIPTION = (
    "Reconcile one synthetic backtest execution using a complete slice of dates "
    "(YYYY-MM-DD), config.transaction_cost_bps and the corresponding scalar fields "
    "from one trades row. Monetary amounts must share a currency."
)
_DATE = {"type": "string", "minLength": 10, "maxLength": 10}
_AMOUNT = {"type": "number", "minimum": 0, "maximum": 10**18}
_FIELDS = {
    "dates": {"type": "array", "minItems": 2, "maxItems": 512, "items": _DATE},
    "transaction_cost_bps": {"type": "number", "minimum": 0, "maximum": 1000},
    "decision_date": _DATE, "date": _DATE, "pretrade_equity": _AMOUNT,
    "posttrade_equity": _AMOUNT, "traded_notional": _AMOUNT, "transaction_cost": _AMOUNT,
    "turnover": {"type": "number", "minimum": 0, "maximum": 10},
}
SCHEMA = {
    "type": "object", "additionalProperties": False,
    "properties": _FIELDS, "required": list(_FIELDS),
}
EXAMPLE = {
    "dates": ["2026-01-09", "2026-01-12"], "transaction_cost_bps": 10,
    "decision_date": "2026-01-09", "date": "2026-01-12", "pretrade_equity": 1001,
    "posttrade_equity": 1000, "traded_notional": 1000, "transaction_cost": 1,
    "turnover": 1000 / 1001,
}


def _canonical(value):
    try:
        return date.fromisoformat(value).isoformat() == value
    except ValueError:
        return False


def analyse(data: dict) -> dict:
    """Assess internal consistency, conditional on the submitted observation calendar."""
    dates = data["dates"]
    before, after = data["pretrade_equity"], data["posttrade_equity"]
    gross, fee = data["traded_notional"], data["transaction_cost"]
    expected_fee = gross * (data["transaction_cost_bps"] / 10000)
    expected_turnover = gross / before if before and gross <= 10 * before else None
    issues = []
    if not all(map(_canonical, dates)) or dates != sorted(set(dates)):
        issues.append("check_calendar_format_and_order")
    elif (data["decision_date"], data["date"]) not in zip(dates, dates[1:]):
        issues.append("check_next_observation_execution")

    if before <= 0 or after <= 0:
        issues.append("equity_must_be_positive")
    if gross > before + after and not isclose(gross, before + after):
        issues.append("gross_notional_exceeds_long_only_limit")
    if not isclose(fee, expected_fee):
        issues.append("check_per_side_cost")
    if not isclose(after + fee, before):
        issues.append("check_self_financing")
    if expected_turnover is None or not isclose(data["turnover"], expected_turnover):
        issues.append("check_gross_turnover")
    return {
        "issues": issues, "expected_cost": expected_fee,
        "expected_turnover_fraction": expected_turnover,
        "balance_residual": before - (after + fee),
        "next": "Inspect the flagged ledger fields." if issues else
                "Compare holdings and the calendar against the original price rows.",
        "scope": ("Relative tolerance 1e-9. Costs apply to absolute buys plus sales. "
                  "This checks supplied scalars only, without validating prices, holdings or returns."),
    }
