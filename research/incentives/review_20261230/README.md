# What if the manager knows which emissions count?

**E01 · 30 December 2026, Singapore · Internal draft for review**

[Lesson](lesson.md) · [Methods, literature and audit](audit.md) · [Protocol](plan.txt) · [Run ledger](runs.csv)

A choice can be profitable under a rule announced in advance even if the same choice would be unattractive under uncertainty. In a fictional contract this single timing change removes the protection of the earlier four-fifths cutoff. A full accounting rule used 99 times in 100 can still leave a positive expected increase in physical emissions when the target tightens.

## The timing counterexample

Retain the [original model](../README.md) and the [23 December cost and measurement conventions](https://github.com/Albertito-AI/atlas-quant/blob/713a6d830a10181a7c97a094b99afd7e7057257c/research/incentives/review_20261223/README.md). At each target t, first reveal the supplier weight w, then choose an option. Full weight 1 has probability p and quarter weight has probability 1 − p. Hold that distribution fixed across the two comparisons. The states are common to all options. Costs are fixed, paid even on failure. Exit yields u ≥ 0. Own and supplier emissions O,S are disjoint quantities for the same output and period. Physical emissions P = O + S. The baseline is a comparator only. The gross award is 5 exactly when

    100(O + wS) ≤ (100 − t)(80 + 20w).

Otherwise it is zero. The manager maximises the award less private cost c. Require a unique paid project winner at both 3% and 5% under each rule, including hypothetical zero-probability states. A tie for first fails this requirement because a competing option can take priority. We compare **expected physical totals**, allowing the identity of the winner to depend on the rule. This differs from requiring a rise under every realised rule. There is no need to assign emissions to exit when all four winners strictly beat it.

Let A = (80,5,1), B = (75,15,2), u = 0. Both pass both full caps, so A wins twice. Under quarter weighting A scores 81.25 and B scores 78.75. The light cap falls from 82.45 to 80.75. A wins first and B second. Physical change is zero or +5. The expected increase is 5(1 − p), hence 0.05 at p = 0.99. Every selected winner actually earns 5.

If choice instead precedes disclosure, A's later utility is 5p − 1 against B's 3. At 0.8 they tie and above 0.8 A stays. The original timing result survives. The extension to advance disclosure fails.

## Why two projects give a flat count

Under full measurement a switch between paid winners strictly lowers physical emissions. The old winner must cease to qualify, since both winners qualified initially and costs stay fixed. Hence a positive expected change needs a quarter switch X to Y with P(X) < P(Y). Y passed both light tests. Thus X is cheaper, passes the loose light test and fails the tight one. If either project passes tight full measurement, X does too. It wins both full tests. This proves the following necessary and sufficient test for a pair at p < 1, writing Q = O + S/4.

    80.75 < Q(X) ≤ 82.45,    Q(Y) ≤ 80.75
    P(X) ≤ 95,             P(X) < P(Y)
    0 ≤ c(X) < c(Y) < 5 − u.

With O from 70 to 90, S from 0 to 30 and c from 1 to 5, all integers, there are 2,601 physical pairs. There are six possible price pairs at u = 0 and three at u = 1. Independent enumeration of all 5,295,885 unordered pairs agrees. The number with a strictly positive expected change is therefore 15,606 or 7,803 respectively for **every p below one**, and zero at one. The effects shrink even where the counts do not. See [direct totals](blind.txt) and [factorised counts](reveal.txt).

## When the two rules pull in opposite directions

Let full measurement switch Z to W, cutting physical emissions by d > 0. Let the light rule switch X to Y, increasing them by g > 0. Expected change is g − p(g + d). The break-even probability is g/(g + d). At equality the expected change is zero even with unique choices.

On this grid the following are **maximum break-even probabilities conditional on both switches**. Count distinct winning projects, excluding irrelevant rivals. The two-project example above has no full switch and lies outside the table.

| Costs and exit | Three winners | Four winners |
|---|---:|---:|
| Positive integers, exit 0 | 8/9 | 22/23 |
| Positive integers, exit 1 | 8/9 | 7/8 |
| Allow zero cost, exit 0 or 1 | 8/9 | 22/23 |

Here is a short bound. The full switch gives P(Z) ≥ 96, P(W) ≤ 95, d ≥ 1. The light switch gives P(X) ≥ 81 and P(Y) ≤ 103 because Q(Y) ≤ 80.75 and S ≤ 30. Hence g ≤ 22. If P(X) ≥ 96 then g ≤ 7. Otherwise X qualifies for both full tests. Y can never win under full measurement because X is cleaner and cheaper. Z differs from X. With three winners W must equal X, so writing a = P(X) ≤ 95 gives

    g/d ≤ (103 − a)/(96 − a) ≤ 8.

With four winners and P(X) ≤ 95 strict preference requires c(Z) < c(W) < c(X) < c(Y) < 5 − u. For positive integer costs at u = 1 that is impossible. The remaining case P(X) ≥ 96 allows 7/8. This is where our first attempted exclusion of four distinct winners went wrong.

The bounds are attained. Each row gives (O,S,c) in the order of selection.

| Exit | Full 3% → 5% | Quarter 3% → 5% | d, g |
|---|---|---|---|
| 0 or 1 | (82,14,1) → (77,18,2) | (77,18,2) → (73,30,3) | 1, 8 |
| 0 | (82,14,1) → (82,13,2) | (81,0,3) → (73,30,4) | 1, 22 |
| 1 | (78,18,1) → (78,17,3) | (76,20,2) → (73,30,3) | 1, 7 |

In the second row, raising exit to 1 ties the final light winner. Reducing all four costs by one allows zero cost and restores strict wins. With additional options one must check each winner against each rival. Losing options can be dropped without changing any strict winner.

These are synthetic comparisons with stable costs. They neither identify observed firm behaviour nor prescribe an inspection probability. A useful next test is a signal that forecasts the rule imperfectly. Does a small probability of a misleading signal eliminate the flat two-project count?

Albert Tan Sin Hon directs the programme. OpenAI Codex prepared the analysis, internal checks and lesson. Existing terms and credits remain unchanged. External review and priority are unresolved.
