# Atlas Quant lessons | When better scores conceal worse outcomes

A factory clears a tougher emissions target. Its manager earns the same bonus. Yet making the same goods now releases **18 more units** of emissions. Can all three statements be true?

Try the first exercise with pencil and paper. The next five lessons use the same habit of enquiry. Identify what was measured, change one condition and look for a case that would overturn the conclusion. The first five lessons use fictional inputs. The sixth examines dated public records. All examples are for research and education.

## 1. Reconstruct the decision

A manager must select one project. Both produce the same output over the same period. Own and supplier emissions are disjoint quantities in a common physical unit. Private costs and the bonus are in money units. The baseline is a comparator and cannot be chosen.

| Choice | Own emissions | Supplier emissions | Private cost | Physical total |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 80 | 20 | N/A | 100 |
| A | 82 | 0 | 1 | 82 |
| B | 70 | 30 | 4 | 100 |

The contract counts a fraction $w$ of supplier emissions. A project receives five money units if its score $O+wS$ is at most $(1-t/100)(80+20w)$, where $t$ is the required percentage reduction. The manager maximises bonus received minus cost. A single fixed priority order breaks ties at both targets.

**Try it.** Set $w=1/4$. Calculate the two payoffs first at 3% and then at 5%. Would either project reduce total emissions against the baseline?

<details>
<summary>Check the arithmetic and the comparison</summary>

The baseline scores 85. A scores 82 and B scores 77.5.

| Target | Maximum score | Payoff A | Payoff B | Choice | Actual emissions |
| --- | ---: | ---: | ---: | --- | ---: |
| 3% | 82.45 | 4 | 1 | A | 82 |
| 5% | 80.75 | −1 | 1 | B | 100 |

The manager keeps the bonus in both decisions. Moving from A to B removes 12 units on site and adds 30 upstream. The rise of 18 is relative to **the previous choice**. Against the original baseline A saves 18 and B saves zero. A claim that emissions rose above baseline would be false.

</details>

**Find every weight that forces this switch.** A must qualify at 3% and fail at 5%. B must qualify at 5%, which also qualifies it at 3%. Solve the three inequalities before reading on.

<details>
<summary>Why one endpoint belongs and the other does not</summary>

- $82 \le 0.97(80+20w)$ requires $w \ge 22/97$.
- $82 > 0.95(80+20w)$ requires $w < 6/19$.
- $70+30w \le 0.95(80+20w)$ requires $w \le 6/11$.

The intersection is $[22/97,6/19)$. Equality earns the bonus. At the right endpoint A still qualifies at 5% and wins on cost. Testing only zero and full supplier coverage would miss the entire interval.

</details>

[Contract and prior research](research/incentives/README.md) · [Exact interval calculation](research/incentives/discover.py)

## 2. Break the rule with a third project

For a forced switch from A to B with both bonuses paid, the fitted two-project rule requires six facts. B has higher total emissions and higher cost. Its extra cost is strictly below the bonus. A qualifies at the lower target, A misses at the higher target and B qualifies at the higher target.

Why strict? Reduce the bonus in lesson 1 to three money units. At 5%, unpaid A earns −1 after cost and paid B also earns −1. A fixed priority favouring A would prevent the switch. One possible switch is insufficient when the claim covers **every** priority order.

**Challenge trial 20.** Ignore suppliers in the score, set the baseline to (57, 15), pay nine and tighten the target from 10% to 32%. The triples below give own emissions, supplier emissions and cost. Does the prediction A to B survive C?

| Project | Triple | Physical total |
| --- | --- | ---: |
| A | (42, 6, 1) | 48 |
| B | (37, 43, 5) | 80 |
| C | (40, 79, 1) | 119 |

<details>
<summary>Resolve both possible starting choices</summary>

The limits are 51.3 and 38.76. At the first target A and C tie on eight, ahead of B on four. Only B qualifies at the second target and wins on four. Priority can give A to B or C to B. The first raises emissions by 32, the second cuts them by 39. The omitted rival can even change the sign of the effect.

For a project to win uniquely with a bonus, it must qualify, every rival with equal or lower cost must fail, and its cost must be strictly below the cheapest cost on the menu plus the bonus. The last check protects against a cheap unpaid rival. Apply these tests at both targets and require physical totals to rise. Each eligibility condition is linear in $w$. Intersecting them gives at most one interval for each ordered pair, possibly a single point or the empty set.

</details>

A separate [exhaustive checker](research/incentives/oracle.py) tries every fixed priority order using integer comparisons. At each target a project's eligibility can change only at an equality. Checking those boundaries, zero, one and one point in each gap therefore covers the choice patterns on each fixed menu.

