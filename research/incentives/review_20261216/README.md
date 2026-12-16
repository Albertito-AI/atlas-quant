# When the target changes and the ruler changes with it

**E01 · 16 December 2026 · Synthetic research note for review**

[Lesson](lesson.md) · [Test plan](plan.txt) · [Blind replay](blind.py) · [Factorial check](transition.py) · [Sources and audit](sources.md)

A second contract can measure every unit of emissions and still pay for a dirtier choice than the first. In our example, it is the change in what the contract counts that admits a cheaper project. The stricter percentage alone would never explain the switch.

## What changed

Start with the [original contract](https://github.com/Albertito-AI/atlas-quant/blob/401f3d76acbdef79618a5d663956c4085860bace/research/incentives/README.md). A project has own emissions O, supplier emissions S and private cost c. Physical emissions P = O + S count disjoint amounts over the same period and output. A project qualifies when

    100(O + wS) ≤ (100 − t)(80 + 20w).

The baseline supplies a comparison. The manager may instead take an outside payoff u. Every project pays 5 minus c if eligible and minus c otherwise. All costs are fixed and nonnegative. Outside utility is in the same money units. Every fixed priority order over all options is admissible. A forced paid switch requires the same two distinct qualifying winners under every such order. A tie at either date defeats it because a tied alternative can be ranked first.

What happens if t goes from 3 to 5 and w from ¼ to 1? With fixed w, the second eligible set is contained in the first. The original proof then requires the second paid choice to cost **more**. When w changes as specified, that implication reverses.

## Exact two-project test

For u ≥ 0 and P(A) < P(B), the paid switch A to B occurs exactly when

    O(A) + S(A)/4 ≤ 82.45 < O(B) + S(B)/4
    P(A) < P(B) ≤ 95
    0 ≤ c(B) < c(A) < 5 − u.

B must qualify at full weight. Therefore the cleaner A qualifies then too. B must be strictly cheaper to win. It must have missed the earlier cap, or A could never have won. A must strictly beat the outside payoff. Conversely these comparisons ensure both strict wins since unpaid projects yield at most zero. This argument allows real inputs. With extra projects, compare both winners with every rival at their respective dates.

There is a stronger diagnostic. With any fixed menu and fixed costs, tightening a **full-weight** cap cannot increase physical emissions between two forced paid winners. The cleaner earlier winner would still qualify and the later winner would also have been eligible earlier, requiring opposite strict cost rankings. Under the joint transition, a move to full weight alone at 3% already dislodges A whenever B beats it at 5%. With two projects B then wins at 3% too. A third option might instead win at 3%.

## Evidence and limits

The [direct count](blind.txt) considers all 3,906 integer projects and 15,252,930 ordered distinct pairs, with physical ranges and seed in the plan. It discards pairs failing the physical and paid requirements, then checks all-priority agreement by testing permutations until a dissent or exhaustion. The [second calculation](transition.txt) groups physical pairs by eligibility using exact fractions, then enumerates costs and compares utilities. These are counts of qualifying ordered pairs, with no population weights.

| Supplier weights at 3% and 5% | Outside 0 | Outside 1 | Second cost |
| --- | ---: | ---: | --- |
| ¼ and ¼ | 27,850 | 16,710 | Higher |
| 1 and 1 | 0 | 0 | No switch |
| ¼ and 1 | 188,240 | 112,944 | Lower |

With u = 0 there are 18,824 qualifying physical pairs in the joint case, each with ten strict cost pairs. For u = 1 only six cost pairs remain. The two implementations agree on all three totals at zero. Only the second computes the outside-one sensitivity. No frequency here estimates the prevalence of such contracts or firm behaviour.

In transition.txt policies 0, 1, 2 and 3 are respectively (3,¼), (5,¼), (3,1) and (5,1). The two dictionaries give counts at outside 0 and 1, grouped by second cost relative to first. Empty means zero. Rows 0→2 and 1→3 vary measurement alone. The exploratory 3→0 row reverses both changes and lies outside the tightening hypothesis. O denotes the outside choice. Concatenated letters indicate tied maximisers.

The earlier example (82,0,1) and (70,30,4) still switches at fixed quarter weight. With full measurement at the second date the second project misses 95 and the first stays. The lesson checks outside ties and a third rival. At fixed full coverage a cost drop for B from 4 to 1 between dates can itself reverse choice in the lesson. That violates cost stability. The fixed-weight result survives its own assumptions.

**Open review.** Which comparison survives a participation payment conditional on effort? Can a new rival change the measurement-only winner without changing the joint switch? Record competing actions, costs, comparable physical quantities and both historical scoring rules before drawing an empirical inference. Neither a payment nor an emissions time series alone identifies a choice effect.

**Status and credit.** Internal computational checks only. No external review or priority determination. Albert Tan Sin Hon directs the programme. OpenAI Codex produced this extension, checks and teaching note. Existing attribution and repository terms remain in place.
