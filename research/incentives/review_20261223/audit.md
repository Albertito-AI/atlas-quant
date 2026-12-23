# E01 review log | 23 December 2026, Singapore

[Record](README.md) · [Lesson](lesson.md) · [Plan](plan.txt) · [Runs](runs.csv)

## Starting point and independent checks

Base [401f3d7](https://github.com/Albertito-AI/atlas-quant/tree/401f3d76acbdef79618a5d663956c4085860bace/research/incentives) and [review 33](https://github.com/Albertito-AI/atlas-quant/pull/33) at ec1dac06be46854ac4cf58723fe4369ca4dacdc9. Checked outstanding items and review discussion. No later substantive objection found there. The [field manual](https://github.com/Albertito-AI/atlas-open-mathematics/blob/7c6b99c67068ed84e4f40f8182604d1041ea9558/research/rank_lab/manual.md) chapter 3 motivates the fixed bonus. No new data source was activated.

Each row in runs.csv gives the discovery seed and run ID, GitHub outcome, source commit, job, artifact, logged archive digest, URL and selected outputs. All eight archives since the previous checkpoint through [51221526993](https://github.com/Albertito-AI/atlas-quant/actions/runs/51221526993) matched the upload digests, internal checksums, seed and revision. A duplicate-key rejecting JSON read found no duplicates. Each result.json matched a fresh offline run byte for byte. The latest trial used 192 synthetic challenge menus, with 74 paid reversals and 28 false positives when rivals were ignored. The rule and interval error counts were both zero. This tests the original model only. Artifacts may expire or require sign-in.

From this directory on Linux, CPython 3.12.16, standard library only, in a disposable copy

~~~sh
env -i PATH="$PATH" timeout 120 python3 -I blind.py > /tmp/atlas-blind.txt
cmp blind.txt /tmp/atlas-blind.txt
env -i PATH="$PATH" timeout 120 python3 -I cutoff.py > /tmp/atlas-cutoff.txt
cmp cutoff.txt /tmp/atlas-cutoff.txt
sha256sum -c SHA256SUMS
cd ../../..
python3 -I -B -m unittest discover -s research/incentives
python3 -B research/incentives/discover.py --seed 51221526993
~~~

Repeat the final command for each recorded seed to compare with the corresponding artifact. Seven existing incentive tests passed locally. Opsbook revision 1 was briefed and verified for synthetic research with no applicable checks. Local testing was confined to the research files. Repository-wide validation belongs to the pull request checks.

The blind internal verifier received definitions and a grid without a proposed derivation. [Integer replay](blind.py) groups by physical total and utility. Its second path resolves six priorities from the original inequalities. [Output](blind.txt) uses quarter money units. The critic independently proposed the positive spacing argument and a zero-cost exception with cleaner project (96,0,1), dirtier (70,30,0), exit zero. The net pairs (5p − 1,5(1 − p)) and (−1,5(1 − p)) confirm the switch for 3/5 < p < 1. The record uses a different example inside the grid.

The lead's [fraction calculation](cutoff.py) groups by payment history and cost, then counts lower totals by binary search. Its core counting method has no shared implementation with blind.py. It checks the five common probability points against the recorded first results, and checks examples by all priority orders. Both use Python and identical rules. The first pass counted positive expected payment. That verdict alone cannot establish certain payment, so [the follow-up](cutoff.txt) retains both events. No numerical disagreement on common tests. These are internal AI checks, without external peer review.

## Literature searched and passages read on 23 December 2026

Searches covered threshold compensation, imperfect compliance, random environmental inspections, incomplete regulation, leakage and supplier emissions in pay. These sources narrow the interpretation.

* Juan-Pablo Montero, [Prices versus quantities with incomplete enforcement](https://stuff.mit.edu/people/jpmonter/papers/publishedpapers/JPubE02v85p435.pdf#page=5), Journal of Public Economics 85 (2002), 435–454, pp. 438–440. Inspection probabilities, fines and subsequent compliance enter discounted cost. The present draw determines the accounting rule. It detects no deception and imposes no fine. Read via indexed PDF text after direct retrieval failed.
* Alex Edmans, Xavier Gabaix and Dirk Jenter, [Executive Compensation, A Survey of Theory and Evidence](https://personal.lse.ac.uk/jenter/ExecCompHandbook.pdf#page=34), Handbook of the Economics of Corporate Governance 1 (2017), ch. 7, p. 416. The passage on performance shares describes a jump at a threshold followed by a variable award and a ceiling. Our binary payment omits the variable region.
* PwC and the Leadership Institute at London Business School, [Paying for net zero](https://www.pwc.co.uk/human-resource-services/pdf/paying-for-net-zero-using-incentives-to-create-accountability-for-climate-goals.pdf#page=15), 2023, p. 15, discussion of Scope 3. The authors already flag incentives to shift emissions upstream. A governance warning supplies neither this particular bound nor observations of the model.

No exhaustive citation census or priority conclusion. These works do not independently assess this project. No observed firm, contract or emissions series enters the calculation.