| Stage in the [reference record](research/incentives/reference.json) | What was counted |
| --- | --- |
| Fit on 160 two-project menus | 42 positive rows among 1,000. One shortest six-part rule in the ten-comparison vocabulary |
| Fresh two-project challenge | 13 forced A to B switches in 416 evaluations, zero rule errors |
| All 192 challenge menus of size two, three or four | 52 paid reversals in 1,474 menu and weight evaluations, 15 of them on intervals strictly inside (0, 1). Zero interval disagreements |
| Omit rival checks in larger menus | 41 false predictions counted by ordered pair and weight |

**Check your interpretation.** Is 52 divided by 1,474 an estimate of how frequently firms respond this way? No. The generator deliberately favours some displacement cases, and different menus contribute different numbers of test points. The 41 pair errors also use a different counting unit. A field study would need feasible alternatives, costs, actual decisions, comparable output and independently measured upstream emissions. Originality and empirical incidence remain open.

**Further challenge.** In trial 42 the two-project baseline is (81, 35), the bonus is six, targets are 10% and 21%, and the rows are (76, 10, 2) and (50, 52, 5). Rework lesson 1. You should find $[31/215,1399/2435]$ and a rise from 86 to 102. The upper endpoint now comes from B qualifying exactly.

## 3. Follow the money through a rebalance

The [synthetic experiment](docs/assets/data/visual-evidence.json) starts with 100,000 money units and four generated assets, seed 42. A 60-return window informs a minimum-variance allocation, capped at 50% per asset and reviewed every 21 observations. The first decision uses the close on 26 March 2020 and executes at the next close on 27 March. These are simulated dates.

**Try it.** At ten basis points per side, charge 0.001 times every absolute amount bought or sold. If 100,000 cash finances both a first purchase and its fee, how much can be invested?

<details>
<summary>Reconcile the cash and compare the experiments</summary>

Solve $x+0.001x=100000$. The investment is about 99,900.10 and the fee is 99.90. Charging a fee on top of a 100,000 purchase would require extra cash. The new holding earns no return before execution.

The [cost experiment](docs/assets/data/cost-scenarios.csv) ends at 96,378.95, 96,050.80, 95,561.01 and 94,751.05 for 0, 10, 25 and 50 basis points respectively. At ten basis points, fees sum to 333.86 but ending wealth falls by 328.15 relative to zero cost. Fees alter the money exposed to subsequent returns. The matched equal-weight portfolio finishes at 85,224.79. Both lost money. Minimising fitted variance never guaranteed a gain.

</details>

[Reproduce the workshop](docs/WORKSHOP_CASE.md) · [Inspect the six figures](docs/VISUAL_GUIDE.md) · [Review the mathematical conventions](docs/MATHEMATICS.md)

## 4. Separate a loss threshold from an average loss

At 95% confidence, the synthetic backtest's 443 one-period returns give a value at risk of about 1.0763% and expected shortfall of 1.2998%. The former identifies a loss threshold. The latter averages the worst 5%, giving the 23rd worst loss a weight of 0.15 alongside 22 full observations.

**Try it.** Sort losses of 10%, 4%, 1% and −2%. At confidence 62.5%, how much of the second worst loss belongs in the tail?

**Answer.** Tail mass is $4(1-0.625)=1.5$. The threshold is 4% and the tail average is $(10+0.5\times4)/1.5=8$ per cent. The negative loss represents a gain. Neither statistic places a ceiling on future losses.

A related trap arises in [option pricing](docs/assets/data/pricing-convergence.csv). A one-year European call has spot and strike 100, continuous annual rate 5%, zero dividends and annual volatility 20%. The Black–Scholes value is 10.45058. The binomial tree moves from 10.25341 at ten steps to 10.44746 at 640.

**Check the simulation.** The 200-path Monte Carlo interval runs from 7.43187 to 9.41590. Does it contain the analytic value? No. The approximate 95% interval can miss. The 100,000-path interval of 10.40248 to 10.53214 contains it. Opposite shocks are paired, giving 50,000 independent pair averages. This exercise measures sampling error within a specified model. It does not forecast a market price.

## 5. Explain why the agent lab stops

In the [five-stage lab](docs/AGENT_LAB.md), seed 2026 produces 320 synthetic observations. The filter updates beliefs as returns arrive. Three fixed forecasting models compete on predictive density. Their final weights concentrate almost entirely on one model, yet the next-state calculation still assigns about 12.65% to stress. These are different questions. All models could share the same error.

The optimiser compares ordinary conditions, a correlation shock and a crash, with 600 fitting and 600 fresh validation draws per scenario. It limits each holding to 60%. The figures below give 95% expected shortfall over one observation, measured on the [validation draws](docs/assets/agent-lab/data/allocations.csv).

