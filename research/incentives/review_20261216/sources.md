# E01 review trail | 16 December 2026

[Record](README.md) · [Lesson](lesson.md) · [Blind output](blind.txt) · [Factorial output](transition.txt)

## Where the review starts

The [15 December discovery run](https://github.com/Albertito-AI/atlas-quant/actions/runs/49580104519), attempt 1, job 152668817152, succeeded at [401f3d76](https://github.com/Albertito-AI/atlas-quant/tree/401f3d76acbdef79618a5d663956c4085860bace/research/incentives). Seed 49580104519. Its ZIP 16898569490 had SHA-256 `7eb510c66558a018b89d8ce56285f07e6559be51eda2995c19a5bffa67e4902b`. Checked against the upload log and the contents against SHA256SUMS. An offline replay matched result.json byte for byte. Seven existing incentive tests passed. The 192 menus gave 47 paid reversals in 1,462 weight evaluations with 35 false positive pair claims when competitors were ignored. No interval or rule errors appeared. The study used fictional inputs throughout. Run artefacts can expire. No discovery workflow was dispatched.

[Manual, issue 1, chapter 3](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3766f3c213646262b29e94c33627f5fa6f71e8df/research/rank_lab/manual.md) and [earlier internal review](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3766f3c213646262b29e94c33627f5fa6f71e8df/research/rank_lab/REVIEW.md) take the weight as fixed within a comparison. The [pending teaching guide](https://github.com/Albertito-AI/atlas-quant/blob/b5e6651fd086d50308792caa8ee32b6fff0e0f71/LEARNING.md) already covers a third competitor. This exercise changes both the rule and its baseline. No substantive new objection appeared on [PR 32](https://github.com/Albertito-AI/atlas-quant/pull/32) at intake.

## Earlier work and its limits

The 16 December search covered contracting on proxy measures, emissions outsourcing, supplier coverage, relative performance standards and changes of baseline. Links identify the exact material checked.

* George P. Baker, [Incentive Contracts and Performance Measurement](https://ideas.repec.org/a/ucp/jpolec/v100y1992i3p598-614.html), 1992, Journal of Political Economy 100, 598–614, abstract. An incentive measure can depart from the principal's objective. The indexed abstract was readable. The scanned copy did not yield searchable text.
* Stephen P. Holland, Jonathan E. Hughes and Christopher R. Knittel, [Greenhouse Gas Reductions under Low Carbon Fuel Standards?](https://jonathan-e-hughes.github.io/publications/JHughes_LowCarbonFuelStandards.pdf#page=10), draft dated 3 July 2008, Proposition 2. In their model an emissions increase requires increased energy production. Here output is fixed and the set of eligible projects changes. The two mechanisms have different observable implications.
* Minjia Li, [Climate-linked Pay and Supply Chain Management](https://www.hkubs.hku.hk/event/climate-linked-pay-and-supply-chain-management/), HKU Business School, 27 November 2023, seminar abstract, paragraphs 1–2. The abstract describes associations between remuneration and outsourced emissions in a sample of 870 listed US firms. No underlying observations were used or validated. Full working paper unavailable through the search interface.
* WRI and WBCSD, [GHG Protocol Corporate Standard](https://ghgprotocol.org/sites/default/files/ghgp/standards/ghg-protocol-revised.pdf#page=40), revised edition 2004, chapter 5, printed p. 38. The guidance distinguishes changes in methods or data from actual operational changes when comparing inventories. A contractual supplier weight is an invented decision variable here. This example prescribes no reporting treatment.

## Replay

From this directory, with CPython 3.12.16 on Linux and no third-party dependencies, run each command separately.

~~~sh
timeout 120 python3 -I blind.py > /tmp/e01-blind-replay.txt
diff -u blind.txt /tmp/e01-blind-replay.txt
timeout 120 python3 -I transition.py > /tmp/e01-transition-replay.txt
diff -u transition.txt /tmp/e01-transition-replay.txt
sha256sum -c SHA256SUMS
~~~

Use fresh output paths if occupied. From the repository root the earlier run is reproduced with `python3 -B research/incentives/discover.py --seed 49580104519`. Targeted tests use `python3 -B -m unittest discover -s research/incentives -v`. No financial engine, external data collection, deployment or release is involved.

A separate internal agent received only the contract and count request before seeing the analysis. It coded integer tests and explicit priorities. The lead saw the returned results and wrote the fraction-based grouped calculation independently. Both use the same grid, economic assumptions and Python runtime. The extra sensitivity checks are exploratory. No independent empirical corroboration or novelty assessment follows. The checksum list checks bytes against a separately retained branch revision.
