# Atlas Quant's project operations manual

This pilot uses the actual [Atlas Opsbook](https://github.com/Albertito-AI/atlas-opsbook)
CLI. It records a source-permission near miss, tests an overbroad instruction
against a counterexample, derives a narrower condition, and makes the resulting
check available to the next agent session.

The original runtime is copied unchanged at the source revision recorded in
[`.opsbook/upstream.json`](../../.opsbook/upstream.json). Its MIT licence is
retained at [`.opsbook/bin/LICENSE`](../../.opsbook/bin/LICENSE). The financial
package remains offline; the manual and collector are separate checkout tools.

## Fresh checkout and task intake

Run from the repository root:

```sh
python docs/opsbook/bootstrap.py
python .opsbook/bin/opsbook.py brief '{"task":"activate-source","source_kind":"public"}'
python .opsbook/bin/opsbook.py manual
```

The bootstrap reconstructs the reviewed rule using the actual CLI. It checks
the pinned runtime, records the cases, observes the overbroad draft's refusal,
learns and evaluates the bounded rule, and promotes it. Repeating the command
preserves the existing matching manual. A different active manual requires
inspection and an explicit migration; the bootstrap does not overwrite it.
SQLite state stays local and is excluded from Git. The cases, accepted rule,
source pin and portable [manual](MANUAL.md) remain in the repository.

Use `task = activate-source` whenever a source is enabled **or its intended use
materially changes**. Context is supplied by the operator, not inferred by
Opsbook. Use `task = inspect` or `task = document` only for work that performs no
source activation or change of purpose.

## Before collection

Inspect the plan for the job being checked. GitHub Actions supplies
`GITHUB_JOB`. For local verification, select one job explicitly.

| Job | Plan | Collector |
|---|---|---|
| `environment` | [NEA PM2.5](nea-plan.json) | `--sources nea` |
| `historical-research` | [Binance Vision](archive-plan.json) | `--sources binance` |

```sh
GITHUB_JOB=environment python .opsbook/bin/opsbook.py verify '{"task":"activate-source","source_kind":"public"}' --checks docs/opsbook/checks.json
```

Use `GITHUB_JOB=historical-research` for the archive check. A missing or
unknown job fails. Each job requires exactly its own source and the purpose
`noncommercial_research` before the registry, conditions and dates are checked.
Both plans expired on **13 December 2026**. A review of one source cannot
renew the other. Record the exact use and current terms before any renewal.

Do not reuse a successful gate for a different source, purpose or changed
plan. A changed plan must be reviewed and verified again. Source dates and
allowance flags record reviewed decisions; software cannot itself decide that
a provider has granted a new licence. The collector also checks its registry,
and unresolved live exchange adapters remain disabled.

## Source review on 22 December 2026

**Both jobs remain blocked.** This review does not extend either expiry date.

- **Historical research.** [Binance Vision Dataset Terms, version 1.1](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md)
  (21 December 2026) apply prospectively under section 1.4. The proposed
  90-day BTCUSDT and ETHUSDT backtest is separate from distributing its inputs.
  Section 4.1 covers specified non-commercial research. The personal trading
  provision in section 4.2 is outside this pilot.
  Section 4.4 restricts hosting and section 4.6 limits processing by a service
  provider. The [workflow](../../.github/workflows/observatory.yml) retains
  all of `output/` for 14 days, including any raw archives and extracted
  prices, even on failure. [Signed-in readers can download the artefacts](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts).
  That retention and access go beyond processing alone. Before renewal,
  resolve the interaction with sections 3.3 and 4.7 and CC BY-NC-SA 4.0
  for the exact files, or separately review a data-free evidence design.
- **NEA.** The [API guidance](https://guide.data.gov.sg/developer-guide/api-overview)
  describes keyless testing and recommends a key for production. Check the
  applicable limits for recurring regional PM2.5 observations and verify
  [attribution](https://data.gov.sg/open-data-licence) on partial uploads.
  [Draft #37](https://github.com/Albertito-AI/atlas-quant/pull/37) addresses
  the order of writes. It does not authorise collection.

## Separate job checks on 20 December 2026

[Environment](https://github.com/Albertito-AI/atlas-quant/actions/runs/50463578858/job/155715143605)
and [historical research](https://github.com/Albertito-AI/atlas-quant/actions/runs/50463578858/job/155715143916)
both stopped before collection on attempt 2. The split preserves the original
review dates, the 31-day limit and the refusal records. Neither source is renewed.

- For NEA, the collector then saved the raw response before writing the attribution
  file. The workflow also retains output after failure. Before renewal, confirm
  the [attribution requirement](https://data.gov.sg/open-data-licence) is met
  even if the run stops between those writes.
- For the archive, sections 3.3 and 4.3 of version 1.0 of the [dataset terms](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md)
  left the proposed hosting of raw archives and derived prices unresolved.
  Keep the historical job blocked pending a decision on that exact upload.

## Review on 13 December 2026

**The joint plan was blocked.** Both jobs in the
[observatory workflow](../../.github/workflows/observatory.yml) verified the same
plan. In [job 150877718685](https://github.com/Albertito-AI/atlas-quant/actions/runs/49050359174/job/150877718685)
the expiry check stopped collection. The required upload then failed because
there was no observation directory. No new data rights or review dates have
been recorded.

- **NEA PM2.5.** The [hourly regional readings](https://guide.data.gov.sg/developer-guide/real-time-apis)
  fit the environmental observation purpose. The [Singapore Open Data Licence](https://data.gov.sg/open-data-licence)
  permits attributed reuse. Keep conspicuous source credit, access date and a
  current licence link with the output. Avoid any suggestion of endorsement.
  Personal data and third-party rights outside the agency's authority are
  excluded. The [API terms](https://data.gov.sg/privacy-and-terms) also require
  compliance with technical limits and applicable access controls. The
  [collector](../../observatory/pilot.py) generates and checks `ATTRIBUTION.md`.
  An independently reviewed NEA-only plan could isolate this observation.
- **Binance Vision.** The [dataset terms](https://github.com/binance/binance-public-data/blob/master/TERMS_AND_CONDITIONS.md)
  (version 1.0, 26 August 2026, sections 1–4 and 7) incorporate the
  [terms of use](https://www.binance.com/en/about-legal/terms), cover derived
  data and permit specified non-commercial research. Section 4.3 restricts
  hosting datasets and derived feeds. Section 3.3 protects rights under
  [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/legalcode.en)
  while addressing overlapping obligations. The interaction of those clauses
  with this upload remains unresolved. Section 4.5 and section 3 of the CC
  licence require attention to attribution, change notices, licence links and
  share-alike terms for redistributed adaptations.

The historical job uploads all of `output/` for 14 days, even after a failed
collection. This can include original archives in `market/raw/`, candles in
`market/manifest.json`, `market/prices.csv` and derived reports.
[Signed-in readers can download workflow artefacts](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/download-workflow-artifacts)
from this public repository. Before renewal, resolve hosting and publication
rights for the exact files or restrict the upload to independently reviewed,
data-free status evidence. Check the intended use, applicable access limits,
attribution and derivative licensing again. Keep AI training, live execution
and commercial use outside this pilot. Offline synthetic tests remain available.

When the exact plan is refused in either observatory job, the checker returns
failure and saves `source-policy-refusal.json` under `output/environment/` or
`output/` for the existing upload. The record contains the UTC check time,
job, stage, schema, `pass: false` and a reason code. A successful check creates
no directory. Existing output is never reused. A recording error leaves the
gate closed. A refusal supplies no observation or research result.

## Reproduce the evidence

```sh
python docs/opsbook/bootstrap.py --check
python -m unittest discover -s docs/opsbook -p 'test_*.py' -v
```

`--check` uses a fresh temporary database and leaves the active manual intact.
The eight policy tests cover allowed scope, disallowed live feeds, commercial
Vision use, unknown source/purpose, expired or future-dated reviews, duplicate
sources and missing conditions. Four additional tests cover refusal evidence,
redaction, successful or unrelated checks and existing output. Three further
tests cover job scope and expiry, independent plan selection and the order
of checks before collection. See [the incident and limits](INCIDENT.md),
[actual replay](evidence.json) and [the executable gate result](verification.json). A separate agent also
[read the procedure and exercised a fresh disallowed-source case](independent-readback.json):
the reviewed plan passed, and a Coinbase activation plan was refused.

## Evolution procedure

1. Read the active brief before work. Retain the exact source revision and run
   manifest for any material result.
2. Record a sanitised observed failure or near miss, its expected check and a
   nearby unaffected control. Distinguish observed events from authored tests.
3. Ask a separate reviewer to label fresh cases before showing the candidate
   rule. Once exposed, retain them as regression fixtures.
4. Propose or learn a scoped instruction, evaluate it, inspect every new error,
   and promote only when the applicable project procedure permits it.
5. Have another agent read the manual and apply the check to a fresh scoped
   task. Preserve both the result and any failure; route counterexamples into
   a revised rule or an explicit rollback.

A manual rule supplies no new authority, data rights, spending allowance,
learner status or permission to trade. Claims of learning or improved research
quality require separate prospective evidence.

## An observed verifier failure and repair

The pilot's independent reviewer found a real software defect using a synthetic
adversarial bundle: after removing every source from a report and recomputing
its manifest hash, the initial verifier still returned `verified` and `ok`.
Byte consistency had been mistaken for sufficient evidence of completeness.

The repaired verifier derives the required source set from the declared run,
requires those sources to be present, and replays the retained observations.
The same empty-source attack now raises an explicit error. An unchanged valid
bundle still passes without network access, while a changed observation with a
recomputed hash is rejected. The
[observed before/after receipt](observed-verifier-repair.json) preserves the
reviewer's function results, precise regression names and a separately captured
working-tree validation snapshot. Historical pre-fix hashes were not captured;
none have been reconstructed or presented as known.

This incident produces a **candidate** instruction: require semantic replay,
required-source checks and adversarial controls before publishing an evidence
bundle. It has not been promoted into the active manual. Fresh independent
routing cases and scope review are required before a second procedure is
accepted. The current manual remains at revision 1, and these checks establish
software behaviour rather than an agent learning gain.
