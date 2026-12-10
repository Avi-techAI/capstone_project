# Required capstone component 21.1: Week 10 reflection

**Week 10: running my checks before I choose, and writing down why**

My tenth queries draw on 19 points for F1 and F2 and up to 49 for F8. I describe them in words, not exact values. For F1, I took one more short step along my fitted curve. For F2, I read my Week 9 point again. I lowered x2 further on F3, raised x2 a little on F4 and moved x2 just below the upper edge on F5. I lowered x1 again on F6, lowered x5 a little on F7 and raised x2 a little on F8.

## 1. What reasoning guided this round

Until now I picked inputs first and checked them afterwards, and each check found a problem. This round I wrote my checks into one script and ran it before choosing. It compares runs that differ in one input, tests each gain against the noise and names inputs never moved near the best point.

It changed three of my first choices:

- **F3.** My Week 9 step on x2 gained only 0.00026, less than a fifth of the noise. I do not count it as a real gain, so I take a bigger step on x2.
- **F4.** My first pick moved all four inputs, so the result could not show which one mattered. Lowering x2 in Week 9 cut the output from 0.7055 to 0.393, so I now move x2 alone to a little above my best value.
- **F5.** I had written that the corner is the top. Lowering x3 cost about 10%, but x2 has never moved off the edge, so I test it the same way.

Earlier patterns guide the other five. On F6, moving x1 alone ended four weeks without a gain, by 3.4 times the noise, so I take a similar step. F7 lost 0.85 when x5 took a large step up, so I keep lowering it in small steps. F8 follows its only clean signal on x2. F1 repeats the step that gave its Week 9 best, and F2 is a reread.

## 2. How transparent my process is

- **Every decision is written down.** `data/submissions.json` holds every input, output and reason in 80 records, and `weeks/` has one progress file per week.
- **A researcher would need** the starting data, that file, the scripts in `scripts/` with their fixed random seeds, and my noise estimate for each function.
- **The noise estimate matters most.** Without it nobody can tell real gains from measurement error.

## 3. A key assumption

I assume the noise is the same everywhere in the input space. I set it once per function, mostly from points read twice, and use that one number to judge every later gain. On F3 it rests on a single pair of readings. If the true noise is larger, some trends I followed are not real.

## 4. Gaps and bias in my data

- **My sampling is clustered.** On F8, seven of the eight inputs have never moved near the best point. On F7 it is four of six, and on F4 three of four.
- **My 72 results sit along a narrow path** that each round extends by one step. A better region could exist elsewhere and my data would not show it.
- **F6 is the warning.** It sat flat for four weeks until one move found a real gain.

## 5. One significant limitation

Changing one input at a time is easy to explain, but it cannot find directions where two inputs must move together. If a function improves only along a diagonal, my method shows each input as already at its best. F1 is my only two input move, because its best points lie on a clear line.

With three rounds left, I keep this method for clear trends and will turn to the blind spots if a trend stops.
