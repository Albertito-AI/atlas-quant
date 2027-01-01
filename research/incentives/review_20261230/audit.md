# Timing review | 30 December 2026, Singapore

[Record](README.md) · [Lesson](lesson.md) · [Plan](plan.txt) · [Run ledger](runs.csv)

Starting points were [the contract](https://github.com/Albertito-AI/atlas-quant/tree/401f3d76acbdef79618a5d663956c4085860bace/research/incentives), [PR 33](https://github.com/Albertito-AI/atlas-quant/pull/33) at ec1dac06be46854ac4cf58723fe4369ca4dacdc9, [PR 38](https://github.com/Albertito-AI/atlas-quant/pull/38) at 713a6d830a10181a7c97a094b99afd7e7057257c and [the manual](https://github.com/Albertito-AI/atlas-open-mathematics/blob/244e6d0c961a3f487fa68c19fb83516ea193d4b3/research/rank_lab/manual.md) chapter 3. No fresh review objection was visible on the timing draft. Opsbook revision 1 returned no additional checks for synthetic research. No empirical source was activated.

## Independent checks and one failed prediction

The initial internal verifier received definitions and a finite question without the proposed proof. [blind.py](blind.py) uses exact fractions, shuffled unordered pairs and direct utility comparisons. It rejects any tie for first or failure to beat exit. The separate critic derived the same two-project implication and supplied three- and four-project counterexamples. The lead [recounted](reveal.py) physical pairs and cost combinations. The 22 positive increment bins match at both exit values. Both implementations use Python and share the question and grid, without shared solver code.

For larger menus remove nonwinners. Group projects by four eligibility bits and cost. Distinct strict winners cannot share a type, since they would tie wherever either won. Enumerate all ordered choices of winning types, identifying repeated types as the same project. Keep those beating every eligible rival at their decision. All selected costs must be below 5 − u. Each remaining type can realise its smallest or largest physical total independently. To maximise g/d on a type assignment, note d stays positive since the first full winner loses eligibility. Holding all other totals fixed makes this ratio a quotient of affine functions with positive denominator. It is monotone or constant, so an endpoint suffices. Trying every endpoint combination therefore covers the maximum even with repeated winners and gaps between realisable totals.

The first assertion excluded four different winners at positive costs and exit 1. It failed. A quarter winner can miss the tight full cap, letting two projects with equal costs win in different states without tying for first. The last row of the record gives the counterexample. All 120 priorities confirm it. [Final transcript](reveal.txt) records the corrected conditional bound 7/8. The critic's original 22/23 example at exit zero stands. The blind count concerned pairs only. These are internal AI checks.

## Replay

CPython 3.12.16, Linux, isolated standard library. From this directory in a disposable checkout

~~~sh
env -i PATH="$PATH" timeout 120 python3 -I blind.py > blind.out
env -i PATH="$PATH" timeout 120 python3 -I reveal.py > reveal.out
cmp blind.out blind.txt
cmp reveal.out reveal.txt
sha256sum -c SHA256SUMS
cd ../../..
python3 -I -B -m unittest discover -s research/incentives
python3 -B research/incentives/discover.py --seed 52661304184
~~~

Seven existing tests passed locally. Substitute each ledger seed for the last command. All seven scheduled discovery runs since the last review through [52661304184](https://github.com/Albertito-AI/atlas-quant/actions/runs/52661304184) succeeded. Archive digests, manifests, context commits, seeds, unique JSON keys and source hashes checked. Each result.json reproduced byte for byte. These checks concern the baseline contract. The latest 192 synthetic menus gave 69 paid reversals and 22 false positives when ignoring competitors. No rule or interval errors appeared. Archives may expire or require authentication.

## Prior work inspected on 30 December 2026

Searches covered performance measure distortion, advance information, monitoring schedules and environmental inspection timing.

* George P. Baker, [Incentive Contracts and Performance Measurement](https://www.edegan.com/pdfs/Baker%20%281992%29%20-%20Incentive%20Contracts%20and%20Performance%20Measurement.pdf#page=2), Journal of Political Economy 100 (1992), pp. 598–614, especially p. 599. The divergence between how actions affect the objective and how they affect the proxy can matter even under risk neutrality. Here two announced proxies rank discrete projects. Read via indexed PDF text.
* Sang-Hyun Kim, [Time to Come Clean? Disclosure and Inspection Policies for Green Production](https://corporate-sustainability.org/wp-content/uploads/arcs-2014-Kim.pdf#page=10), February 2013 working paper, section 3.4, p. 10. Predictable inspection times and memoryless random timing give firms different information. Our experiment reveals a scoring weight and contains no inspection, reporting decision or fine.

The passages support the comparison. Neither establishes these grid thresholds or supplies real observations. This targeted search cannot settle priority.
