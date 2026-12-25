# Our results

[Home](../README.md) · [101 formulas](../formulas/README.md) · [151 strategies](../strategies/README.md)

We tested 123 algorithms that need only daily prices: the 101 formulas and 22 price rules. Each one was traded alone.

| | Crypto | US stocks |
|---|---|---|
| Tickers | 60 coins with the most trading on Binance in December 2022, including coins that were delisted later | 505 companies that were in the S&P 500 in February 2018 |
| Period | January 2023 to November 2026 | March 2014 to February 2018 |
| Fee per trade | 0.10% | 0.05% |
| Formulas that made money before fees | 50 of 101 | 75 of 101 |
| Formulas that made money after fees | 0 of 101 | 1 of 101 (formula 42) |
| Price rules that made money before fees | 12 of 22 | 13 of 21 |
| Price rules that made money after fees | 6 of 22 | 5 of 21 |
| Holding every ticker, equal money, no trading | -2.6% a year | +10.5% a year |
| Formulas, all numbers | [crypto_2023_2026.csv](crypto_2023_2026.csv) | [us_stocks_2014_2018.csv](us_stocks_2014_2018.csv) |
| Price rules, all numbers | [rules_crypto_2023_2026.csv](rules_crypto_2023_2026.csv) | [rules_us_stocks_2014_2018.csv](rules_us_stocks_2014_2018.csv) |

**The rules of the test**

- The signal of today is traded at the open of tomorrow and held for one day.
- Half of the money buys the tickers with a high signal, and the other half shorts the tickers with a low signal.
- Dual momentum (4.1.2) and multi-asset trend following (4.6) only buy. They put the money into the best 20% of the tickers.
- The account is rebalanced every day, and every dollar traded pays the fee.
- Commodity value (9.4) needs five years of prices before its first signal, so it is missing in the stock test.

**All 101 mixed into one position, slowed down to 10 days**

| | Before fees | After fees | Traded per day |
|---|---|---|---|
| Crypto | +8.9% a year | +1.0% a year | 21% of the account |
| US stocks | +2.4% a year | -0.4% a year | 22% of the account |

In crypto the mix lost 15.8% a year after fees in 2025 and 2026, so its small profit comes only from 2023 and 2024.

**What the test does not include**

- Luck. When 123 algorithms are tested, some of them look good by chance. Ten winners are ideas to test further, and they are no proof.
- The settings of the 22 price rules are the usual ones from the book. We did not tune them.
- The cost of borrowing coins or stocks for the short side, and the price impact of big orders.
- The stock list is the S&P 500 of 2018, so it already contains the winners. That makes the stock results look a little better than they should.
- Formula 56 needs market caps. We used the 60-day average dollar volume instead.
- We had no industry data for stocks, so formulas that compare inside an industry use the whole market there.
- Formula 84 reacts to the size of the price number, so its results differ between cheap and expensive tickers.
- The stock prices have no exact daily average price, so (high + low + close) / 3 is used.
