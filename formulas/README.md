# 101 formulas

[Home](../README.md) · [151 strategies](../strategies/README.md) · [Results](../results/README.md) · [The code](../algos/alpha101.py)

Every formula gives each ticker a number per day. A high number means buy more, and a low number means sell or short.

The results are returns per year after fees when one formula is traded alone. Crypto is 60 coins, January 2023 to November 2026, 0.10% per trade. Stocks are 505 US companies, March 2014 to February 2018, 0.05% per trade.

| Formula | Idea in plain words | Crypto | Stocks |
|---|---|---|---|
| [1](#formula-1) | Look at the last 5 days for the strongest price, or the wildest swings after a fall. Buy the tickers where that day was most recent. | -37.3% | -12.1% |
| [2](#formula-2) | Volume growth and the daily move usually go together. Buy when they have moved in opposite directions for 6 days. | -20.5% | -5.7% |
| [3](#formula-3) | Buy when the open price and the volume have moved in opposite directions for 10 days, compared with other tickers. | -22.7% | -7.0% |
| [4](#formula-4) | Buy tickers whose daily low is weak compared with their own last 9 days. | -7.1% | -6.8% |
| [5](#formula-5) | Buy tickers that open below their 10-day average price and close below the average price of the day. | -37.4% | -7.9% |
| [6](#formula-6) | Buy when the open price and the volume have moved in opposite directions for 10 days. | -17.6% | -6.0% |
| [7](#formula-7) | When volume is above its 20-day average, bet against the 7-day move, more strongly if that move was unusually big. | -22.3% | -0.9% |
| [8](#formula-8) | Buy when the product of recent opens and recent returns has dropped compared with 10 days ago. | -18.0% | -6.9% |
| [9](#formula-9) | Follow today's move if the last 5 days all went the same way. Otherwise bet against it. | -40.7% | -15.9% |
| [10](#formula-10) | Follow today's move if the last 4 days all went the same way. Otherwise bet against it. Then compare with other tickers. | -39.3% | -14.5% |
| [11](#formula-11) | Buy when the gap between the average price and the close was extreme in the last 3 days and volume is rising. | -28.9% | -9.3% |
| [12](#formula-12) | Bet against today's move if volume grew. Follow it if volume fell. | -35.6% | -15.8% |
| [13](#formula-13) | Buy when the close and the volume have moved in opposite directions for 5 days. | -28.9% | -6.9% |
| [14](#formula-14) | Buy when returns have slowed down over 3 days while the open price and the volume move together. | -29.3% | -11.1% |
| [15](#formula-15) | Buy when the daily high and the volume have moved in opposite directions over the last few days. | -25.0% | -6.9% |
| [16](#formula-16) | Buy when the daily high and the volume have moved in opposite directions for 5 days. | -29.1% | -6.4% |
| [17](#formula-17) | Sell tickers near a 10-day high whose rise is speeding up on unusually high volume. | -40.0% | -14.6% |
| [18](#formula-18) | Buy after calm days that closed below the open. | -31.1% | -12.0% |
| [19](#formula-19) | Bet against the move of the last 7 days, most strongly in last year's winners. | -31.8% | -5.3% |
| [20](#formula-20) | Buy tickers that open low compared with yesterday's high, close and low. | -25.2% | -11.3% |
| [21](#formula-21) | Compare the 2-day average with the normal 8-day range. Sell above it, buy below it, and inside it buy only when volume is normal or higher. | -25.6% | -6.8% |
| [22](#formula-22) | Buy when the link between daily highs and volume has weakened over 5 days, more so for jumpy tickers. | -34.8% | -8.4% |
| [23](#formula-23) | If today's high is above its 20-day average, bet against the 2-day rise of the high. Otherwise do nothing. | -20.3% | -12.3% |
| [24](#formula-24) | If the 100-day average has barely grown, sell tickers far above their 100-day low. Otherwise bet against the 3-day move. | -21.7% | -0.3% |
| [25](#formula-25) | Buy heavily traded tickers that fell today and closed well below the high of the day. | -35.2% | -12.9% |
| [26](#formula-26) | Avoid tickers whose volume and daily highs have just climbed together. | -14.8% | -5.6% |
| [27](#formula-27) | Sell when volume and average price have been rising together. Buy when they have not. | -12.6% | -4.7% |
| [28](#formula-28) | Buy when the close is below the middle of the day's range, adjusted by how volume follows the lows. | -48.5% | -10.2% |
| [29](#formula-29) | Mix the losers of the last 5 days with tickers that had an unusually bad day 6 days ago. | -26.9% | -11.0% |
| [30](#formula-30) | Buy when the last 3 daily moves were mostly down, weighted by how much of the monthly volume came this week. | -22.9% | -9.0% |
| [31](#formula-31) | Buy the losers of the last 10 days and of the last 3 days, adjusted by how volume follows the lows. | -21.7% | -4.8% |
| [32](#formula-32) | Buy tickers below their 7-day average, plus tickers with a strong 230-day link between today's price and the close of 5 days ago. | -7.7% | -2.6% |
| [33](#formula-33) | Buy tickers that closed below their open. | -41.2% | -15.8% |
| [34](#formula-34) | Buy tickers that have calmed down in the last 2 days and fell today. | -42.1% | -13.0% |
| [35](#formula-35) | Buy when volume is unusually high while price and returns are low compared with their own recent history. | -40.4% | -9.0% |
| [36](#formula-36) | A weighted mix of five signals: open-to-close moves, volume, returns from 6 days ago, average price and the 200-day average. | -12.8% | -8.7% |
| [37](#formula-37) | Combine a 200-day link between the previous open-to-close move and the price with today's move from open to close. | -20.9% | -11.2% |
| [38](#formula-38) | Sell tickers near a 10-day high that closed above their open. | -36.6% | -12.0% |
| [39](#formula-39) | Bet against the 7-day move when volume is not high, most strongly in last year's winners. | -15.4% | -3.9% |
| [40](#formula-40) | Sell tickers whose daily highs jump around and rise together with volume. | -12.3% | -5.4% |
| [41](#formula-41) | Buy when the middle of the day's range is above the average traded price. | -31.2% | -14.2% |
| [42](#formula-42) | Buy when the close is below the average price of the day, more so for tickers with a low price. | -21.0% | +2.6% |
| [43](#formula-43) | Buy the losers of the last 7 days when their volume is unusually high. | -40.7% | -8.9% |
| [44](#formula-44) | Buy when the daily high has moved against the volume for 5 days. | -26.3% | -7.9% |
| [45](#formula-45) | Sell when the short average, the long average and volume all rise together. | -37.2% | -13.9% |
| [46](#formula-46) | If the price has just turned up sharply, sell. If a rise is fading, buy. Otherwise bet against today's move. | -28.0% | -8.4% |
| [47](#formula-47) | Buy low-priced tickers on high volume that closed under the high of the day, and losers of the last 5 days. | -3.7% | -4.5% |
| [48](#formula-48) | Learn each ticker's one-day habit over 250 days: follow today's move if its moves usually continue, or bet against it if they usually reverse. | -39.9% | -17.0% |
| [49](#formula-49) | Buy when a rise has clearly slowed down. Otherwise bet against today's move. | -32.5% | -14.5% |
| [50](#formula-50) | Sell when volume and average price have been rising together over the last 5 days. | -3.1% | -3.7% |
| [51](#formula-51) | The same idea as formula 49 with a lower threshold, so it buys sooner. | -32.7% | -14.5% |
| [52](#formula-52) | Buy last year's winners that have just made a lower 5-day low on high volume. | -22.7% | -4.7% |
| [53](#formula-53) | Buy when the close has moved toward the low of the day, compared with 9 days ago. | -56.9% | -20.8% |
| [54](#formula-54) | Buy tickers that closed near the low of the day. | -39.8% | -16.1% |
| [55](#formula-55) | Buy when the price's place inside its 12-day range has moved against the volume. | -18.3% | -7.9% |
| [56](#formula-56) | Sell big companies that rose today after a strong stretch. | -38.2% | -13.4% |
| [57](#formula-57) | Buy when the close is below the average price of the day, more so if the 30-day high is old. | -48.9% | -16.9% |
| [58](#formula-58) | Buy when the sector-adjusted price and the volume have stopped moving together. | -19.3% | -8.0% |
| [59](#formula-59) | The same idea as formula 58, compared inside industries and over longer windows. | -15.5% | -5.5% |
| [60](#formula-60) | Buy tickers that closed near the low on high volume and had their 10-day high recently. | -41.6% | -15.3% |
| [61](#formula-61) | Buy when the price is closer to its 16-day low than its link with long-term volume suggests. | -7.6% | -1.8% |
| [62](#formula-62) | Sell when price and volume are weakly linked while the open sits low in the day's range. | -9.9% | -7.7% |
| [63](#formula-63) | Bet against 2-day gains inside an industry, unless price and long-term volume rise together. | -14.4% | -2.9% |
| [64](#formula-64) | Sell when the price has risen for 3 days without support from volume. | -4.8% | -3.9% |
| [65](#formula-65) | Sell when the open is far above its 13-day low without support from volume. | -19.7% | -3.5% |
| [66](#formula-66) | Bet against a 3-day rise of the average price, adjusted by where the open and the low sit in the day's range. | -19.5% | -6.2% |
| [67](#formula-67) | Sell tickers whose high has just jumped, adjusted by the link between price and volume in their sector. | -26.7% | -11.3% |
| [68](#formula-68) | Sell when today's rise is stronger than the link between daily highs and volume. | -24.3% | -8.0% |
| [69](#formula-69) | Sell after a strong 2-day jump inside an industry, adjusted by the link between price and volume. | -19.9% | -6.8% |
| [70](#formula-70) | Bet against today's rise of the average price, adjusted by the link between price and 50-day volume. | -22.1% | -9.8% |
| [71](#formula-71) | Buy when price and long-term volume rise together, or when the open and the low sit above the average price. | -21.6% | -7.6% |
| [72](#formula-72) | Buy when the price follows its 40-day volume more than today's volume. | -22.7% | -5.8% |
| [73](#formula-73) | Sell after a 4-day rise of the average price, or after a sharp 2-day drop of the open and the low. | -23.0% | -8.3% |
| [74](#formula-74) | Sell when the price follows today's volume more than its monthly volume. | -10.7% | -3.9% |
| [75](#formula-75) | Buy when the price follows its 50-day volume more than the volume of the last 4 days. | -20.6% | -4.4% |
| [76](#formula-76) | Sell steady daily risers, or tickers whose sector-adjusted lows rise together with volume. | -14.5% | -2.2% |
| [77](#formula-77) | Buy when the middle of the day is above the average price and price rises with volume. Both must agree. | -9.2% | -5.7% |
| [78](#formula-78) | Buy when the price follows its 40-day volume, adjusted by the 5-day link between price and volume. | -4.5% | -5.6% |
| [79](#formula-79) | Buy when the sector-adjusted rise is still small compared with the link between price and long-term volume. | -13.2% | -5.8% |
| [80](#formula-80) | Sell after a 4-day rise inside an industry, adjusted by the link between daily highs and volume. | -24.0% | -7.5% |
| [81](#formula-81) | Sell when the price follows today's volume more than its volume over the last 50 days. | -9.6% | -4.9% |
| [82](#formula-82) | Sell when opens keep rising and sector-adjusted volume rises with them. | -20.6% | -4.3% |
| [83](#formula-83) | Buy when the close is below the average price on high volume, two days after a wide trading range. | -47.9% | -13.4% |
| [84](#formula-84) | Compare the price with its 15-day high, then use the 4-day price change as a power. It is very sensitive to how big the price number is. | -27.4% | -2.1% |
| [85](#formula-85) | Buy when the price follows its monthly volume, adjusted by the short-term link between price and volume. | -12.5% | -7.0% |
| [86](#formula-86) | Sell when the close is well above the average price without support from volume. | -34.5% | -8.4% |
| [87](#formula-87) | Sell after a fresh daily rise, or when the price has become tied to the volume of its industry. | -14.5% | -6.5% |
| [88](#formula-88) | Buy when opens and lows look strong compared with highs and closes, and the price follows volume. | -9.2% | -6.3% |
| [89](#formula-89) | Buy when the lows follow volume while the price has been falling compared with its industry. | -21.4% | -7.3% |
| [90](#formula-90) | Sell tickers at their 4-day high, adjusted by the link between lows and volume. | -22.4% | -10.2% |
| [91](#formula-91) | Buy when the price follows its monthly volume but not the volume of the last days. | -21.7% | -7.0% |
| [92](#formula-92) | Buy after several weak closes if the lows still follow volume. | -17.9% | -7.7% |
| [93](#formula-93) | Buy when the industry-adjusted price follows long-term volume and the price has fallen lately. | -3.0% | -3.0% |
| [94](#formula-94) | Sell tickers far above their 11-day low, adjusted by the link between price and 60-day volume. | -15.5% | -4.3% |
| [95](#formula-95) | Buy when the open is near its 12-day low while the price still follows volume. | -3.2% | -3.1% |
| [96](#formula-96) | Sell when price and volume have just started to rise together. | -17.5% | -6.1% |
| [97](#formula-97) | Bet against steady rises inside an industry, unless the lows follow volume. | -24.0% | -4.4% |
| [98](#formula-98) | Buy when the price follows its weekly volume, minus how recently the link between open and volume was weakest. | -11.9% | -6.2% |
| [99](#formula-99) | Sell when the lows follow today's volume more than the price follows its 60-day volume. | -13.7% | -4.1% |
| [100](#formula-100) | Buy tickers that closed near the low on high volume, compared only with peers from the same industry. | -45.4% | -15.4% |
| [101](#formula-101) | Buy tickers that closed above their open, measured against the range of the day. | -36.7% | -14.7% |

## The math

The text of every formula is printed as in the paper [101 Formulaic Alphas](https://arxiv.org/abs/1601.00991).

### Formula 1

Look at the last 5 days for the strongest price, or the wildest swings after a fall. Buy the tickers where that day was most recent.

```text
(rank(Ts_ArgMax(SignedPower(((returns < 0) ? stddev(returns, 20) : close), 2.), 5)) - 0.5)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -11.8% | -37.3% | 93% of the account |
| US stocks | -1.4% | -12.1% | 91% of the account |

Test it on your tickers: `algo test 1 --crypto`

### Formula 2

Volume growth and the daily move usually go together. Buy when they have moved in opposite directions for 6 days.

```text
(-1 * correlation(rank(delta(log(volume), 2)), rank(((close - open) / open)), 6))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -0.9% | -20.5% | 60% of the account |
| US stocks | +1.5% | -5.7% | 58% of the account |

Test it on your tickers: `algo test 2 --crypto`

### Formula 3

Buy when the open price and the volume have moved in opposite directions for 10 days, compared with other tickers.

```text
(-1 * correlation(rank(open), rank(volume), 10))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -7.0% | -22.7% | 51% of the account |
| US stocks | -1.3% | -7.0% | 47% of the account |

Test it on your tickers: `algo test 3 --crypto`

### Formula 4

Buy tickers whose daily low is weak compared with their own last 9 days.

```text
(-1 * Ts_Rank(rank(low), 9))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +18.2% | -7.1% | 66% of the account |
| US stocks | +1.0% | -6.8% | 64% of the account |

Test it on your tickers: `algo test 4 --crypto`

### Formula 5

Buy tickers that open below their 10-day average price and close below the average price of the day.

```text
(rank((open - (sum(vwap, 10) / 10))) * (-1 * abs(rank((close - vwap)))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -10.6% | -37.4% | 98% of the account |
| US stocks | +2.5% | -7.9% | 85% of the account |

Test it on your tickers: `algo test 5 --crypto`

### Formula 6

Buy when the open price and the volume have moved in opposite directions for 10 days.

```text
(-1 * correlation(open, volume, 10))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -0.5% | -17.6% | 51% of the account |
| US stocks | -0.2% | -6.0% | 48% of the account |

Test it on your tickers: `algo test 6 --crypto`

### Formula 7

When volume is above its 20-day average, bet against the 7-day move, more strongly if that move was unusually big.

```text
((adv20 < volume) ? ((-1 * ts_rank(abs(delta(close, 7)), 60)) * sign(delta(close, 7))) : (-1 * 1))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -12.3% | -22.3% | 33% of the account |
| US stocks | -0.6% | -0.9% | 2% of the account |

Test it on your tickers: `algo test 7 --crypto`

### Formula 8

Buy when the product of recent opens and recent returns has dropped compared with 10 days ago.

```text
(-1 * rank(((sum(open, 5) * sum(returns, 5)) - delay((sum(open, 5) * sum(returns, 5)), 10))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.7% | -18.0% | 56% of the account |
| US stocks | -0.3% | -6.9% | 54% of the account |

Test it on your tickers: `algo test 8 --crypto`

### Formula 9

Follow today's move if the last 5 days all went the same way. Otherwise bet against it.

```text
((0 < ts_min(delta(close, 1), 5)) ? delta(close, 1) : ((ts_max(delta(close, 1), 5) < 0) ? delta(close, 1) : (-1 * delta(close, 1))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -10.1% | -40.7% | 114% of the account |
| US stocks | +1.0% | -15.9% | 145% of the account |

Test it on your tickers: `algo test 9 --crypto`

### Formula 10

Follow today's move if the last 4 days all went the same way. Otherwise bet against it. Then compare with other tickers.

```text
rank(((0 < ts_min(delta(close, 1), 4)) ? delta(close, 1) : ((ts_max(delta(close, 1), 4) < 0) ? delta(close, 1) : (-1 * delta(close, 1)))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -4.9% | -39.3% | 123% of the account |
| US stocks | +0.6% | -14.5% | 130% of the account |

Test it on your tickers: `algo test 10 --crypto`

### Formula 11

Buy when the gap between the average price and the close was extreme in the last 3 days and volume is rising.

```text
((rank(ts_max((vwap - close), 3)) + rank(ts_min((vwap - close), 3))) * rank(delta(volume, 3)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +2.2% | -28.9% | 100% of the account |
| US stocks | +2.9% | -9.3% | 100% of the account |

Test it on your tickers: `algo test 11 --crypto`

### Formula 12

Bet against today's move if volume grew. Follow it if volume fell.

```text
(sign(delta(volume, 1)) * (-1 * delta(close, 1)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -4.6% | -35.6% | 108% of the account |
| US stocks | +0.6% | -15.8% | 141% of the account |

Test it on your tickers: `algo test 12 --crypto`

### Formula 13

Buy when the close and the volume have moved in opposite directions for 5 days.

```text
(-1 * rank(covariance(rank(close), rank(volume), 5)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -4.5% | -28.9% | 81% of the account |
| US stocks | +0.6% | -6.9% | 62% of the account |

Test it on your tickers: `algo test 13 --crypto`

### Formula 14

Buy when returns have slowed down over 3 days while the open price and the volume move together.

```text
((-1 * rank(delta(returns, 3))) * correlation(open, volume, 10))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -0.1% | -29.3% | 95% of the account |
| US stocks | -0.6% | -11.1% | 89% of the account |

Test it on your tickers: `algo test 14 --crypto`

### Formula 15

Buy when the daily high and the volume have moved in opposite directions over the last few days.

```text
(-1 * sum(rank(correlation(rank(high), rank(volume), 3)), 3))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -6.8% | -25.0% | 59% of the account |
| US stocks | +1.0% | -6.9% | 65% of the account |

Test it on your tickers: `algo test 15 --crypto`

### Formula 16

Buy when the daily high and the volume have moved in opposite directions for 5 days.

```text
(-1 * rank(covariance(rank(high), rank(volume), 5)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -5.6% | -29.1% | 78% of the account |
| US stocks | +1.4% | -6.4% | 63% of the account |

Test it on your tickers: `algo test 16 --crypto`

### Formula 17

Sell tickers near a 10-day high whose rise is speeding up on unusually high volume.

```text
(((-1 * rank(ts_rank(close, 10))) * rank(delta(delta(close, 1), 1))) * rank(ts_rank((volume / adv20), 5)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -3.1% | -40.0% | 131% of the account |
| US stocks | +0.6% | -14.6% | 130% of the account |

Test it on your tickers: `algo test 17 --crypto`

### Formula 18

Buy after calm days that closed below the open.

```text
(-1 * rank(((stddev(abs((close - open)), 5) + (close - open)) + correlation(close, open, 10))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -8.3% | -31.1% | 78% of the account |
| US stocks | +1.0% | -12.0% | 110% of the account |

Test it on your tickers: `algo test 18 --crypto`

### Formula 19

Bet against the move of the last 7 days, most strongly in last year's winners.

```text
((-1 * sign(((close - delay(close, 7)) + delta(close, 7)))) * (1 + rank((1 + sum(returns, 250)))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -11.1% | -31.8% | 72% of the account |
| US stocks | +1.8% | -5.3% | 57% of the account |

Test it on your tickers: `algo test 19 --crypto`

### Formula 20

Buy tickers that open low compared with yesterday's high, close and low.

```text
(((-1 * rank((open - delay(high, 1)))) * rank((open - delay(close, 1)))) * rank((open - delay(low, 1))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +11.1% | -25.2% | 108% of the account |
| US stocks | +4.3% | -11.3% | 128% of the account |

Test it on your tickers: `algo test 20 --crypto`

### Formula 21

Compare the 2-day average with the normal 8-day range. Sell above it, buy below it, and inside it buy only when volume is normal or higher.

```text
((((sum(close, 8) / 8) + stddev(close, 8)) < (sum(close, 2) / 2)) ? (-1 * 1) : (((sum(close, 2) / 2) < ((sum(close, 8) / 8) - stddev(close, 8))) ? 1 : (((1 < (volume / adv20)) || ((volume / adv20) == 1)) ? 1 : (-1 * 1))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -6.5% | -25.6% | 63% of the account |
| US stocks | +1.8% | -6.8% | 70% of the account |

Test it on your tickers: `algo test 21 --crypto`

### Formula 22

Buy when the link between daily highs and volume has weakened over 5 days, more so for jumpy tickers.

```text
(-1 * (delta(correlation(high, volume, 5), 5) * rank(stddev(close, 20))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -11.3% | -34.8% | 84% of the account |
| US stocks | +1.6% | -8.4% | 83% of the account |

Test it on your tickers: `algo test 22 --crypto`

### Formula 23

If today's high is above its 20-day average, bet against the 2-day rise of the high. Otherwise do nothing.

```text
(((sum(high, 20) / 20) < high) ? (-1 * delta(high, 2)) : 0)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +11.0% | -20.3% | 91% of the account |
| US stocks | -0.3% | -12.3% | 102% of the account |

Test it on your tickers: `algo test 23 --crypto`

### Formula 24

If the 100-day average has barely grown, sell tickers far above their 100-day low. Otherwise bet against the 3-day move.

```text
((((delta((sum(close, 100) / 100), 100) / delay(close, 100)) < 0.05) || ((delta((sum(close, 100) / 100), 100) / delay(close, 100)) == 0.05)) ? (-1 * (close - ts_min(close, 100))) : (-1 * delta(close, 3)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -9.5% | -21.7% | 40% of the account |
| US stocks | +2.9% | -0.3% | 25% of the account |

Test it on your tickers: `algo test 24 --crypto`

### Formula 25

Buy heavily traded tickers that fell today and closed well below the high of the day.

```text
rank(((((-1 * returns) * adv20) * vwap) * (high - close)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +1.2% | -35.2% | 122% of the account |
| US stocks | +2.2% | -12.9% | 126% of the account |

Test it on your tickers: `algo test 25 --crypto`

### Formula 26

Avoid tickers whose volume and daily highs have just climbed together.

```text
(-1 * ts_max(correlation(ts_rank(volume, 5), ts_rank(high, 5), 5), 3))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +2.7% | -14.8% | 51% of the account |
| US stocks | +0.1% | -5.6% | 46% of the account |

Test it on your tickers: `algo test 26 --crypto`

### Formula 27

Sell when volume and average price have been rising together. Buy when they have not.

```text
((0.5 < rank((sum(correlation(rank(volume), rank(vwap), 6), 2) / 2.0))) ? (-1 * 1) : 1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +3.0% | -12.6% | 45% of the account |
| US stocks | -0.3% | -4.7% | 36% of the account |

Test it on your tickers: `algo test 27 --crypto`

### Formula 28

Buy when the close is below the middle of the day's range, adjusted by how volume follows the lows.

```text
scale(((correlation(adv20, low, 5) + ((high + low) / 2)) - close))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -22.2% | -48.5% | 113% of the account |
| US stocks | +1.7% | -10.2% | 99% of the account |

Test it on your tickers: `algo test 28 --crypto`

### Formula 29

Mix the losers of the last 5 days with tickers that had an unusually bad day 6 days ago.

```text
(min(product(rank(rank(scale(log(sum(ts_min(rank(rank((-1 * rank(delta((close - 1), 5))))), 2), 1))))), 1), 5) + ts_rank(delay((-1 * returns), 6), 5))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +1.7% | -26.9% | 90% of the account |
| US stocks | +1.2% | -11.0% | 102% of the account |

Test it on your tickers: `algo test 29 --crypto`

### Formula 30

Buy when the last 3 daily moves were mostly down, weighted by how much of the monthly volume came this week.

```text
(((1.0 - rank(((sign((close - delay(close, 1))) + sign((delay(close, 1) - delay(close, 2)))) + sign((delay(close, 2) - delay(close, 3)))))) * sum(volume, 5)) / sum(volume, 20))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +1.0% | -22.9% | 74% of the account |
| US stocks | 0.0% | -9.0% | 75% of the account |

Test it on your tickers: `algo test 30 --crypto`

### Formula 31

Buy the losers of the last 10 days and of the last 3 days, adjusted by how volume follows the lows.

```text
((rank(rank(rank(decay_linear((-1 * rank(rank(delta(close, 10)))), 10)))) + rank((-1 * delta(close, 3)))) + sign(scale(correlation(adv20, low, 12))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -5.0% | -21.7% | 53% of the account |
| US stocks | +0.3% | -4.8% | 41% of the account |

Test it on your tickers: `algo test 31 --crypto`

### Formula 32

Buy tickers below their 7-day average, plus tickers with a strong 230-day link between today's price and the close of 5 days ago.

```text
(scale(((sum(close, 7) / 7) - close)) + (20 * scale(correlation(vwap, delay(close, 5), 230))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +7.5% | -7.7% | 42% of the account |
| US stocks | +2.1% | -2.6% | 38% of the account |

Test it on your tickers: `algo test 32 --crypto`

### Formula 33

Buy tickers that closed below their open.

```text
rank((-1 * ((1 - (open / close))^1)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -4.6% | -41.2% | 133% of the account |
| US stocks | -0.8% | -15.8% | 130% of the account |

Test it on your tickers: `algo test 33 --crypto`

### Formula 34

Buy tickers that have calmed down in the last 2 days and fell today.

```text
rank(((1 - rank((stddev(returns, 2) / stddev(returns, 5)))) + (1 - rank(delta(close, 1)))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -7.8% | -42.1% | 127% of the account |
| US stocks | +2.1% | -13.0% | 127% of the account |

Test it on your tickers: `algo test 34 --crypto`

### Formula 35

Buy when volume is unusually high while price and returns are low compared with their own recent history.

```text
((Ts_Rank(volume, 32) * (1 - Ts_Rank(((close + high) - low), 16))) * (1 - Ts_Rank(returns, 32)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -10.5% | -40.4% | 111% of the account |
| US stocks | +3.2% | -9.0% | 99% of the account |

Test it on your tickers: `algo test 35 --crypto`

### Formula 36

A weighted mix of five signals: open-to-close moves, volume, returns from 6 days ago, average price and the 200-day average.

```text
(((((2.21 * rank(correlation((close - open), delay(volume, 1), 15))) + (0.7 * rank((open - close)))) + (0.73 * rank(Ts_Rank(delay((-1 * returns), 6), 5)))) + rank(abs(correlation(vwap, adv20, 6)))) + (0.6 * rank((((sum(close, 200) / 200) - open) * (close - open)))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +13.8% | -12.8% | 73% of the account |
| US stocks | +0.9% | -8.7% | 79% of the account |

Test it on your tickers: `algo test 36 --crypto`

### Formula 37

Combine a 200-day link between the previous open-to-close move and the price with today's move from open to close.

```text
(rank(correlation(delay((open - close), 1), close, 200)) + rank((open - close)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +11.8% | -20.9% | 95% of the account |
| US stocks | +0.1% | -11.2% | 95% of the account |

Test it on your tickers: `algo test 37 --crypto`

### Formula 38

Sell tickers near a 10-day high that closed above their open.

```text
((-1 * rank(Ts_Rank(close, 10))) * rank((close / open)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -4.1% | -36.6% | 113% of the account |
| US stocks | +0.3% | -12.0% | 104% of the account |

Test it on your tickers: `algo test 38 --crypto`

### Formula 39

Bet against the 7-day move when volume is not high, most strongly in last year's winners.

```text
((-1 * rank((delta(close, 7) * (1 - rank(decay_linear((volume / adv20), 9)))))) * (1 + rank(sum(returns, 250))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.9% | -15.4% | 48% of the account |
| US stocks | +1.7% | -3.9% | 45% of the account |

Test it on your tickers: `algo test 39 --crypto`

### Formula 40

Sell tickers whose daily highs jump around and rise together with volume.

```text
((-1 * rank(stddev(high, 10))) * correlation(high, volume, 10))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +1.0% | -12.3% | 39% of the account |
| US stocks | +0.1% | -5.4% | 45% of the account |

Test it on your tickers: `algo test 40 --crypto`

### Formula 41

Buy when the middle of the day's range is above the average traded price.

```text
(((high * low)^0.5) - vwap)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +2.3% | -31.2% | 109% of the account |
| US stocks | +2.5% | -14.2% | 141% of the account |

Test it on your tickers: `algo test 41 --crypto`

### Formula 42

Buy when the close is below the average price of the day, more so for tickers with a low price.

```text
(rank((vwap - close)) / rank((vwap + close)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -3.2% | -21.0% | 56% of the account |
| US stocks | +7.3% | +2.6% | 36% of the account |

Test it on your tickers: `algo test 42 --crypto`

### Formula 43

Buy the losers of the last 7 days when their volume is unusually high.

```text
(ts_rank((volume / adv20), 20) * ts_rank((-1 * delta(close, 7)), 8))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -14.7% | -40.7% | 100% of the account |
| US stocks | +2.0% | -8.9% | 90% of the account |

Test it on your tickers: `algo test 43 --crypto`

### Formula 44

Buy when the daily high has moved against the volume for 5 days.

```text
(-1 * correlation(high, rank(volume), 5))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -4.8% | -26.3% | 70% of the account |
| US stocks | +0.9% | -7.9% | 73% of the account |

Test it on your tickers: `algo test 44 --crypto`

### Formula 45

Sell when the short average, the long average and volume all rise together.

```text
(-1 * ((rank((sum(delay(close, 5), 20) / 20)) * correlation(close, volume, 2)) * rank(correlation(sum(close, 5), sum(close, 20), 2))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +1.2% | -37.2% | 130% of the account |
| US stocks | +0.6% | -13.9% | 123% of the account |

Test it on your tickers: `algo test 45 --crypto`

### Formula 46

If the price has just turned up sharply, sell. If a rise is fading, buy. Otherwise bet against today's move.

```text
((0.25 < (((delay(close, 20) - delay(close, 10)) / 10) - ((delay(close, 10) - close) / 10))) ? (-1 * 1) : (((((delay(close, 20) - delay(close, 10)) / 10) - ((delay(close, 10) - close) / 10)) < 0) ? 1 : ((-1 * 1) * (close - delay(close, 1)))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -3.5% | -28.0% | 80% of the account |
| US stocks | +0.3% | -8.4% | 73% of the account |

Test it on your tickers: `algo test 46 --crypto`

### Formula 47

Buy low-priced tickers on high volume that closed under the high of the day, and losers of the last 5 days.

```text
((((rank((1 / close)) * volume) / adv20) * ((high * rank((high - close))) / (sum(high, 5) / 5))) - rank((vwap - delay(vwap, 5))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -0.1% | -3.7% | 10% of the account |
| US stocks | +1.5% | -4.5% | 48% of the account |

Test it on your tickers: `algo test 47 --crypto`

### Formula 48

Learn each ticker's one-day habit over 250 days: follow today's move if its moves usually continue, or bet against it if they usually reverse.

```text
(indneutralize(((correlation(delta(close, 1), delta(delay(close, 1), 1), 250) * delta(close, 1)) / close), IndClass.subindustry) / sum(((delta(close, 1) / delay(close, 1))^2), 250))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | 0.0% | -39.9% | 139% of the account |
| US stocks | -0.3% | -17.0% | 145% of the account |

Test it on your tickers: `algo test 48 --crypto`

### Formula 49

Buy when a rise has clearly slowed down. Otherwise bet against today's move.

```text
(((((delay(close, 20) - delay(close, 10)) / 10) - ((delay(close, 10) - close) / 10)) < (-1 * 0.1)) ? 1 : ((-1 * 1) * (close - delay(close, 1))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.5% | -32.5% | 109% of the account |
| US stocks | -1.3% | -14.5% | 115% of the account |

Test it on your tickers: `algo test 49 --crypto`

### Formula 50

Sell when volume and average price have been rising together over the last 5 days.

```text
(-1 * ts_max(rank(correlation(rank(volume), rank(vwap), 5)), 5))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +5.4% | -3.1% | 23% of the account |
| US stocks | +0.7% | -3.7% | 36% of the account |

Test it on your tickers: `algo test 50 --crypto`

### Formula 51

The same idea as formula 49 with a lower threshold, so it buys sooner.

```text
(((((delay(close, 20) - delay(close, 10)) / 10) - ((delay(close, 10) - close) / 10)) < (-1 * 0.05)) ? 1 : ((-1 * 1) * (close - delay(close, 1))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -0.6% | -32.7% | 107% of the account |
| US stocks | -1.6% | -14.5% | 112% of the account |

Test it on your tickers: `algo test 51 --crypto`

### Formula 52

Buy last year's winners that have just made a lower 5-day low on high volume.

```text
((((-1 * ts_min(low, 5)) + delay(ts_min(low, 5), 5)) * rank(((sum(returns, 240) - sum(returns, 20)) / 220))) * ts_rank(volume, 5))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -13.3% | -22.7% | 31% of the account |
| US stocks | +3.9% | -4.7% | 69% of the account |

Test it on your tickers: `algo test 52 --crypto`

### Formula 53

Buy when the close has moved toward the low of the day, compared with 9 days ago.

```text
(-1 * delta((((close - low) - (high - close)) / (close - low)), 9))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -24.6% | -56.9% | 153% of the account |
| US stocks | -3.0% | -20.8% | 161% of the account |

Test it on your tickers: `algo test 53 --crypto`

### Formula 54

Buy tickers that closed near the low of the day.

```text
((-1 * ((low - close) * (open^5))) / ((low - high) * (close^5)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -0.2% | -39.8% | 138% of the account |
| US stocks | -0.5% | -16.1% | 135% of the account |

Test it on your tickers: `algo test 54 --crypto`

### Formula 55

Buy when the price's place inside its 12-day range has moved against the volume.

```text
(-1 * correlation(rank(((close - ts_min(low, 12)) / (ts_max(high, 12) - ts_min(low, 12)))), rank(volume), 6))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +2.6% | -18.3% | 62% of the account |
| US stocks | -0.3% | -7.9% | 62% of the account |

Test it on your tickers: `algo test 55 --crypto`

### Formula 56

Sell big companies that rose today after a strong stretch.

```text
(0 - (1 * (rank((sum(returns, 10) / sum(sum(returns, 2), 3))) * rank((returns * cap)))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -4.3% | -38.2% | 120% of the account |
| US stocks | +0.5% | -13.4% | 118% of the account |

Test it on your tickers: `algo test 56 --crypto`

### Formula 57

Buy when the close is below the average price of the day, more so if the 30-day high is old.

```text
(0 - (1 * ((close - vwap) / decay_linear(rank(ts_argmax(close, 30)), 2))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -22.7% | -48.9% | 113% of the account |
| US stocks | -0.3% | -16.9% | 144% of the account |

Test it on your tickers: `algo test 57 --crypto`

### Formula 58

Buy when the sector-adjusted price and the volume have stopped moving together.

```text
(-1 * Ts_Rank(decay_linear(correlation(IndNeutralize(vwap, IndClass.sector), volume, 3.92795), 7.89291), 5.50322))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +6.9% | -19.3% | 77% of the account |
| US stocks | +0.8% | -8.0% | 72% of the account |

Test it on your tickers: `algo test 58 --crypto`

### Formula 59

The same idea as formula 58, compared inside industries and over longer windows.

```text
(-1 * Ts_Rank(decay_linear(correlation(IndNeutralize(((vwap * 0.728317) + (vwap * (1 - 0.728317))), IndClass.industry), volume, 4.25197), 16.2289), 8.19648))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +2.3% | -15.5% | 52% of the account |
| US stocks | +0.4% | -5.5% | 48% of the account |

Test it on your tickers: `algo test 59 --crypto`

### Formula 60

Buy tickers that closed near the low on high volume and had their 10-day high recently.

```text
(0 - (1 * ((2 * scale(rank(((((close - low) - (high - close)) / (high - low)) * volume)))) - scale(rank(ts_argmax(close, 10))))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -8.5% | -41.6% | 123% of the account |
| US stocks | -1.0% | -15.3% | 124% of the account |

Test it on your tickers: `algo test 60 --crypto`

### Formula 61

Buy when the price is closer to its 16-day low than its link with long-term volume suggests.

```text
(rank((vwap - ts_min(vwap, 16.1219))) < rank(correlation(vwap, adv180, 17.9282)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +2.1% | -7.6% | 27% of the account |
| US stocks | +1.1% | -1.8% | 24% of the account |

Test it on your tickers: `algo test 61 --crypto`

### Formula 62

Sell when price and volume are weakly linked while the open sits low in the day's range.

```text
((rank(correlation(vwap, sum(adv20, 22.4101), 9.91009)) < rank(((rank(open) + rank(open)) < (rank(((high + low) / 2)) + rank(high))))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +2.4% | -9.9% | 35% of the account |
| US stocks | -1.0% | -7.7% | 56% of the account |

Test it on your tickers: `algo test 62 --crypto`

### Formula 63

Bet against 2-day gains inside an industry, unless price and long-term volume rise together.

```text
((rank(decay_linear(delta(IndNeutralize(close, IndClass.industry), 2.25164), 8.22237)) - rank(decay_linear(correlation(((vwap * 0.318108) + (open * (1 - 0.318108))), sum(adv180, 37.2467), 13.557), 12.2883))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -1.8% | -14.4% | 38% of the account |
| US stocks | +1.2% | -2.9% | 33% of the account |

Test it on your tickers: `algo test 63 --crypto`

### Formula 64

Sell when the price has risen for 3 days without support from volume.

```text
((rank(correlation(sum(((open * 0.178404) + (low * (1 - 0.178404))), 12.7054), sum(adv120, 12.7054), 16.6208)) < rank(delta(((((high + low) / 2) * 0.178404) + (vwap * (1 - 0.178404))), 3.69741))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +10.6% | -4.8% | 41% of the account |
| US stocks | +0.4% | -3.9% | 34% of the account |

Test it on your tickers: `algo test 64 --crypto`

### Formula 65

Sell when the open is far above its 13-day low without support from volume.

```text
((rank(correlation(((open * 0.00817205) + (vwap * (1 - 0.00817205))), sum(adv60, 8.6911), 6.40374)) < rank((open - ts_min(open, 13.635)))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -5.9% | -19.7% | 43% of the account |
| US stocks | +1.5% | -3.5% | 40% of the account |

Test it on your tickers: `algo test 65 --crypto`

### Formula 66

Bet against a 3-day rise of the average price, adjusted by where the open and the low sit in the day's range.

```text
((rank(decay_linear(delta(vwap, 3.51013), 7.23052)) + Ts_Rank(decay_linear(((((low * 0.96633) + (low * (1 - 0.96633))) - vwap) / (open - ((high + low) / 2))), 11.4157), 6.72611)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +1.2% | -19.5% | 63% of the account |
| US stocks | +1.1% | -6.2% | 59% of the account |

Test it on your tickers: `algo test 66 --crypto`

### Formula 67

Sell tickers whose high has just jumped, adjusted by the link between price and volume in their sector.

```text
((rank((high - ts_min(high, 2.14593)))^rank(correlation(IndNeutralize(vwap, IndClass.sector), IndNeutralize(adv20, IndClass.subindustry), 6.02936))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +3.5% | -26.7% | 95% of the account |
| US stocks | +0.4% | -11.3% | 98% of the account |

Test it on your tickers: `algo test 67 --crypto`

### Formula 68

Sell when today's rise is stronger than the link between daily highs and volume.

```text
((Ts_Rank(correlation(rank(high), rank(adv15), 8.91644), 13.9333) < rank(delta(((close * 0.518371) + (low * (1 - 0.518371))), 1.06157))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.8% | -24.3% | 79% of the account |
| US stocks | -0.1% | -8.0% | 65% of the account |

Test it on your tickers: `algo test 68 --crypto`

### Formula 69

Sell after a strong 2-day jump inside an industry, adjusted by the link between price and volume.

```text
((rank(ts_max(delta(IndNeutralize(vwap, IndClass.industry), 2.72412), 4.79344))^Ts_Rank(correlation(((close * 0.490655) + (vwap * (1 - 0.490655))), adv20, 4.92416), 9.0615)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.8% | -19.9% | 63% of the account |
| US stocks | +1.2% | -6.8% | 66% of the account |

Test it on your tickers: `algo test 69 --crypto`

### Formula 70

Bet against today's rise of the average price, adjusted by the link between price and 50-day volume.

```text
((rank(delta(vwap, 1.29456))^Ts_Rank(correlation(IndNeutralize(close, IndClass.industry), adv50, 17.8256), 17.9171)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +8.0% | -22.1% | 89% of the account |
| US stocks | +0.7% | -9.8% | 88% of the account |

Test it on your tickers: `algo test 70 --crypto`

### Formula 71

Buy when price and long-term volume rise together, or when the open and the low sit above the average price.

```text
max(Ts_Rank(decay_linear(correlation(Ts_Rank(close, 3.43976), Ts_Rank(adv180, 12.0647), 18.0175), 4.20501), 15.6948), Ts_Rank(decay_linear((rank(((low + open) - (vwap + vwap)))^2), 16.4662), 4.4388))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.7% | -21.6% | 68% of the account |
| US stocks | +1.3% | -7.6% | 73% of the account |

Test it on your tickers: `algo test 71 --crypto`

### Formula 72

Buy when the price follows its 40-day volume more than today's volume.

```text
(rank(decay_linear(correlation(((high + low) / 2), adv40, 8.93345), 10.1519)) / rank(decay_linear(correlation(Ts_Rank(vwap, 3.72469), Ts_Rank(volume, 18.5188), 6.86671), 2.95011)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -4.8% | -22.7% | 57% of the account |
| US stocks | +2.1% | -5.8% | 64% of the account |

Test it on your tickers: `algo test 72 --crypto`

### Formula 73

Sell after a 4-day rise of the average price, or after a sharp 2-day drop of the open and the low.

```text
(max(rank(decay_linear(delta(vwap, 4.72775), 2.91864)), Ts_Rank(decay_linear(((delta(((open * 0.147155) + (low * (1 - 0.147155))), 2.03608) / ((open * 0.147155) + (low * (1 - 0.147155)))) * -1), 3.33829), 16.7411)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +3.4% | -23.0% | 81% of the account |
| US stocks | +1.5% | -8.3% | 80% of the account |

Test it on your tickers: `algo test 73 --crypto`

### Formula 74

Sell when the price follows today's volume more than its monthly volume.

```text
((rank(correlation(close, sum(adv30, 37.4843), 15.1365)) < rank(correlation(rank(((high * 0.0261661) + (vwap * (1 - 0.0261661)))), rank(volume), 11.4791))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -1.3% | -10.7% | 27% of the account |
| US stocks | -0.8% | -3.9% | 25% of the account |

Test it on your tickers: `algo test 74 --crypto`

### Formula 75

Buy when the price follows its 50-day volume more than the volume of the last 4 days.

```text
(rank(correlation(vwap, volume, 4.24304)) < rank(correlation(rank(low), rank(adv50), 12.4413)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -1.5% | -20.6% | 59% of the account |
| US stocks | +1.6% | -4.4% | 49% of the account |

Test it on your tickers: `algo test 75 --crypto`

### Formula 76

Sell steady daily risers, or tickers whose sector-adjusted lows rise together with volume.

```text
(max(rank(decay_linear(delta(vwap, 1.24383), 11.8259)), Ts_Rank(decay_linear(Ts_Rank(correlation(IndNeutralize(low, IndClass.sector), adv81, 8.14941), 19.569), 17.1543), 19.383)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -0.8% | -14.5% | 41% of the account |
| US stocks | +2.3% | -2.2% | 36% of the account |

Test it on your tickers: `algo test 76 --crypto`

### Formula 77

Buy when the middle of the day is above the average price and price rises with volume. Both must agree.

```text
min(rank(decay_linear(((((high + low) / 2) + high) - (vwap + high)), 20.0451)), rank(decay_linear(correlation(((high + low) / 2), adv40, 3.1614), 5.64125)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +9.0% | -9.2% | 50% of the account |
| US stocks | +0.8% | -5.7% | 52% of the account |

Test it on your tickers: `algo test 77 --crypto`

### Formula 78

Buy when the price follows its 40-day volume, adjusted by the 5-day link between price and volume.

```text
(rank(correlation(sum(((low * 0.352233) + (vwap * (1 - 0.352233))), 19.7428), sum(adv40, 19.7428), 6.83313))^rank(correlation(rank(vwap), rank(volume), 5.77492)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +11.9% | -4.5% | 43% of the account |
| US stocks | +0.2% | -5.6% | 47% of the account |

Test it on your tickers: `algo test 78 --crypto`

### Formula 79

Buy when the sector-adjusted rise is still small compared with the link between price and long-term volume.

```text
(rank(delta(IndNeutralize(((close * 0.60733) + (open * (1 - 0.60733))), IndClass.sector), 1.23438)) < rank(correlation(Ts_Rank(vwap, 3.60973), Ts_Rank(adv150, 9.18637), 14.6644)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +8.0% | -13.2% | 60% of the account |
| US stocks | +1.5% | -5.8% | 59% of the account |

Test it on your tickers: `algo test 79 --crypto`

### Formula 80

Sell after a 4-day rise inside an industry, adjusted by the link between daily highs and volume.

```text
((rank(Sign(delta(IndNeutralize(((open * 0.868128) + (high * (1 - 0.868128))), IndClass.industry), 4.04545)))^Ts_Rank(correlation(high, adv10, 5.11456), 5.53756)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +5.6% | -24.0% | 90% of the account |
| US stocks | +2.8% | -7.5% | 83% of the account |

Test it on your tickers: `algo test 80 --crypto`

### Formula 81

Sell when the price follows today's volume more than its volume over the last 50 days.

```text
((rank(Log(product(rank((rank(correlation(vwap, sum(adv10, 49.6054), 8.47743))^4)), 14.9655))) < rank(correlation(rank(vwap), rank(volume), 5.07914))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.2% | -9.6% | 28% of the account |
| US stocks | -0.2% | -4.9% | 38% of the account |

Test it on your tickers: `algo test 81 --crypto`

### Formula 82

Sell when opens keep rising and sector-adjusted volume rises with them.

```text
(min(rank(decay_linear(delta(open, 1.46063), 14.8717)), Ts_Rank(decay_linear(correlation(IndNeutralize(volume, IndClass.sector), ((open * 0.634196) + (open * (1 - 0.634196))), 17.4842), 6.92131), 13.4283)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -6.9% | -20.6% | 44% of the account |
| US stocks | +0.6% | -4.3% | 40% of the account |

Test it on your tickers: `algo test 82 --crypto`

### Formula 83

Buy when the close is below the average price on high volume, two days after a wide trading range.

```text
((rank(delay(((high - low) / (sum(close, 5) / 5)), 2)) * rank(rank(volume))) / (((high - low) / (sum(close, 5) / 5)) / (vwap - close)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -16.0% | -47.9% | 131% of the account |
| US stocks | +3.5% | -13.4% | 142% of the account |

Test it on your tickers: `algo test 83 --crypto`

### Formula 84

Compare the price with its 15-day high, then use the 4-day price change as a power. It is very sensitive to how big the price number is.

```text
SignedPower(Ts_Rank((vwap - ts_max(vwap, 15.3217)), 20.7127), delta(close, 4.96796))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -3.5% | -27.4% | 78% of the account |
| US stocks | +5.0% | -2.1% | 56% of the account |

Test it on your tickers: `algo test 84 --crypto`

### Formula 85

Buy when the price follows its monthly volume, adjusted by the short-term link between price and volume.

```text
(rank(correlation(((high * 0.876703) + (close * (1 - 0.876703))), adv30, 9.61331))^rank(correlation(Ts_Rank(((high + low) / 2), 3.70596), Ts_Rank(volume, 10.1595), 7.11408)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +5.3% | -12.5% | 51% of the account |
| US stocks | -1.1% | -7.0% | 49% of the account |

Test it on your tickers: `algo test 85 --crypto`

### Formula 86

Sell when the close is well above the average price without support from volume.

```text
((Ts_Rank(correlation(close, sum(adv20, 14.7444), 6.00049), 20.4195) < rank(((open + close) - (vwap + open)))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -11.0% | -34.5% | 84% of the account |
| US stocks | +0.6% | -8.4% | 75% of the account |

Test it on your tickers: `algo test 86 --crypto`

### Formula 87

Sell after a fresh daily rise, or when the price has become tied to the volume of its industry.

```text
(max(rank(decay_linear(delta(((close * 0.369701) + (vwap * (1 - 0.369701))), 1.91233), 2.65461)), Ts_Rank(decay_linear(abs(correlation(IndNeutralize(adv81, IndClass.industry), close, 13.4132)), 4.89768), 14.4535)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +11.6% | -14.5% | 73% of the account |
| US stocks | +2.2% | -6.5% | 71% of the account |

Test it on your tickers: `algo test 87 --crypto`

### Formula 88

Buy when opens and lows look strong compared with highs and closes, and the price follows volume.

```text
min(rank(decay_linear(((rank(open) + rank(low)) - (rank(high) + rank(close))), 8.06882)), Ts_Rank(decay_linear(correlation(Ts_Rank(close, 8.44728), Ts_Rank(adv60, 20.6966), 8.01266), 6.65053), 2.61957))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +7.3% | -9.2% | 46% of the account |
| US stocks | -0.5% | -6.3% | 48% of the account |

Test it on your tickers: `algo test 88 --crypto`

### Formula 89

Buy when the lows follow volume while the price has been falling compared with its industry.

```text
(Ts_Rank(decay_linear(correlation(((low * 0.967285) + (low * (1 - 0.967285))), adv10, 6.94279), 5.51607), 3.79744) - Ts_Rank(decay_linear(delta(IndNeutralize(vwap, IndClass.industry), 3.48158), 10.1466), 15.3012))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.4% | -21.4% | 67% of the account |
| US stocks | +0.5% | -7.3% | 64% of the account |

Test it on your tickers: `algo test 89 --crypto`

### Formula 90

Sell tickers at their 4-day high, adjusted by the link between lows and volume.

```text
((rank((close - ts_max(close, 4.66719)))^Ts_Rank(correlation(IndNeutralize(adv40, IndClass.subindustry), low, 5.38375), 3.21856)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +7.0% | -22.4% | 88% of the account |
| US stocks | +0.6% | -10.2% | 90% of the account |

Test it on your tickers: `algo test 90 --crypto`

### Formula 91

Buy when the price follows its monthly volume but not the volume of the last days.

```text
((Ts_Rank(decay_linear(decay_linear(correlation(IndNeutralize(close, IndClass.industry), volume, 9.74928), 16.398), 3.83219), 4.8667) - rank(decay_linear(correlation(vwap, adv30, 4.01303), 2.6809))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -2.0% | -21.7% | 61% of the account |
| US stocks | +0.5% | -7.0% | 61% of the account |

Test it on your tickers: `algo test 91 --crypto`

### Formula 92

Buy after several weak closes if the lows still follow volume.

```text
min(Ts_Rank(decay_linear(((((high + low) / 2) + close) < (low + open)), 14.7221), 18.8683), Ts_Rank(decay_linear(correlation(rank(low), rank(adv30), 7.58555), 6.94024), 6.80584))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.2% | -17.9% | 55% of the account |
| US stocks | -1.4% | -7.7% | 53% of the account |

Test it on your tickers: `algo test 92 --crypto`

### Formula 93

Buy when the industry-adjusted price follows long-term volume and the price has fallen lately.

```text
(Ts_Rank(decay_linear(correlation(IndNeutralize(vwap, IndClass.industry), adv81, 17.4193), 19.848), 7.54455) / rank(decay_linear(delta(((close * 0.524434) + (vwap * (1 - 0.524434))), 2.77377), 16.2664)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +9.9% | -3.0% | 34% of the account |
| US stocks | +1.2% | -3.0% | 34% of the account |

Test it on your tickers: `algo test 93 --crypto`

### Formula 94

Sell tickers far above their 11-day low, adjusted by the link between price and 60-day volume.

```text
((rank((vwap - ts_min(vwap, 11.5783)))^Ts_Rank(correlation(Ts_Rank(vwap, 19.6462), Ts_Rank(adv60, 4.02992), 18.0926), 2.70756)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +4.7% | -15.5% | 59% of the account |
| US stocks | +2.4% | -4.3% | 54% of the account |

Test it on your tickers: `algo test 94 --crypto`

### Formula 95

Buy when the open is near its 12-day low while the price still follows volume.

```text
(rank((open - ts_min(open, 12.4105))) < Ts_Rank((rank(correlation(sum(((high + low) / 2), 19.1351), sum(adv40, 19.1351), 12.8742))^5), 11.7584))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +10.7% | -3.2% | 37% of the account |
| US stocks | +0.7% | -3.1% | 30% of the account |

Test it on your tickers: `algo test 95 --crypto`

### Formula 96

Sell when price and volume have just started to rise together.

```text
(max(Ts_Rank(decay_linear(correlation(rank(vwap), rank(volume), 3.83878), 4.16783), 8.38151), Ts_Rank(decay_linear(Ts_ArgMax(correlation(Ts_Rank(close, 7.45404), Ts_Rank(adv60, 4.13242), 3.65459), 12.6556), 14.0365), 13.4143)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -2.3% | -17.5% | 46% of the account |
| US stocks | +1.1% | -6.1% | 59% of the account |

Test it on your tickers: `algo test 96 --crypto`

### Formula 97

Bet against steady rises inside an industry, unless the lows follow volume.

```text
((rank(decay_linear(delta(IndNeutralize(((low * 0.721001) + (vwap * (1 - 0.721001))), IndClass.industry), 3.3705), 20.4523)) - Ts_Rank(decay_linear(Ts_Rank(correlation(Ts_Rank(low, 7.87871), Ts_Rank(adv60, 17.255), 4.97547), 18.5925), 15.7152), 6.71659)) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -9.8% | -24.0% | 47% of the account |
| US stocks | +1.3% | -4.4% | 46% of the account |

Test it on your tickers: `algo test 97 --crypto`

### Formula 98

Buy when the price follows its weekly volume, minus how recently the link between open and volume was weakest.

```text
(rank(decay_linear(correlation(vwap, sum(adv5, 26.4719), 4.58418), 7.18088)) - rank(decay_linear(Ts_Rank(Ts_ArgMin(correlation(rank(open), rank(adv15), 20.8187), 8.62571), 6.95668), 8.07206)))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +2.8% | -11.9% | 42% of the account |
| US stocks | -1.6% | -6.2% | 38% of the account |

Test it on your tickers: `algo test 98 --crypto`

### Formula 99

Sell when the lows follow today's volume more than the price follows its 60-day volume.

```text
((rank(correlation(sum(((high + low) / 2), 19.8975), sum(adv60, 19.8975), 8.8136)) < rank(correlation(low, volume, 6.28259))) * -1)
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +0.7% | -13.7% | 42% of the account |
| US stocks | +0.3% | -4.1% | 36% of the account |

Test it on your tickers: `algo test 99 --crypto`

### Formula 100

Buy tickers that closed near the low on high volume, compared only with peers from the same industry.

```text
(0 - (1 * (((1.5 * scale(indneutralize(indneutralize(rank(((((close - low) - (high - close)) / (high - low)) * volume)), IndClass.subindustry), IndClass.subindustry))) - scale(indneutralize((correlation(close, rank(adv20), 5) - rank(ts_argmin(close, 30))), IndClass.subindustry))) * (volume / adv20))))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | -16.6% | -45.4% | 116% of the account |
| US stocks | -0.6% | -15.4% | 128% of the account |

Test it on your tickers: `algo test 100 --crypto`

### Formula 101

Buy tickers that closed above their open, measured against the range of the day.

```text
((close - open) / ((high - low) + .001))
```

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +6.0% | -36.7% | 141% of the account |
| US stocks | +1.2% | -14.7% | 136% of the account |

Test it on your tickers: `algo test 101 --crypto`
