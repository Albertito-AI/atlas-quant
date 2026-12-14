"""Compose deterministic calculations, independent baselines and evidence."""
from __future__ import annotations

from datetime import date
import json
import math
from pathlib import Path

from . import __version__
from .backtest import run_backtest
from .data import MAX_ROWS, PriceDataset
from .quant import (binomial_price, black_scholes, historical_risk, monte_carlo_price,
                    option_greeks, performance_metrics, simple_returns)
from .research import ResearchPolicy, build_research_report, content_sha256, verify_report

MAX_REPORT_BYTES = 50_000_000


def option_comparison(*, spot=100.0, strike=100.0, maturity=1.0, rate=.05,
                      volatility=.2, dividend=0.0, option="call", seed=42) -> dict:
    """Three numerical methods for the same European payoff and assumptions."""
    inputs = dict(spot=spot, strike=strike, maturity=maturity, rate=rate,
                  volatility=volatility, dividend=dividend, option=option)
    analytical = black_scholes(**inputs)
    try:
        tree = binomial_price(**inputs, steps=400)
        tree_status = "Computed with 400 CRR steps."
    except ValueError as exc:
        tree = None
        tree_status = "Unavailable at 400 CRR steps: " + str(exc)
    return {"input": inputs, "black_scholes": analytical,
            "binomial": tree, "binomial_status": tree_status,
            "monte_carlo": monte_carlo_price(**inputs, seed=seed),
            "greeks": (option_greeks(**inputs) if maturity > 0 and volatility > 0
                       else {"status": "Undefined at expiry or zero volatility in this implementation"}),
            "assumptions": "European exercise, constant volatility and continuous dividend yield. Risk-neutral pricing is not a return forecast."}


def analyse(data: PriceDataset, *, strategy="inverse_volatility", lookback=60,
            rebalance_every=21, transaction_cost_bps=10.0, initial_cash=100000.0,
            max_weight=1.0, periods_per_year=252, seed=42) -> dict:
    settings = dict(lookback=lookback, rebalance_every=rebalance_every,
                    transaction_cost_bps=transaction_cost_bps, initial_cash=initial_cash,
                    max_weight=max_weight, periods_per_year=periods_per_year)
    result = run_backtest(data, strategy=strategy, **settings).to_dict()
    baseline = run_backtest(data, strategy="equal_weight", **settings).to_dict()
    higher_cost = dict(settings, transaction_cost_bps=min(transaction_cost_bps * 2, 1000))
    stress = run_backtest(data, strategy=strategy, **higher_cost).to_dict()
    m = result["metrics"]
    metrics = {k: m[k] for k in ("total_return", "annualised_return", "annualised_volatility", "max_drawdown")}
    metrics.update(sharpe=m["sharpe_ratio"], var_95=result["risk"]["var"],
                   expected_shortfall_95=result["risk"]["expected_shortfall"],
                   total_cost_fraction=m["total_cost_fraction"],
                   turnover=m["total_turnover"])
    council = build_research_report(metrics, observations=len(result["net_returns"]),
                                    assets=len(data.symbols), data_source=data.source,
                                    dataset_sha256=data.sha256, synthetic=data.synthetic)
    report = {
        "schema_version": "1.0",
        "metadata": {"title": "Atlas Quant Research", "version": __version__,
                     "synthetic": data.synthetic, "dataset_sha256": data.sha256,
                     "seed": seed, "generated_by": "atlas-quant deterministic offline pipeline",
                     "limitations": ["No live data retrieval or broker execution.",
                                      "The six-role council uses documented rules, not model inference.",
                                      "Historical simulations cannot establish future profitability."]},
        "backtest": result, "council": council,
        "benchmark": {"name": "Equal weight with matching calendar, lag and costs",
                      "metrics": baseline["metrics"], "equity_curve": baseline["equity_curve"],
                      "dates": baseline["dates"],
                      "total_return_difference": m["total_return"] - baseline["metrics"]["total_return"]},
        "cost_sensitivity": {"base_bps": transaction_cost_bps,
                             "comparison_bps": higher_cost["transaction_cost_bps"],
                             "metrics": stress["metrics"],
                             "meaning": "One cost scenario; does not model liquidity or market impact."},
        "options": option_comparison(seed=seed),
    }
    report["integrity_sha256"] = content_sha256(report)
    return report


