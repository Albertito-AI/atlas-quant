# When tightening a bonus increases emissions

**Offline research pilot · Synthetic inputs only · Protocol incentives/v1**

Can a manager switch to a dirtier project when the emissions target tightens, earn the same bonus both times and make the same switch under every way of resolving ties? The programme searches for a compact decision rule, then tries to break it on different menus. A separate calculation finds exact intervals for the weight on supplier emissions.

Run from the Atlas Quant root with Python 3.11 or later. Only the standard library is needed. Use a fresh output path for each saved result.

~~~sh
python -B research/incentives/discover.py --seed 20261214
python -B -m unittest discover -s research/incentives -v
~~~

## Contract and assumptions

Each menu row gives own emissions, supplier emissions and private cost, in that order. The first two columns are disjoint quantities in the same physical units. The projects supply identical output over the same period. The baseline supplies only a comparison. A manager selects one project and maximises the fixed bonus less private cost. An ineligible project pays zero bonus. Ties follow a single fixed but unknown priority order at both targets. Money and emissions use separate units.

For baseline (O₀,S₀), supplier weight w in [0,1] and reduction target t in percentage points, eligibility requires 100(Oᵢ + wSᵢ) ≤ (100 − t)(O₀ + wS₀). The physical total is Oᵢ + Sᵢ. Costs, the positive bonus and all projects stay fixed. Both targets are positive and the second is higher.

## How the experiment can fail

1. The generator uses separate SHA-256 counter streams for fitting and challenge, keyed by protocol, seed, phase, index and menu size. It deliberately oversamples displaced emissions. Byte remainders introduce unequal frequencies. None of the reported counts estimate population incidence.
2. For 160 two-project menus the discovery routine searches for the shortest conjunction of ten preselected comparisons that exactly predicts a forced switch from row zero to row one. The vocabulary encodes domain knowledge. Ties among shortest rules follow feature order. A single-class training set or failure to fit stops the run.
3. The candidate is fixed before generating 64 fresh menus of each size two, three and four. The learned rule is evaluated on the two-project challenges. A separate analytical extension considers all ordered pairs in all menus. An intentionally incomplete version ignores rivals. Its false positives show when two-project reasoning fails.
4. The independent implementation in [oracle.py](oracle.py) enumerates every fixed priority order using scaled integer payoffs. It never calls the rule learner or interval solver. The test points include each eligibility equality, both endpoints and an interior point between consecutive boundaries. These exhaust the choice patterns for the fixed contract on each tested menu. The tests also check the analytical extension on a separate grid. The implementations share the generated inputs and model assumptions.
5. The JSON records the search vocabulary, selected rule, counts, first witnesses, source hashes and replay digests. A witness gives the zero-based menu indices and trial. A null observed pair means no single adverse paid switch is forced. Counts are menu-weight evaluations, except false positives which count ordered pairs at each weight. A short rule failing a challenge is retained as `candidate_refuted`. An analytical disagreement triggers exit 2 after printing the record. No success state establishes originality or observed behaviour.

## Why the analytical extension works

Suppose the desired forced switch is from project i to j. A forced choice must be a unique optimum, since any tied project could be placed first. For project k to be the unique paid choice, it must qualify, every rival costing no more must miss the target, and its cost must be strictly below the cheapest cost in the whole menu plus the bonus. The last condition beats every unpaid alternative. For necessity, a cheaper rival would otherwise at least tie whether it qualified or missed.

Project j qualifies at the higher target and therefore qualified earlier. It must cost strictly more than i. Applying the preceding conditions to i at the lower target and j at the higher target now leaves only linear inequalities in w. Their intersection is empty, a point or one interval for that particular ordered pair. The whole menu can involve different pairs. Physical emissions must also rise. Losing the bonus altogether is a different mechanism, tested separately.

## Reference replay and source context

Seed 20261214 yielded one shortest six-comparison rule on 1,000 fitting rows. It survived 416 new two-project evaluations. The interval calculation agreed with exhaustive choice on 1,474 weight evaluations across 192 menus. Ignoring competitors gave 41 false positives. On challenge trial 42 with two projects, the increase occurs on [31/215, 1399/2435]. The two totals are 86 and 102. These are synthetic examples selected by search.

The earlier pilot uses baseline (80,20), projects (82,0,1) and (70,30,4), a bonus of five and targets of 3% and 5%. The exact interval [22/97, 6/19) includes one quarter. This fixed case and the [Atlas Boardroom Bonus ledger](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3caaf55e75a3ff6c8f82967ff1006abcfa31fd73/docs/BOARDROOM_WHITE_PAPER.md) are controls. The latter supplies the Upgrade and Outsource emissions. Costs are synthetic additions.

[Robert Ritz (2022)](https://cmr.berkeley.edu/2022/05/64-3-linking-executive-compensation-to-climate-performance/) discusses climate-linked remuneration. [Minjia Li's 2023 seminar abstract](https://www.hkubs.hku.hk/event/climate-linked-pay-and-supply-chain-management/) reports a relationship with outsourced emissions. Both abstracts supply prior context. Independent literature review and evidence on feasible alternatives, costs and actual decisions are still needed. Future tests should lock a fresh seed and protocol before release of outcomes. The public examples are reproducible development cases.

Albert Tan Sin Hon directs the research programme. OpenAI Codex assisted with the model extension, implementation and checks.

## Continuing review

The [daily workflow](https://github.com/Albertito-AI/atlas-quant/actions/workflows/discovery.yml) uses the run ID as the seed, checks reproducibility by replay and retains the exact record with source context for 30 days. A failed run can leave partial evidence. Review [reference.json](reference.json) with Python 3.12.16 and seed 20261214. Negative results are kept. No candidate is labelled novel, empirical or peer-reviewed by this procedure.

[Change the supplier weight](https://alberttansinhon.com/tan-rank-lab/#emissions) · [Review the cross-disciplinary manual](https://alberttansinhon.com/tan-rank-lab/manual/) · [Read the prior-work screen](https://github.com/Albertito-AI/atlas-open-mathematics/blob/main/research/rank_lab/PRIOR_WORK.md)
