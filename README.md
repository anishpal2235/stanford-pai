# The Nervous Nineties

## Probability for AI One-Day International Cricket

This project studies whether a batter in the nineties is more likely to be dismissed on the next legal delivery than a batter in the eighties.

## Research question

A batter on 96 is one boundary away from a century. The analysis asks whether the probability of a striker dismissal changes after the batter reaches the nineties.

## Data

The analysis uses the Cricsheet ODI ball-by-ball JSON archive.

- Matches: 3,237 ODIs played from June 2002 to November 2026
- Men's matches: 2,617
- Women's matches: 620
- Training matches: 2,619
- Held-out test matches: 618
- Access date: 20 November 2026

Each legal delivery was grouped by the striker's score before the ball. The study excludes wides, no-balls, and super overs. Only dismissals of the striker count as dismissals. Runs scored from the bat on a no-ball still update the batter's score for the next delivery.

## Method

For each score range, the model estimates one dismissal probability:

```text
dismissal probability = striker dismissals on legal balls / legal balls
```

The analysis compares balls beginning with a striker score from 80-89 against balls beginning from 90-99. A fixed match-ID rule assigns whole matches to training or testing, preventing deliveries from the same match from appearing in both groups. The test set is used once to check whether the direction of the training result holds out of sample.

## Main result

In the held-out matches:

- 80-89: 121 dismissals in 4,332 legal balls, or 2.79%
- 90-99: 65 dismissals in 3,321 legal balls, or 1.96%
- Difference: a decrease of 0.84 percentage points

This is approximately eight fewer dismissals per 1,000 legal balls in the nineties. The training data shows the same direction, with dismissal rates of 2.86% in the eighties and 2.29% in the nineties.

The test data also shows a lower boundary rate in the nineties, falling from 11.98 to 11.17 boundaries per 100 legal balls. Dot balls become less frequent as well, falling from 35.92 to 33.06 per 100 legal balls. These scorecard statistics do not establish why individual batters changed their decisions.

## Interpretation and limits

The held-out result supports a lower pooled striker-dismissal rate in the nineties for the matches studied. It does not prove that approaching a century directly causes safer batting. The model pools players, opponents, match situations, and other factors. Batters who reach the nineties have also already survived the eighties. The analysis describes observed dismissal rates and does not identify an individual batter's decision process.

## Source

The original analysis is available in [PAI_Final.pdf](PAI_Final.pdf). Ball-by-ball data comes from the [Cricsheet ODI archive](https://cricsheet.org/downloads/), licensed under the [Open Data Commons Attribution License 1.0](https://cricsheet.org/licensing/).

## Citation

If you use this analysis, cite the accompanying paper and acknowledge Cricsheet as the data source.