def _number(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("expected a finite ledger number")
    return value


def _matches_statistics(recorded: dict, calculated: dict) -> bool:
    for name, expected in calculated.items():
        if expected is None:
            if recorded[name] is not None:
                return False
        elif type(expected) is int:
            if type(recorded[name]) is not int or recorded[name] != expected:
                return False
        elif not math.isclose(_number(recorded[name]), expected, rel_tol=1e-10, abs_tol=1e-12):
            return False
    return True


def _reconciles(report: dict) -> bool:
    """Cross-check recorded paths and trades without claiming data authenticity."""
    b, benchmark, stress = report["backtest"], report["benchmark"], report["cost_sensitivity"]
    config, dates, returns = b["config"], b["dates"], b["net_returns"]
    if not isinstance(returns, list) or not 2 <= len(returns) < MAX_ROWS:
        return False
    n = len(returns)
    if not isinstance(dates, list) or len(dates) != n + 1 or benchmark["dates"] != dates:
        return False
    if (any(date.fromisoformat(d).isoformat() != d for d in dates)
            or any(a >= z for a, z in zip(dates, dates[1:]))):
        return False
    initial = _number(config["initial_cash"])
    periods = config["periods_per_year"]
    if initial <= 0 or type(periods) is not int or periods < 1:
        return False
    for run in (b, benchmark):
        curve, metrics = run["equity_curve"], run["metrics"]
        if (not isinstance(curve, list) or len(curve) != n + 1
                or any(_number(x) <= 0 for x in curve)
                or curve[0] != initial or curve[-1] != _number(metrics["final_equity"])):
            return False
        calculated = simple_returns(curve)
        if run is b and any(_number(r) != expected for r, expected in zip(returns, calculated)):
            return False
        if not _matches_statistics(metrics, performance_metrics(calculated, periods)):
            return False
    if not _matches_statistics(b["risk"], historical_risk(returns)):
        return False
    difference = b["metrics"]["total_return"] - benchmark["metrics"]["total_return"]
    if _number(benchmark["total_return_difference"]) != difference:
        return False

    bps, step, trades = _number(config["transaction_cost_bps"]), config["rebalance_every"], b["trades"]
    if (not 0 <= bps <= 1000 or _number(stress["base_bps"]) != bps
            or _number(stress["comparison_bps"]) != min(2 * bps, 1000)
            or type(step) is not int or step < 1 or type(config["execution_lag_bars"]) is not int
            or config["execution_lag_bars"] != 1 or not isinstance(trades, list)):
        return False
    executions = range(1, n + 1, step)
    if (len(trades) != len(executions) or type(b["metrics"]["rebalance_count"]) is not int
            or b["metrics"]["rebalance_count"] != len(trades)):
        return False
    for trade, index in zip(trades, executions):
        before = _number(trade["pretrade_equity"])
        after = _number(trade["posttrade_equity"])
        notional = _number(trade["traded_notional"])
        fee = _number(trade["transaction_cost"])
        if (trade["date"] != dates[index] or trade["decision_date"] != dates[index - 1]
                or before <= 0 or notional < 0 or after != b["equity_curve"][index]
                or fee != (bps / 10_000) * notional or _number(trade["turnover"]) != notional / before
                or not math.isclose(before, after + fee, rel_tol=1e-12)):
            return False
    totals = {
        "total_transaction_cost": sum(t["transaction_cost"] for t in trades),
        "total_turnover": sum(t["turnover"] for t in trades),
        "total_cost_fraction": sum(t["transaction_cost"] / t["pretrade_equity"] for t in trades),
    }
    return _matches_statistics(b["metrics"], totals)


def verify_analysis(report: dict) -> bool:
    """Check hashes, council consistency and ledger identities without authenticating the author."""
    if not isinstance(report, dict) or report.get("schema_version") != "1.0":
        return False
    try:
        body = dict(report)
        digest = body.pop("integrity_sha256", None)
        if not isinstance(digest, str) or digest != content_sha256(body):
            return False
        for name in ("metadata", "backtest", "council", "benchmark", "cost_sensitivity", "options"):
            if not isinstance(body.get(name), dict):
                return False
        b, c, meta = body["backtest"], body["council"], body["metadata"]
        source = b["dataset"]
        if not verify_report(c) or not (meta["dataset_sha256"] == source["sha256"] == c["source"]["dataset_sha256"]):
            return False
        if type(meta["synthetic"]) is not bool or type(source["synthetic"]) is not bool:
            return False
        if not (meta["synthetic"] == source["synthetic"] == c["source"]["synthetic"]):
            return False
        if not _reconciles(body):
            return False
        n, m = len(b["net_returns"]), b["metrics"]
        metrics = {k: m[k] for k in ("total_return", "annualised_return", "annualised_volatility", "max_drawdown")}
        metrics.update(sharpe=m["sharpe_ratio"], var_95=b["risk"]["var"],
                       expected_shortfall_95=b["risk"]["expected_shortfall"],
                       total_cost_fraction=m["total_cost_fraction"], turnover=m["total_turnover"])
        expected = build_research_report(metrics, observations=n, assets=len(source["symbols"]),
                                          data_source=source["source"], synthetic=source["synthetic"],
                                          dataset_sha256=source["sha256"], policy=ResearchPolicy(**c["policy"]))
        return c == expected
    except (ValueError, TypeError, KeyError, OverflowError, RecursionError):
        return False


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON object keys are not permitted")
        result[key] = value
    return result


def load_analysis(path: str | Path) -> dict:
    path = Path(path)
    if not path.is_file() or path.stat().st_size > MAX_REPORT_BYTES:
        raise ValueError("report must be a regular JSON file of at most 50 MB")
    with path.open("rb") as handle:
        raw = handle.read(MAX_REPORT_BYTES + 1)
    if len(raw) > MAX_REPORT_BYTES:
        raise ValueError("report exceeds 50 MB")
    def reject_constant(value):
        raise ValueError(f"nonfinite JSON constant {value} is not permitted")
    try:
        report = json.loads(raw, object_pairs_hook=_unique, parse_constant=reject_constant)
    except (json.JSONDecodeError, UnicodeError, RecursionError) as exc:
        raise ValueError("invalid report JSON") from exc
    if not verify_analysis(report):
        raise ValueError("report integrity or schema verification failed")
    return report

