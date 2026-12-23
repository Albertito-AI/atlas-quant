# Can we average the measuring rule?

[Source record](README.md) · [Checked figures](blind.txt) · [Separate answer](answer.md)

**Internal review draft.** A supplier's emissions count either in full or at one quarter, with equal probability. The manager chooses before the draw, maximises expected money and pays project cost even on failure. Exit pays zero. Output and costs stay fixed. A tie can be broken either way.

A earns 5 only if measured emissions fall enough below the measured baseline (80,20). So does B. The full caps are 97 then 95. Quarter caps are 82.45 then 80.75.

Try A = (80,16,1) and B = (75,23,2), where the third number is cost. A has physical total 96 and quarter score 84. B has total 98 and quarter score 80.75. A passes only the first full test. B passes both quarter tests. Subtract costs from half the prize and the first choice pays 1.5 against 0.5. At the second decision A gives −1, B still gives 0.5. Both choices beat exit when selected. Each might actually receive zero.

Now use the average supplier weight 5/8 every time. The baseline becomes 92.5. The caps become 89.725 and 87.875. A scores 90 and B scores 89.375. B wins first and exit wins second. Applying the threshold before averaging changed the answer.

Run `python3 -I blind.py` here. Divide printed utility entries by four. Run `python3 -I cutoff.py` for the separate counts of certain and expected payments. These examples identify a logical possibility only.

**Exercise.** Try A = (79,15,1), B = (75,20,2). Does averaging ever manufacture a switch? What happens with the mean rule if exit pays 3?
