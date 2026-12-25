# 151 strategies

[Home](../README.md) · [101 formulas](../formulas/README.md) · [Results](../results/README.md)

Short cards in plain words: what you do, when it wins and when it loses. The number of each card is the section number in the book "151 Trading Strategies", so you can look up the full math there.

Read one in the terminal: `algo show 2.50` or `algo show "covered call"`.

| Market | Strategies | With code |
|---|---|---|
| [Options](01-options.md) | 58 | 58 |
| [Stocks](02-stocks.md) | 21 | 11 |
| [ETFs](03-etfs.md) | 8 | 5 |
| [Bonds](04-bonds.md) | 15 | 0 |
| [Indexes](05-indexes.md) | 5 | 0 |
| [Volatility](06-volatility.md) | 7 | 0 |
| [Currencies](07-currencies.md) | 6 | 1 |
| [Commodities](08-commodities.md) | 6 | 2 |
| [Futures](09-futures.md) | 7 | 3 |
| [Structured credit](10-structured-credit.md) | 6 | 0 |
| [Convertible bonds](11-convertible-bonds.md) | 2 | 0 |
| [Inflation, weather, energy](12-inflation-weather-energy.md) | 4 | 0 |
| [Crypto](13-crypto.md) | 2 | 0 |
| [Global macro](14-global-macro.md) | 4 | 0 |

## The 22 price rules we tested

These need only daily prices, so we could test them on the same data as the 101 formulas. Returns are per year after fees.

| Rule | Crypto | US stocks | Traded per day in crypto |
|---|---|---|---|
| 3.11 Single moving average | +18.4% | -3.6% | 38% |
| 4.1.2 Dual momentum | +14.0% | +10.2% | 6% |
| 3.4 Low volatility | +12.0% | -2.8% | 3% |
| 8.1 Moving averages with a noise filter | +7.9% | +1.0% | 4% |
| 10.4 Trend following | +4.4% | 0.0% | 15% |
| 9.5 Skewness premium | +3.5% | -1.8% | 3% |
| 3.12 Two moving averages | -0.6% | -3.2% | 23% |
| 4.1 Sector momentum rotation | -2.3% | +0.1% | 12% |
| 4.1.1 Sector momentum with a moving average | -4.5% | 0.0% | 16% |
| 3.1 Price momentum | -5.3% | +0.5% | 8% |
| 4.6 Multi-asset trend following | -6.8% | +9.1% | 21% |
| 9.4 Commodity value | -8.2% | Needs a longer history | 1% |
| 3.13 Three moving averages | -9.6% | -6.1% | 52% |
| 3.8 Pairs trading | -21.3% | -5.8% | 68% |
| 3.15 Channel | -27.0% | -0.5% | 19% |
| 3.9 Mean reversion in one group | -32.7% | -6.3% | 65% |
| 3.9.1 Mean reversion in several groups | -32.9% | -6.3% | 65% |
| 3.17 Nearest neighbors | -33.8% | -9.8% | 66% |
| 10.3 Contrarian trading | -34.5% | -6.4% | 65% |
| 4.4 ETF mean reversion | -46.1% | -16.3% | 141% |
| 10.3.1 Contrarian trading with volume | -48.1% | -8.4% | 81% |
| 3.14 Support and resistance | -53.1% | -16.9% | 138% |

How the test works and what it leaves out: [results](../results/README.md).
