# GOOG Moving-Average Backtest

I revisited a Python assignment from my Hofstra course to answer a question: how did a 10-day moving-average strategy compare with buying GOOG once and holding it through 2016?

![Daily value of the strategy and buy-and-hold portfolios](equity_curve.png)

## How it works

Both portfolios start with $10,000 and trade whole shares. The strategy compares each day's opening price with the average of up to 10 previous trading days. With a 1% threshold, it buys when the open is more than 1% below the average and sells when it is more than 1% above. The benchmark buys on the first day and holds through the end of the period.

The simulation assumes trades execute at the observed opening price and excludes fees and slippage.

## Results

| Period | Moving-average strategy | Buy and hold |
| --- | ---: | ---: |
| Full year, fixed 1% threshold | 9.03% | 5.17% |
| July–December, threshold selected using January–June data | 4.17% | 12.68% |

The fixed 1% strategy ended the year at $10,902.99. Its largest decline from a previous peak was 8.15%, measured using daily opening prices.

## What I learned

I tried 100 thresholds on the full year. A 4.4% threshold gave the highest return, 30.06%. That made me wonder which threshold I would have picked on June 30, with only six months of prices available.

The first-half data also selected 4.4%. I then started both portfolios again on July 1 with $10,000 each. By December, buy and hold had earned 12.68%, compared with 4.17% for the strategy.

## Run the project

From the folder containing `backtest.py` and `GOOG.csv`, run:

```bash
python -m pip install matplotlib
python backtest.py
```

The script prints the results and saves the chart as `equity_curve.png`.