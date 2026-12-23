# How often must the contract count all emissions?

**E01 · 23 December 2026, Singapore · Synthetic extension for review**

[Lesson](lesson.md) · [Plan](plan.txt) · [Sources and replay](audit.md) · [All counts](cutoff.txt) · [Discovery runs](runs.csv)

A manager must choose a project before learning how the bonus will be assessed. A contract that counts all supplier emissions four times in five can prevent a particular perverse switch. The conclusion depends on how finely costs vary and what we mean by being paid.

## Keep the decision separate from the draw

Start with the [original paid reversal](../README.md). The [16 December review](https://github.com/Albertito-AI/atlas-quant/blob/ec1dac06be46854ac4cf58723fe4369ca4dacdc9/research/incentives/review_20261216/README.md) changed measurement between targets. Here the distribution stays fixed. Compare two decisions on the same finite menu, first at a 3% cut, then at 5%. Each project supplies the same output over the same period. Own emissions O and supplier emissions S are disjoint, nonnegative and measured in the same units. Physical total P = O + S. The baseline (80,20) is a comparator only.

A common rule counts suppliers in full with probability p, otherwise at one quarter. It applies to both the project and the baseline. No strategic reporting, penalties, hedging or learning. The manager maximises expected payment less a fixed, nonnegative private cost c, incurred even on failure. Exit gives fixed utility u ≥ 0. Money units are arbitrary. Payment is 5 if 100(O + wS) ≤ (100 − t)(80 + 20w), zero otherwise.

Call the expected payment b(t). It equals

    5p × 1[P ≤ 100 − t] + 5(1 − p) × 1[O + S/4 ≤ 85(1 − t/100)].

A forced rise means the same two distinct winners A then B under every fixed priority order, with P(A) < P(B). A tie for first defeats this event since either tied option can be placed first. **Expected** requires a positive expected payment at each win. **Certain** requires the full 5 at each win in every state of positive probability. The latter preserves the original paid criterion. Neither event says the chosen project wins after observing the draw.

For a two-project menu write x,y for A's expected payments at 3 and 5, and v,w for B's, now using w as a payment. Subtracting utilities gives a necessary and sufficient test

    x − cA > u,   w − cB > u,   y − w < cA − cB < x − v.

For certain payment add x = w = 5. For a larger menu each winner must also strictly beat every remaining rival at its date.

## Where four fifths comes from

Put h = 5(1 − p), the most that the quarter-weight outcome can contribute.

* If B fails the full test at 5, its expected payment is at most h. To displace exit it needs cB + u < h.
* Otherwise B passes both full tests and the cleaner A passes both as well. The full components cancel. Each light component is either 0 or h, and can only fall. For the open cost interval above to be nonempty A must lose h and B must keep its light status. The interval is either (−h,0) or (0,h). Hence 0 < |cA − cB| < h.

Consequently **p ≥ 4/5 excludes a forced expected rise with strictly positive integer costs**, or with nonnegative integer costs and u ≥ 1. For **certain** payment, nonnegative integer costs suffice when p ≥ 4/5 because B must pass the full test. Equality in either obstacle yields at most a tie. More generally any fixed finite menu of strictly positive costs has an exclusion interval near one. Take the smallest positive spacing among distinct values in {0} together with all costs. If h is at most that spacing, both routes are blocked.

The bound is sharp at u = 0. Take A = (80,5,1) and B = (75,15,2). Physical totals are 85 and 90. Both pass full measurement twice. Quarter scores are 81.25 and 78.75 against caps 82.45 and 80.75. Utilities are (4,3) then (5p − 1,3). Exactly when p < 4/5 the switch is forced with certain payment. Exit at 3 ties B. A third project (70,0,1) ties A initially. Either defeats the named switch.

## Two ways to break the conclusion

1. **Positive real costs.** Give B cost 1 + h/2, keeping A at 1. For each p < 1, A wins initially by h/2 and B wins later by h/2. Both wins pay 5 for sure. This is a family of menus, each held fixed across its two decisions. No single cutoff below one works uniformly.
2. **Zero costs.** Keep one menu A = (80,16,0), B = (75,23,0), u = 0. A qualifies only under the loose full rule. B qualifies only under the quarter rule at both dates, exactly on its tighter boundary. Utilities are (5p,h) then (0,h). For every 1/2 < p < 1 physical emissions rise from 96 to 98. At p = 1 exit ties the projects later. These are positive expected payments, with B paid only rarely near one. This example cannot refute the certain-payment result.

## How often the definitions disagree on a grid

Count each menu once by ordering the two winners from lower to higher P. O ranges from 70 to 90, S from 0 to 30 and c from 0 to 5, all integers. Here u = 0. The final column replaces the draw with its mean weight before applying the threshold.

| p | Expected | Certain | Mean weight |
|---:|---:|---:|---:|
| 0 | 27,850 | 27,850 | 27,850 |
| 1/4 | 39,831 | 14,274 | 22,570 |
| 1/2 | 31,538 | 11,102 | 12,770 |
| 3/4 | 22,176 | 6,344 | 2,650 |
| 4/5 | 2,990 | 0 | 1,440 |
| 9/10 | 3,956 | 0 | 140 |
| 99/100 | 4,554 | 0 | 0 |
| 1 | 0 | 0 | 0 |

The increase near one is compatible with ever smaller payments to B. These counts describe fictional menus. They estimate neither real behaviour nor emissions saved. The endpoint controls agree with the earlier fixed-weight review. A probability of full measurement differs from a fractional weight applied with certainty.

**Next test.** Let the manager observe the rule before choosing. Define a switch separately for each state and compare expected physical emissions including exit under an explicit output assumption. Also ask whether a minimum expected payment to B removes the zero-cost exception.

Albert Tan Sin Hon directs the programme. OpenAI Codex prepared this computation, internal criticism and teaching material. Review pending. No external assessment or priority determination. Existing licences and credits continue unchanged.