| Allocation | Ordinary regime mixture | Worst of three sets |
| --- | ---: | ---: |
| Equal weights | 1.425% | 5.684% |
| Optimise only the mixture | 0.648% | 5.538% |
| Minimise worst tail loss | 1.121% | 4.261% |

**Exercise.** Which proposal wins under the mixture alone? Which wins under the worst case? Which clears a 2% maximum?

**Answer.** The mixture-only proposal wins the first comparison. The robust proposal wins the second but exceeds 2%. None clears the limit. The robust allocation's fitted worst loss was 4.187%. The [review record](docs/assets/agent-lab/data/evidence.json) uses the greater of fitted and validation losses and returns `blocked_for_review`. Raising the [budget to 5%](docs/assets/agent-lab/data/governance.csv) would change the test while leaving the risk unchanged. The scenario draws share model assumptions and omit trading costs. No trade is authorised.

## 6. Decide what the archive establishes

The [13 November launch record](research/observatory/2026-11-13/README.md) covers 90 UTC days from 15 August to 12 November 2026 for BTCUSDT and ETHUSDT. The [historical replay](research/observatory/2026-11-13/local-reproduction-report.json) uses a 60-return window, seven-observation rebalancing, an 80% cap and ten basis points per side. It reports −14.04% for minimum variance, −15.29% for matched equal weights and −14.13% for minimum variance at twice the cost.

**Exercise.** Why did the [six-role council](docs/AGENT_DESIGN.md) block review despite a smaller loss than the baseline? Why could two valid files have different hashes?

<details>
<summary>Audit the denominator and the evidence</summary>

Ninety closes yield 89 return intervals. After 60 estimation intervals, only 29 remain for evaluation, below the required 60. A relative advantage cannot supply missing observations.

The [numerical comparison](research/observatory/2026-11-13/numerical-reproduction.json) checked 294 floating-point values. Of these, 78 differed within the declared absolute and relative tolerances of $10^{-10}$. The maximum absolute difference was about $1.82\times10^{-11}$. Two derived hashes were excluded from cross-file equality, while the other discrete fields matched exactly. Each original file passed its own integrity check. Small numerical differences can change serialised bytes.

A deeper failure appeared when an empty source list once passed after rehashing. The [repair record](docs/opsbook/observed-verifier-repair.json) shows why checking required sources and replaying observations matters. Likewise a timed-out attempt with 162 of 180 candles was retained as incomplete.

</details>

**Read the clock.** The [earlier NEA receipt](research/observatory/2026-11-14/nea-43463723460-receipt.json) records a western Singapore PM2.5 reading of 41 micrograms per cubic metre at 16:00 UTC on 13 November. The [later observation](research/observatory/2026-11-15/README.md) gives 4 at 11:00 UTC on 14 November. Could a decision made at 11:15 UTC on the 14th use that second figure? No. Publication occurred at 11:30:44 UTC and receipt at about 11:36:28 UTC. Two observations cannot establish a trend or a relationship with returns.

These archived examples retain their source attributions and conditions. See the [observatory guide](docs/OBSERVATORY.md) for the collection stop recorded on 13 December 2026. The [source review](docs/opsbook/INCIDENT.md) distinguishes reading documentation from activating a feed. This lesson requires no new collection.

## Reproduce the checks

From the repository root with Python 3.11 or newer, these incentive checks use only the standard library. The reference used Python 3.12.16.

```sh
python -B research/incentives/discover.py --seed 20261214
python -B -m unittest discover -s research/incentives -v
```

Compare the emitted JSON with [reference.json](research/incentives/reference.json), including the rule, trial digest, source hashes and negative controls. Expect `finite_checks_only`. The [tests](research/incentives/test_incentives.py) include 2,430 grid comparisons and deliberately broken rules. A different seed is a fresh experiment. Retain disagreements and record the seed before reviewing outcomes.

For the financial examples, follow the [installation instructions](README.md) in a virtual environment. Choose new output directories. These commands use simulated data or existing files.

```sh
python scripts/build_visuals.py --check
python scripts/build_agent_lab.py --check
python examples/workshop_case.py --output output/lesson-costs
atlas-quant verify output/lesson-costs/cost-10bps.json
atlas-quant agent-lab --seed 2026 --observations 320 --scenario-count 600 --output output/lesson-lab
python -m unittest discover -s tests -v
python scripts/security_check.py
```

Use the backtest verifier on the workshop report. For the agent lab, follow its [separate verification procedure](docs/AGENT_LAB.md). Record the commit, environment, inputs, exact comparison and any failure. A replay demonstrates reproducibility under the recorded assumptions. Establishing priority, causal effects or useful forecasts would require different evidence.
