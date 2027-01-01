# Why does an announcement matter?

[Research record](README.md) · [Separate answer](answer.md) · Internal review draft

A factory has two ways to deliver the same order. Option A emits 80 units on site and 5 upstream. It costs 1. B emits 75 and 15, and costs 2. The factory receives 5 for meeting its target. It pays costs even if it fails. Declining the order pays zero. Assume the manager maximises expected money.

If suppliers count in full, the caps are 97 then 95. A and B pass both. A costs less and wins twice. If suppliers count for a quarter, the caps are 82.45 then 80.75. A scores 81.25 and B scores 78.75. B wins only the second time.

Suppose the manager sees which rule applies before choosing. If full measurement occurs 90% of the time, the initial physical total is always 85. The later expected total is 0.9 × 85 + 0.1 × 90 = 85.5. The arithmetic is a hypothetical average across decisions. Every actual choice still emits either 85 or 90.

Now require commitment before the announcement. At the second target A pays 5 with probability 0.9. Its expected net return is 3.5, beating B's 3. A stays. The timing alone matters.

Run `python3 -I reveal.py` for the boundary and all priority checks. Run `python3 -I blind.py` for the grid. Compare [the timing results](reveal.txt) and [the enumeration](blind.txt).

**Exercise.** At a full-rule probability of 80%, does committing first force A to stay? If exit pays 3, does acting after disclosure still force B to win the tight light test? In the three-winner example in the [record](README.md), what is the expected physical change at 80%?
