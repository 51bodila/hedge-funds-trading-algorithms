# 101 formulas

Every formula gives each ticker a number per day. A high number means buy more, a low number means sell or short.

The code is in [algos/alpha101.py](../algos/alpha101.py). The formula text is printed as in the paper [101 Formulaic Alphas](https://arxiv.org/abs/1601.00991).

The two results are returns per year after fees when one formula is traded alone: 60 crypto coins, January 2023 to November 2026, 0.10% per trade, and 505 US stocks, March 2014 to February 2018, 0.05% per trade. How they were measured: [results](../results/README.md).

### Formula 1

Look at the last 5 days for the strongest price, or the wildest swings after a fall. Buy the tickers where that day was most recent.

```text
(rank(Ts_ArgMax(SignedPower(((returns < 0) ? stddev(returns, 20) : close), 2.), 5)) - 0.5)
```

Alone after fees: crypto -37.3% a year, US stocks -12.1% a year. Before fees: -11.8% and -1.4%.

### Formula 2

Volume growth and the daily move usually go together. Buy when they have moved in opposite directions for 6 days.

```text
(-1 * correlation(rank(delta(log(volume), 2)), rank(((close - open) / open)), 6))
```

Alone after fees: crypto -20.5% a year, US stocks -5.7% a year. Before fees: -0.9% and +1.5%.

### Formula 3

Buy when the open price and the volume have moved in opposite directions for 10 days, compared with other tickers.

```text
(-1 * correlation(rank(open), rank(volume), 10))
```

Alone after fees: crypto -22.7% a year, US stocks -7.0% a year. Before fees: -7.0% and -1.3%.

### Formula 4

Buy tickers whose daily low is weak compared with their own last 9 days.

```text
(-1 * Ts_Rank(rank(low), 9))
```

Alone after fees: crypto -7.1% a year, US stocks -6.8% a year. Before fees: +18.2% and +1.0%.

### Formula 5

Buy tickers that open below their 10-day average price and close below the average price of the day.

```text
(rank((open - (sum(vwap, 10) / 10))) * (-1 * abs(rank((close - vwap)))))
```

Alone after fees: crypto -37.4% a year, US stocks -7.9% a year. Before fees: -10.6% and +2.5%.

### Formula 6

Buy when the open price and the volume have moved in opposite directions for 10 days.

```text
(-1 * correlation(open, volume, 10))
```

Alone after fees: crypto -17.6% a year, US stocks -6.0% a year. Before fees: -0.5% and -0.2%.

### Formula 7

When volume is above its 20-day average, bet against the 7-day move, more strongly if that move was unusually big.

```text
((adv20 < volume) ? ((-1 * ts_rank(abs(delta(close, 7)), 60)) * sign(delta(close, 7))) : (-1 * 1))
```

Alone after fees: crypto -22.3% a year, US stocks -0.9% a year. Before fees: -12.3% and -0.6%.

### Formula 8

Buy when the product of recent opens and recent returns has dropped compared with 10 days ago.

```text
(-1 * rank(((sum(open, 5) * sum(returns, 5)) - delay((sum(open, 5) * sum(returns, 5)), 10))))
```

Alone after fees: crypto -18.0% a year, US stocks -6.9% a year. Before fees: +0.7% and -0.3%.

### Formula 9

Follow today's move if the last 5 days all went the same way. Otherwise bet against it.

```text
((0 < ts_min(delta(close, 1), 5)) ? delta(close, 1) : ((ts_max(delta(close, 1), 5) < 0) ? delta(close, 1) : (-1 * delta(close, 1))))
```

Alone after fees: crypto -40.7% a year, US stocks -15.9% a year. Before fees: -10.1% and +1.0%.

### Formula 10

Follow today's move if the last 4 days all went the same way. Otherwise bet against it. Then compare with other tickers.

```text
rank(((0 < ts_min(delta(close, 1), 4)) ? delta(close, 1) : ((ts_max(delta(close, 1), 4) < 0) ? delta(close, 1) : (-1 * delta(close, 1)))))
```

Alone after fees: crypto -39.3% a year, US stocks -14.5% a year. Before fees: -4.9% and +0.6%.

### Formula 11

Buy when the gap between the average price and the close was extreme in the last 3 days and volume is rising.

```text
((rank(ts_max((vwap - close), 3)) + rank(ts_min((vwap - close), 3))) * rank(delta(volume, 3)))
```

Alone after fees: crypto -28.9% a year, US stocks -9.3% a year. Before fees: +2.2% and +2.9%.

### Formula 12

Bet against today's move if volume grew. Follow it if volume fell.

```text
(sign(delta(volume, 1)) * (-1 * delta(close, 1)))
```

Alone after fees: crypto -35.6% a year, US stocks -15.8% a year. Before fees: -4.6% and +0.6%.

### Formula 13

Buy when the close and the volume have moved in opposite directions for 5 days.

```text
(-1 * rank(covariance(rank(close), rank(volume), 5)))
```

Alone after fees: crypto -28.9% a year, US stocks -6.9% a year. Before fees: -4.5% and +0.6%.

### Formula 14

Buy when returns have slowed down over 3 days while the open price and the volume move together.

```text
((-1 * rank(delta(returns, 3))) * correlation(open, volume, 10))
```

Alone after fees: crypto -29.3% a year, US stocks -11.1% a year. Before fees: -0.1% and -0.6%.

### Formula 15

Buy when the daily high and the volume have moved in opposite directions over the last few days.

```text
(-1 * sum(rank(correlation(rank(high), rank(volume), 3)), 3))
```

Alone after fees: crypto -25.0% a year, US stocks -6.9% a year. Before fees: -6.8% and +1.0%.

### Formula 16

Buy when the daily high and the volume have moved in opposite directions for 5 days.

```text
(-1 * rank(covariance(rank(high), rank(volume), 5)))
```

Alone after fees: crypto -29.1% a year, US stocks -6.4% a year. Before fees: -5.6% and +1.4%.

### Formula 17

Sell tickers near a 10-day high whose rise is speeding up on unusually high volume.

```text
(((-1 * rank(ts_rank(close, 10))) * rank(delta(delta(close, 1), 1))) * rank(ts_rank((volume / adv20), 5)))
```

Alone after fees: crypto -40.0% a year, US stocks -14.6% a year. Before fees: -3.1% and +0.6%.

### Formula 18

Buy after calm days that closed below the open.

```text
(-1 * rank(((stddev(abs((close - open)), 5) + (close - open)) + correlation(close, open, 10))))
```

Alone after fees: crypto -31.1% a year, US stocks -12.0% a year. Before fees: -8.3% and +1.0%.

### Formula 19

Bet against the move of the last 7 days, most strongly in last year's winners.

```text
((-1 * sign(((close - delay(close, 7)) + delta(close, 7)))) * (1 + rank((1 + sum(returns, 250)))))
```

Alone after fees: crypto -31.8% a year, US stocks -5.3% a year. Before fees: -11.1% and +1.8%.

### Formula 20

Buy tickers that open low compared with yesterday's high, close and low.

```text
(((-1 * rank((open - delay(high, 1)))) * rank((open - delay(close, 1)))) * rank((open - delay(low, 1))))
```

Alone after fees: crypto -25.2% a year, US stocks -11.3% a year. Before fees: +11.1% and +4.3%.

### Formula 21

Compare the 2-day average with the normal 8-day range. Sell above it, buy below it, and inside it buy only when volume is normal or higher.

```text
((((sum(close, 8) / 8) + stddev(close, 8)) < (sum(close, 2) / 2)) ? (-1 * 1) : (((sum(close, 2) / 2) < ((sum(close, 8) / 8) - stddev(close, 8))) ? 1 : (((1 < (volume / adv20)) || ((volume / adv20) == 1)) ? 1 : (-1 * 1))))
```

Alone after fees: crypto -25.6% a year, US stocks -6.8% a year. Before fees: -6.5% and +1.8%.

### Formula 22

Buy when the link between daily highs and volume has weakened over 5 days, more so for jumpy tickers.

```text
(-1 * (delta(correlation(high, volume, 5), 5) * rank(stddev(close, 20))))
```

Alone after fees: crypto -34.8% a year, US stocks -8.4% a year. Before fees: -11.3% and +1.6%.

### Formula 23

If today's high is above its 20-day average, bet against the 2-day rise of the high. Otherwise do nothing.

```text
(((sum(high, 20) / 20) < high) ? (-1 * delta(high, 2)) : 0)
```

Alone after fees: crypto -20.3% a year, US stocks -12.3% a year. Before fees: +11.0% and -0.3%.

### Formula 24

If the 100-day average has barely grown, sell tickers far above their 100-day low. Otherwise bet against the 3-day move.

```text
((((delta((sum(close, 100) / 100), 100) / delay(close, 100)) < 0.05) || ((delta((sum(close, 100) / 100), 100) / delay(close, 100)) == 0.05)) ? (-1 * (close - ts_min(close, 100))) : (-1 * delta(close, 3)))
```

Alone after fees: crypto -21.7% a year, US stocks -0.3% a year. Before fees: -9.5% and +2.9%.

### Formula 25

Buy heavily traded tickers that fell today and closed well below the high of the day.

```text
rank(((((-1 * returns) * adv20) * vwap) * (high - close)))
```

Alone after fees: crypto -35.2% a year, US stocks -12.9% a year. Before fees: +1.2% and +2.2%.

### Formula 26

Avoid tickers whose volume and daily highs have just climbed together.

```text
(-1 * ts_max(correlation(ts_rank(volume, 5), ts_rank(high, 5), 5), 3))
```

Alone after fees: crypto -14.8% a year, US stocks -5.6% a year. Before fees: +2.7% and +0.1%.

### Formula 27

Sell when volume and average price have been rising together. Buy when they have not.

```text
((0.5 < rank((sum(correlation(rank(volume), rank(vwap), 6), 2) / 2.0))) ? (-1 * 1) : 1)
```

Alone after fees: crypto -12.6% a year, US stocks -4.7% a year. Before fees: +3.0% and -0.3%.

### Formula 28

Buy when the close is below the middle of the day's range, adjusted by how volume follows the lows.

```text
scale(((correlation(adv20, low, 5) + ((high + low) / 2)) - close))
```

Alone after fees: crypto -48.5% a year, US stocks -10.2% a year. Before fees: -22.2% and +1.7%.

### Formula 29

Mix the losers of the last 5 days with tickers that had an unusually bad day 6 days ago.

```text
(min(product(rank(rank(scale(log(sum(ts_min(rank(rank((-1 * rank(delta((close - 1), 5))))), 2), 1))))), 1), 5) + ts_rank(delay((-1 * returns), 6), 5))
```

Alone after fees: crypto -26.9% a year, US stocks -11.0% a year. Before fees: +1.7% and +1.2%.

### Formula 30

Buy when the last 3 daily moves were mostly down, weighted by how much of the monthly volume came this week.

```text
(((1.0 - rank(((sign((close - delay(close, 1))) + sign((delay(close, 1) - delay(close, 2)))) + sign((delay(close, 2) - delay(close, 3)))))) * sum(volume, 5)) / sum(volume, 20))
```

Alone after fees: crypto -22.9% a year, US stocks -9.0% a year. Before fees: +1.0% and +0.0%.

### Formula 31

Buy the losers of the last 10 days and of the last 3 days, adjusted by how volume follows the lows.

```text
((rank(rank(rank(decay_linear((-1 * rank(rank(delta(close, 10)))), 10)))) + rank((-1 * delta(close, 3)))) + sign(scale(correlation(adv20, low, 12))))
```

Alone after fees: crypto -21.7% a year, US stocks -4.8% a year. Before fees: -5.0% and +0.3%.

### Formula 32

Buy tickers below their 7-day average, plus tickers with a strong 230-day link between today's price and the close of 5 days ago.

```text
(scale(((sum(close, 7) / 7) - close)) + (20 * scale(correlation(vwap, delay(close, 5), 230))))
```

Alone after fees: crypto -7.7% a year, US stocks -2.6% a year. Before fees: +7.5% and +2.1%.

### Formula 33

Buy tickers that closed below their open.

```text
rank((-1 * ((1 - (open / close))^1)))
```

Alone after fees: crypto -41.2% a year, US stocks -15.8% a year. Before fees: -4.6% and -0.8%.

### Formula 34

Buy tickers that have calmed down in the last 2 days and fell today.

```text
rank(((1 - rank((stddev(returns, 2) / stddev(returns, 5)))) + (1 - rank(delta(close, 1)))))
```

Alone after fees: crypto -42.1% a year, US stocks -13.0% a year. Before fees: -7.8% and +2.1%.

### Formula 35

Buy when volume is unusually high while price and returns are low compared with their own recent history.

```text
((Ts_Rank(volume, 32) * (1 - Ts_Rank(((close + high) - low), 16))) * (1 - Ts_Rank(returns, 32)))
```

Alone after fees: crypto -40.4% a year, US stocks -9.0% a year. Before fees: -10.5% and +3.2%.

### Formula 36

A weighted mix of five signals: open-to-close moves, volume, returns from 6 days ago, average price and the 200-day average.

```text
(((((2.21 * rank(correlation((close - open), delay(volume, 1), 15))) + (0.7 * rank((open - close)))) + (0.73 * rank(Ts_Rank(delay((-1 * returns), 6), 5)))) + rank(abs(correlation(vwap, adv20, 6)))) + (0.6 * rank((((sum(close, 200) / 200) - open) * (close - open)))))
```

Alone after fees: crypto -12.8% a year, US stocks -8.7% a year. Before fees: +13.8% and +0.9%.

### Formula 37

Combine a 200-day link between the previous open-to-close move and the price with today's move from open to close.

```text
(rank(correlation(delay((open - close), 1), close, 200)) + rank((open - close)))
```

Alone after fees: crypto -20.9% a year, US stocks -11.2% a year. Before fees: +11.8% and +0.1%.

### Formula 38

Sell tickers near a 10-day high that closed above their open.

```text
((-1 * rank(Ts_Rank(close, 10))) * rank((close / open)))
```

Alone after fees: crypto -36.6% a year, US stocks -12.0% a year. Before fees: -4.1% and +0.3%.

### Formula 39

Bet against the 7-day move when volume is not high, most strongly in last year's winners.

```text
((-1 * rank((delta(close, 7) * (1 - rank(decay_linear((volume / adv20), 9)))))) * (1 + rank(sum(returns, 250))))
```

Alone after fees: crypto -15.4% a year, US stocks -3.9% a year. Before fees: +0.9% and +1.7%.

### Formula 40

Sell tickers whose daily highs jump around and rise together with volume.

```text
((-1 * rank(stddev(high, 10))) * correlation(high, volume, 10))
```

Alone after fees: crypto -12.3% a year, US stocks -5.4% a year. Before fees: +1.0% and +0.1%.

### Formula 41

Buy when the middle of the day's range is above the average traded price.

```text
(((high * low)^0.5) - vwap)
```

Alone after fees: crypto -31.2% a year, US stocks -14.2% a year. Before fees: +2.3% and +2.5%.

### Formula 42

Buy when the close is below the average price of the day, more so for tickers with a low price.

```text
(rank((vwap - close)) / rank((vwap + close)))
```

Alone after fees: crypto -21.0% a year, US stocks +2.6% a year. Before fees: -3.2% and +7.3%.

### Formula 43

Buy the losers of the last 7 days when their volume is unusually high.

```text
(ts_rank((volume / adv20), 20) * ts_rank((-1 * delta(close, 7)), 8))
```

Alone after fees: crypto -40.7% a year, US stocks -8.9% a year. Before fees: -14.7% and +2.0%.

### Formula 44

Buy when the daily high has moved against the volume for 5 days.

```text
(-1 * correlation(high, rank(volume), 5))
```

Alone after fees: crypto -26.3% a year, US stocks -7.9% a year. Before fees: -4.8% and +0.9%.

### Formula 45

Sell when the short average, the long average and volume all rise together.

```text
(-1 * ((rank((sum(delay(close, 5), 20) / 20)) * correlation(close, volume, 2)) * rank(correlation(sum(close, 5), sum(close, 20), 2))))
```

Alone after fees: crypto -37.2% a year, US stocks -13.9% a year. Before fees: +1.2% and +0.6%.

### Formula 46

If the price has just turned up sharply, sell. If a rise is fading, buy. Otherwise bet against today's move.

```text
((0.25 < (((delay(close, 20) - delay(close, 10)) / 10) - ((delay(close, 10) - close) / 10))) ? (-1 * 1) : (((((delay(close, 20) - delay(close, 10)) / 10) - ((delay(close, 10) - close) / 10)) < 0) ? 1 : ((-1 * 1) * (close - delay(close, 1)))))
```

Alone after fees: crypto -28.0% a year, US stocks -8.4% a year. Before fees: -3.5% and +0.3%.

### Formula 47

Buy low-priced tickers on high volume that closed under the high of the day, and losers of the last 5 days.

```text
((((rank((1 / close)) * volume) / adv20) * ((high * rank((high - close))) / (sum(high, 5) / 5))) - rank((vwap - delay(vwap, 5))))
```

Alone after fees: crypto -3.7% a year, US stocks -4.5% a year. Before fees: -0.1% and +1.5%.

### Formula 48

Learn each ticker's one-day habit over 250 days: follow today's move if its moves usually continue, or bet against it if they usually reverse.

```text
(indneutralize(((correlation(delta(close, 1), delta(delay(close, 1), 1), 250) * delta(close, 1)) / close), IndClass.subindustry) / sum(((delta(close, 1) / delay(close, 1))^2), 250))
```

Alone after fees: crypto -39.9% a year, US stocks -17.0% a year. Before fees: +0.0% and -0.3%.

### Formula 49

Buy when a rise has clearly slowed down. Otherwise bet against today's move.

```text
(((((delay(close, 20) - delay(close, 10)) / 10) - ((delay(close, 10) - close) / 10)) < (-1 * 0.1)) ? 1 : ((-1 * 1) * (close - delay(close, 1))))
```

Alone after fees: crypto -32.5% a year, US stocks -14.5% a year. Before fees: +0.5% and -1.3%.

### Formula 50

Sell when volume and average price have been rising together over the last 5 days.

```text
(-1 * ts_max(rank(correlation(rank(volume), rank(vwap), 5)), 5))
```

Alone after fees: crypto -3.1% a year, US stocks -3.7% a year. Before fees: +5.4% and +0.7%.

### Formula 51

The same idea as formula 49 with a lower threshold, so it buys sooner.

```text
(((((delay(close, 20) - delay(close, 10)) / 10) - ((delay(close, 10) - close) / 10)) < (-1 * 0.05)) ? 1 : ((-1 * 1) * (close - delay(close, 1))))
```

Alone after fees: crypto -32.7% a year, US stocks -14.5% a year. Before fees: -0.6% and -1.6%.

### Formula 52

Buy last year's winners that have just made a lower 5-day low on high volume.

```text
((((-1 * ts_min(low, 5)) + delay(ts_min(low, 5), 5)) * rank(((sum(returns, 240) - sum(returns, 20)) / 220))) * ts_rank(volume, 5))
```

Alone after fees: crypto -22.7% a year, US stocks -4.7% a year. Before fees: -13.3% and +3.9%.

### Formula 53

Buy when the close has moved toward the low of the day, compared with 9 days ago.

```text
(-1 * delta((((close - low) - (high - close)) / (close - low)), 9))
```

Alone after fees: crypto -56.9% a year, US stocks -20.8% a year. Before fees: -24.6% and -3.0%.

### Formula 54

Buy tickers that closed near the low of the day.

```text
((-1 * ((low - close) * (open^5))) / ((low - high) * (close^5)))
```

Alone after fees: crypto -39.8% a year, US stocks -16.1% a year. Before fees: -0.2% and -0.5%.

### Formula 55

Buy when the price's place inside its 12-day range has moved against the volume.

```text
(-1 * correlation(rank(((close - ts_min(low, 12)) / (ts_max(high, 12) - ts_min(low, 12)))), rank(volume), 6))
```

Alone after fees: crypto -18.3% a year, US stocks -7.9% a year. Before fees: +2.6% and -0.3%.

### Formula 56

Sell big companies that rose today after a strong stretch.

```text
(0 - (1 * (rank((sum(returns, 10) / sum(sum(returns, 2), 3))) * rank((returns * cap)))))
```

Alone after fees: crypto -38.2% a year, US stocks -13.4% a year. Before fees: -4.3% and +0.5%.

### Formula 57

Buy when the close is below the average price of the day, more so if the 30-day high is old.

```text
(0 - (1 * ((close - vwap) / decay_linear(rank(ts_argmax(close, 30)), 2))))
```

Alone after fees: crypto -48.9% a year, US stocks -16.9% a year. Before fees: -22.7% and -0.3%.

### Formula 58

Buy when the sector-adjusted price and the volume have stopped moving together.

```text
(-1 * Ts_Rank(decay_linear(correlation(IndNeutralize(vwap, IndClass.sector), volume, 3.92795), 7.89291), 5.50322))
```

Alone after fees: crypto -19.3% a year, US stocks -8.0% a year. Before fees: +6.9% and +0.8%.

### Formula 59

The same idea as formula 58, compared inside industries and over longer windows.

```text
(-1 * Ts_Rank(decay_linear(correlation(IndNeutralize(((vwap * 0.728317) + (vwap * (1 - 0.728317))), IndClass.industry), volume, 4.25197), 16.2289), 8.19648))
```

Alone after fees: crypto -15.5% a year, US stocks -5.5% a year. Before fees: +2.3% and +0.4%.

### Formula 60

Buy tickers that closed near the low on high volume and had their 10-day high recently.

```text
(0 - (1 * ((2 * scale(rank(((((close - low) - (high - close)) / (high - low)) * volume)))) - scale(rank(ts_argmax(close, 10))))))
```

Alone after fees: crypto -41.6% a year, US stocks -15.3% a year. Before fees: -8.5% and -1.0%.

### Formula 61

Buy when the price is closer to its 16-day low than its link with long-term volume suggests.

```text
(rank((vwap - ts_min(vwap, 16.1219))) < rank(correlation(vwap, adv180, 17.9282)))
```

Alone after fees: crypto -7.6% a year, US stocks -1.8% a year. Before fees: +2.1% and +1.1%.

### Formula 62

Sell when price and volume are weakly linked while the open sits low in the day's range.

```text
((rank(correlation(vwap, sum(adv20, 22.4101), 9.91009)) < rank(((rank(open) + rank(open)) < (rank(((high + low) / 2)) + rank(high))))) * -1)
```

Alone after fees: crypto -9.9% a year, US stocks -7.7% a year. Before fees: +2.4% and -1.0%.

### Formula 63

Bet against 2-day gains inside an industry, unless price and long-term volume rise together.

```text
((rank(decay_linear(delta(IndNeutralize(close, IndClass.industry), 2.25164), 8.22237)) - rank(decay_linear(correlation(((vwap * 0.318108) + (open * (1 - 0.318108))), sum(adv180, 37.2467), 13.557), 12.2883))) * -1)
```

Alone after fees: crypto -14.4% a year, US stocks -2.9% a year. Before fees: -1.8% and +1.2%.

### Formula 64

Sell when the price has risen for 3 days without support from volume.

```text
((rank(correlation(sum(((open * 0.178404) + (low * (1 - 0.178404))), 12.7054), sum(adv120, 12.7054), 16.6208)) < rank(delta(((((high + low) / 2) * 0.178404) + (vwap * (1 - 0.178404))), 3.69741))) * -1)
```

Alone after fees: crypto -4.8% a year, US stocks -3.9% a year. Before fees: +10.6% and +0.4%.

### Formula 65

Sell when the open is far above its 13-day low without support from volume.

```text
((rank(correlation(((open * 0.00817205) + (vwap * (1 - 0.00817205))), sum(adv60, 8.6911), 6.40374)) < rank((open - ts_min(open, 13.635)))) * -1)
```

Alone after fees: crypto -19.7% a year, US stocks -3.5% a year. Before fees: -5.9% and +1.5%.

### Formula 66

Bet against a 3-day rise of the average price, adjusted by where the open and the low sit in the day's range.

```text
((rank(decay_linear(delta(vwap, 3.51013), 7.23052)) + Ts_Rank(decay_linear(((((low * 0.96633) + (low * (1 - 0.96633))) - vwap) / (open - ((high + low) / 2))), 11.4157), 6.72611)) * -1)
```

Alone after fees: crypto -19.5% a year, US stocks -6.2% a year. Before fees: +1.2% and +1.1%.

### Formula 67

Sell tickers whose high has just jumped, adjusted by the link between price and volume in their sector.

```text
((rank((high - ts_min(high, 2.14593)))^rank(correlation(IndNeutralize(vwap, IndClass.sector), IndNeutralize(adv20, IndClass.subindustry), 6.02936))) * -1)
```

Alone after fees: crypto -26.7% a year, US stocks -11.3% a year. Before fees: +3.5% and +0.4%.

### Formula 68

Sell when today's rise is stronger than the link between daily highs and volume.

```text
((Ts_Rank(correlation(rank(high), rank(adv15), 8.91644), 13.9333) < rank(delta(((close * 0.518371) + (low * (1 - 0.518371))), 1.06157))) * -1)
```

Alone after fees: crypto -24.3% a year, US stocks -8.0% a year. Before fees: +0.8% and -0.1%.

### Formula 69

Sell after a strong 2-day jump inside an industry, adjusted by the link between price and volume.

```text
((rank(ts_max(delta(IndNeutralize(vwap, IndClass.industry), 2.72412), 4.79344))^Ts_Rank(correlation(((close * 0.490655) + (vwap * (1 - 0.490655))), adv20, 4.92416), 9.0615)) * -1)
```

Alone after fees: crypto -19.9% a year, US stocks -6.8% a year. Before fees: +0.8% and +1.2%.

### Formula 70

Bet against today's rise of the average price, adjusted by the link between price and 50-day volume.

```text
((rank(delta(vwap, 1.29456))^Ts_Rank(correlation(IndNeutralize(close, IndClass.industry), adv50, 17.8256), 17.9171)) * -1)
```

Alone after fees: crypto -22.1% a year, US stocks -9.8% a year. Before fees: +8.0% and +0.7%.

### Formula 71

Buy when price and long-term volume rise together, or when the open and the low sit above the average price.

```text
max(Ts_Rank(decay_linear(correlation(Ts_Rank(close, 3.43976), Ts_Rank(adv180, 12.0647), 18.0175), 4.20501), 15.6948), Ts_Rank(decay_linear((rank(((low + open) - (vwap + vwap)))^2), 16.4662), 4.4388))
```

Alone after fees: crypto -21.6% a year, US stocks -7.6% a year. Before fees: +0.7% and +1.3%.

### Formula 72

Buy when the price follows its 40-day volume more than today's volume.

```text
(rank(decay_linear(correlation(((high + low) / 2), adv40, 8.93345), 10.1519)) / rank(decay_linear(correlation(Ts_Rank(vwap, 3.72469), Ts_Rank(volume, 18.5188), 6.86671), 2.95011)))
```

Alone after fees: crypto -22.7% a year, US stocks -5.8% a year. Before fees: -4.8% and +2.1%.

### Formula 73

Sell after a 4-day rise of the average price, or after a sharp 2-day drop of the open and the low.

```text
(max(rank(decay_linear(delta(vwap, 4.72775), 2.91864)), Ts_Rank(decay_linear(((delta(((open * 0.147155) + (low * (1 - 0.147155))), 2.03608) / ((open * 0.147155) + (low * (1 - 0.147155)))) * -1), 3.33829), 16.7411)) * -1)
```

Alone after fees: crypto -23.0% a year, US stocks -8.3% a year. Before fees: +3.4% and +1.5%.

### Formula 74

Sell when the price follows today's volume more than its monthly volume.

```text
((rank(correlation(close, sum(adv30, 37.4843), 15.1365)) < rank(correlation(rank(((high * 0.0261661) + (vwap * (1 - 0.0261661)))), rank(volume), 11.4791))) * -1)
```

Alone after fees: crypto -10.7% a year, US stocks -3.9% a year. Before fees: -1.3% and -0.8%.

### Formula 75

Buy when the price follows its 50-day volume more than the volume of the last 4 days.

```text
(rank(correlation(vwap, volume, 4.24304)) < rank(correlation(rank(low), rank(adv50), 12.4413)))
```

Alone after fees: crypto -20.6% a year, US stocks -4.4% a year. Before fees: -1.5% and +1.6%.

### Formula 76

Sell steady daily risers, or tickers whose sector-adjusted lows rise together with volume.

```text
(max(rank(decay_linear(delta(vwap, 1.24383), 11.8259)), Ts_Rank(decay_linear(Ts_Rank(correlation(IndNeutralize(low, IndClass.sector), adv81, 8.14941), 19.569), 17.1543), 19.383)) * -1)
```

Alone after fees: crypto -14.5% a year, US stocks -2.2% a year. Before fees: -0.8% and +2.3%.

### Formula 77

Buy when the middle of the day is above the average price and price rises with volume. Both must agree.

```text
min(rank(decay_linear(((((high + low) / 2) + high) - (vwap + high)), 20.0451)), rank(decay_linear(correlation(((high + low) / 2), adv40, 3.1614), 5.64125)))
```

Alone after fees: crypto -9.2% a year, US stocks -5.7% a year. Before fees: +9.0% and +0.8%.

### Formula 78

Buy when the price follows its 40-day volume, adjusted by the 5-day link between price and volume.

```text
(rank(correlation(sum(((low * 0.352233) + (vwap * (1 - 0.352233))), 19.7428), sum(adv40, 19.7428), 6.83313))^rank(correlation(rank(vwap), rank(volume), 5.77492)))
```

Alone after fees: crypto -4.5% a year, US stocks -5.6% a year. Before fees: +11.9% and +0.2%.

### Formula 79

Buy when the sector-adjusted rise is still small compared with the link between price and long-term volume.

```text
(rank(delta(IndNeutralize(((close * 0.60733) + (open * (1 - 0.60733))), IndClass.sector), 1.23438)) < rank(correlation(Ts_Rank(vwap, 3.60973), Ts_Rank(adv150, 9.18637), 14.6644)))
```

Alone after fees: crypto -13.2% a year, US stocks -5.8% a year. Before fees: +8.0% and +1.5%.

### Formula 80

Sell after a 4-day rise inside an industry, adjusted by the link between daily highs and volume.

```text
((rank(Sign(delta(IndNeutralize(((open * 0.868128) + (high * (1 - 0.868128))), IndClass.industry), 4.04545)))^Ts_Rank(correlation(high, adv10, 5.11456), 5.53756)) * -1)
```

Alone after fees: crypto -24.0% a year, US stocks -7.5% a year. Before fees: +5.6% and +2.8%.

### Formula 81

Sell when the price follows today's volume more than its volume over the last 50 days.

```text
((rank(Log(product(rank((rank(correlation(vwap, sum(adv10, 49.6054), 8.47743))^4)), 14.9655))) < rank(correlation(rank(vwap), rank(volume), 5.07914))) * -1)
```

Alone after fees: crypto -9.6% a year, US stocks -4.9% a year. Before fees: +0.2% and -0.2%.

### Formula 82

Sell when opens keep rising and sector-adjusted volume rises with them.

```text
(min(rank(decay_linear(delta(open, 1.46063), 14.8717)), Ts_Rank(decay_linear(correlation(IndNeutralize(volume, IndClass.sector), ((open * 0.634196) + (open * (1 - 0.634196))), 17.4842), 6.92131), 13.4283)) * -1)
```

Alone after fees: crypto -20.6% a year, US stocks -4.3% a year. Before fees: -6.9% and +0.6%.

### Formula 83

Buy when the close is below the average price on high volume, two days after a wide trading range.

```text
((rank(delay(((high - low) / (sum(close, 5) / 5)), 2)) * rank(rank(volume))) / (((high - low) / (sum(close, 5) / 5)) / (vwap - close)))
```

Alone after fees: crypto -47.9% a year, US stocks -13.4% a year. Before fees: -16.0% and +3.5%.

### Formula 84

Compare the price with its 15-day high, then use the 4-day price change as a power. It is very sensitive to how big the price number is.

```text
SignedPower(Ts_Rank((vwap - ts_max(vwap, 15.3217)), 20.7127), delta(close, 4.96796))
```

Alone after fees: crypto -27.4% a year, US stocks -2.1% a year. Before fees: -3.5% and +5.0%.

### Formula 85

Buy when the price follows its monthly volume, adjusted by the short-term link between price and volume.

```text
(rank(correlation(((high * 0.876703) + (close * (1 - 0.876703))), adv30, 9.61331))^rank(correlation(Ts_Rank(((high + low) / 2), 3.70596), Ts_Rank(volume, 10.1595), 7.11408)))
```

Alone after fees: crypto -12.5% a year, US stocks -7.0% a year. Before fees: +5.3% and -1.1%.

### Formula 86

Sell when the close is well above the average price without support from volume.

```text
((Ts_Rank(correlation(close, sum(adv20, 14.7444), 6.00049), 20.4195) < rank(((open + close) - (vwap + open)))) * -1)
```

Alone after fees: crypto -34.5% a year, US stocks -8.4% a year. Before fees: -11.0% and +0.6%.

### Formula 87

Sell after a fresh daily rise, or when the price has become tied to the volume of its industry.

```text
(max(rank(decay_linear(delta(((close * 0.369701) + (vwap * (1 - 0.369701))), 1.91233), 2.65461)), Ts_Rank(decay_linear(abs(correlation(IndNeutralize(adv81, IndClass.industry), close, 13.4132)), 4.89768), 14.4535)) * -1)
```

Alone after fees: crypto -14.5% a year, US stocks -6.5% a year. Before fees: +11.6% and +2.2%.

### Formula 88

Buy when opens and lows look strong compared with highs and closes, and the price follows volume.

```text
min(rank(decay_linear(((rank(open) + rank(low)) - (rank(high) + rank(close))), 8.06882)), Ts_Rank(decay_linear(correlation(Ts_Rank(close, 8.44728), Ts_Rank(adv60, 20.6966), 8.01266), 6.65053), 2.61957))
```

Alone after fees: crypto -9.2% a year, US stocks -6.3% a year. Before fees: +7.3% and -0.5%.

### Formula 89

Buy when the lows follow volume while the price has been falling compared with its industry.

```text
(Ts_Rank(decay_linear(correlation(((low * 0.967285) + (low * (1 - 0.967285))), adv10, 6.94279), 5.51607), 3.79744) - Ts_Rank(decay_linear(delta(IndNeutralize(vwap, IndClass.industry), 3.48158), 10.1466), 15.3012))
```

Alone after fees: crypto -21.4% a year, US stocks -7.3% a year. Before fees: +0.4% and +0.5%.

### Formula 90

Sell tickers at their 4-day high, adjusted by the link between lows and volume.

```text
((rank((close - ts_max(close, 4.66719)))^Ts_Rank(correlation(IndNeutralize(adv40, IndClass.subindustry), low, 5.38375), 3.21856)) * -1)
```

Alone after fees: crypto -22.4% a year, US stocks -10.2% a year. Before fees: +7.0% and +0.6%.

### Formula 91

Buy when the price follows its monthly volume but not the volume of the last days.

```text
((Ts_Rank(decay_linear(decay_linear(correlation(IndNeutralize(close, IndClass.industry), volume, 9.74928), 16.398), 3.83219), 4.8667) - rank(decay_linear(correlation(vwap, adv30, 4.01303), 2.6809))) * -1)
```

Alone after fees: crypto -21.7% a year, US stocks -7.0% a year. Before fees: -2.0% and +0.5%.

### Formula 92

Buy after several weak closes if the lows still follow volume.

```text
min(Ts_Rank(decay_linear(((((high + low) / 2) + close) < (low + open)), 14.7221), 18.8683), Ts_Rank(decay_linear(correlation(rank(low), rank(adv30), 7.58555), 6.94024), 6.80584))
```

Alone after fees: crypto -17.9% a year, US stocks -7.7% a year. Before fees: +0.2% and -1.4%.

### Formula 93

Buy when the industry-adjusted price follows long-term volume and the price has fallen lately.

```text
(Ts_Rank(decay_linear(correlation(IndNeutralize(vwap, IndClass.industry), adv81, 17.4193), 19.848), 7.54455) / rank(decay_linear(delta(((close * 0.524434) + (vwap * (1 - 0.524434))), 2.77377), 16.2664)))
```

Alone after fees: crypto -3.0% a year, US stocks -3.0% a year. Before fees: +9.9% and +1.2%.

### Formula 94

Sell tickers far above their 11-day low, adjusted by the link between price and 60-day volume.

```text
((rank((vwap - ts_min(vwap, 11.5783)))^Ts_Rank(correlation(Ts_Rank(vwap, 19.6462), Ts_Rank(adv60, 4.02992), 18.0926), 2.70756)) * -1)
```

Alone after fees: crypto -15.5% a year, US stocks -4.3% a year. Before fees: +4.7% and +2.4%.

### Formula 95

Buy when the open is near its 12-day low while the price still follows volume.

```text
(rank((open - ts_min(open, 12.4105))) < Ts_Rank((rank(correlation(sum(((high + low) / 2), 19.1351), sum(adv40, 19.1351), 12.8742))^5), 11.7584))
```

Alone after fees: crypto -3.2% a year, US stocks -3.1% a year. Before fees: +10.7% and +0.7%.

### Formula 96

Sell when price and volume have just started to rise together.

```text
(max(Ts_Rank(decay_linear(correlation(rank(vwap), rank(volume), 3.83878), 4.16783), 8.38151), Ts_Rank(decay_linear(Ts_ArgMax(correlation(Ts_Rank(close, 7.45404), Ts_Rank(adv60, 4.13242), 3.65459), 12.6556), 14.0365), 13.4143)) * -1)
```

Alone after fees: crypto -17.5% a year, US stocks -6.1% a year. Before fees: -2.3% and +1.1%.

### Formula 97

Bet against steady rises inside an industry, unless the lows follow volume.

```text
((rank(decay_linear(delta(IndNeutralize(((low * 0.721001) + (vwap * (1 - 0.721001))), IndClass.industry), 3.3705), 20.4523)) - Ts_Rank(decay_linear(Ts_Rank(correlation(Ts_Rank(low, 7.87871), Ts_Rank(adv60, 17.255), 4.97547), 18.5925), 15.7152), 6.71659)) * -1)
```

Alone after fees: crypto -24.0% a year, US stocks -4.4% a year. Before fees: -9.8% and +1.3%.

### Formula 98

Buy when the price follows its weekly volume, minus how recently the link between open and volume was weakest.

```text
(rank(decay_linear(correlation(vwap, sum(adv5, 26.4719), 4.58418), 7.18088)) - rank(decay_linear(Ts_Rank(Ts_ArgMin(correlation(rank(open), rank(adv15), 20.8187), 8.62571), 6.95668), 8.07206)))
```

Alone after fees: crypto -11.9% a year, US stocks -6.2% a year. Before fees: +2.8% and -1.6%.

### Formula 99

Sell when the lows follow today's volume more than the price follows its 60-day volume.

```text
((rank(correlation(sum(((high + low) / 2), 19.8975), sum(adv60, 19.8975), 8.8136)) < rank(correlation(low, volume, 6.28259))) * -1)
```

Alone after fees: crypto -13.7% a year, US stocks -4.1% a year. Before fees: +0.7% and +0.3%.

### Formula 100

Buy tickers that closed near the low on high volume, compared only with peers from the same industry.

```text
(0 - (1 * (((1.5 * scale(indneutralize(indneutralize(rank(((((close - low) - (high - close)) / (high - low)) * volume)), IndClass.subindustry), IndClass.subindustry))) - scale(indneutralize((correlation(close, rank(adv20), 5) - rank(ts_argmin(close, 30))), IndClass.subindustry))) * (volume / adv20))))
```

Alone after fees: crypto -45.4% a year, US stocks -15.4% a year. Before fees: -16.6% and -0.6%.

### Formula 101

Buy tickers that closed above their open, measured against the range of the day.

```text
((close - open) / ((high - low) + .001))
```

Alone after fees: crypto -36.7% a year, US stocks -14.7% a year. Before fees: +6.0% and +1.2%.
