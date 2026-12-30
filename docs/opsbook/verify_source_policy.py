"""Reviewed executable gate for the bounded pilot plan; makes no network requests."""
from __future__ import annotations

import argparse
import json
from datetime import date, datetime, timezone
import os
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from observatory.pilot import EvidenceError, policy_check

JOB_PLANS = {
    "environment": ("nea-plan.json", "nea_pm25"),
    "historical-research": ("archive-plan.json", "binance_vision"),
}


class ReviewDue(ValueError):
    """The recorded source review has expired."""


def check_plan(plan: dict, *, today: date | None = None) -> dict:
    today = today or datetime.now(timezone.utc).date()
    if not isinstance(plan, dict) or set(plan) != {"schema", "use", "sources", "acknowledge_conditions", "review_due"}:
        raise ValueError("Unexpected source plan schema")
    if plan["schema"] != 1 or plan["acknowledge_conditions"] is not True:
        raise ValueError("Source conditions must be explicitly acknowledged")
    if not isinstance(plan["sources"], list) or not plan["sources"] or len(plan["sources"]) != len(set(plan["sources"])):
        raise ValueError("Plan needs a nonempty, distinct source list")
    due = date.fromisoformat(plan["review_due"])
    if today >= due:
        raise ReviewDue("Source review is due; recheck actual terms before renewing this plan")
    results = [policy_check(source, plan["use"]) for source in plan["sources"]]
    for result in results:
        if not result["allowed"] or not result["licence_url"] or not result["conditions"]:
            raise ValueError("Proposed source or use is outside the reviewed pilot scope")
        reviewed = date.fromisoformat(result["reviewed_on"])
        if reviewed > today or (due - reviewed).days > 31:
            raise ValueError("Review dates are invalid or permission review window exceeds 31 days")
    return {"pass": True, "use": plan["use"], "sources": results, "review_due": due.isoformat(),
            "scope": "Recorded source-policy check only; no new licence or authority is created."}


def check_job(job: str) -> dict:
    """Select only the job's fixed plan, even when another source is allowed."""
    if job not in JOB_PLANS:
        raise ValueError("Unknown or missing observatory job")
    filename, source = JOB_PLANS[job]
    path = ROOT / "docs/opsbook" / filename
    plan = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(plan, dict) or plan.get("sources") != [source]
            or plan.get("use") != "noncommercial_research"):
        raise ValueError("Source or purpose does not match the observatory job")
    return check_plan(plan)


def record_refusal(job: str, error: Exception) -> None:
    """Retain a bounded refusal for the observatory's existing failure upload."""
    if (os.getenv("GITHUB_ACTIONS") != "true"
            or os.getenv("GITHUB_WORKFLOW") != "Atlas public-data observatory"
            or job not in JOB_PLANS):
        return

    # No exception text, plan contents, credentials or source data in artefacts.
    record = {
        "schema": 1,
        "pass": False,
        "stage": "review-source-permissions",
        "job": job,
        "checked_utc": datetime.now(timezone.utc).isoformat(),
        "reason": "source_review_due" if isinstance(error, ReviewDue) else "source_plan_rejected",
    }
    destination = ROOT / "output"
    try:
        # Each job has a fresh checkout. Never follow or reuse prior output.
        destination.mkdir()
        if job == "environment":
            destination /= "environment"
            destination.mkdir()
        with (destination / "source-policy-refusal.json").open("x", encoding="utf-8") as stream:
            json.dump(record, stream, indent=2)
            stream.write("\n")
    except OSError:
        print("Could not save source refusal evidence. The gate remains closed.", file=sys.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    job = os.getenv("GITHUB_JOB", "")
    try:
        result = check_job(job)
    except (EvidenceError, ValueError, KeyError, TypeError, OSError) as exc:
        print(json.dumps({"pass": False, "reason": str(exc)}))
        record_refusal(job, exc)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
