# Did the tougher target cause the change?

[Research record and assumptions](README.md) · [Separate answer](answer.md) · Internal exercise under review

A committee sees two bonus payments and emissions rising from 89 to 91. What can it infer? Use equal output, disjoint emissions, outside payoff zero and a bonus of five. All choices have a fixed priority if they tie.

| Project | Own | Supplier | Cost | Quarter score | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 79 | 10 | 3 | 81.5 | 89 |
| B | 85 | 6 | 1 | 86.5 | 91 |

With a quarter of supplier emissions counted, the baseline is 85. At 3% the cap is 82.45. A earns two net, B loses one and the outside choice pays zero. Tighten only the percentage and the cap falls to 80.75. Neither qualifies, so the manager walks away.

Now count all supplier emissions. The baseline becomes 100. Both projects clear either 97 or 95. B pays four net and A two. B wins even without the tougher percentage. The measurement change explains why the cheaper project can now win. The example tracks a choice between fictional alternatives and supplies no estimate of actual emissions.

Run `python3 -I transition.py` here. Find the line with winners A, O, B, B. Compare that line with the outside payoff of two. Which earlier choice now depends on priority?

**Exercise.** Add C with (own, supplier, cost) = (87,9,0). Calculate all four decisions. Does the measurement change alone still select B? Does the joint comparison still yield a forced paid rise?
