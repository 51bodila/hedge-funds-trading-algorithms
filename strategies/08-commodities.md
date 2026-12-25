# Commodities: 6 strategies

[Home](../README.md) · [All 151 strategies](README.md)

| Number | Strategy | Code |
|---|---|---|
| 9.1 | [Roll yield](#91-roll-yield) | Card only |
| 9.2 | [Hedging pressure](#92-hedging-pressure) | Card only |
| 9.3 | [Diversifying with commodities](#93-diversifying-with-commodities) | Card only |
| 9.4 | [Commodity value](#94-commodity-value) | Yes |
| 9.5 | [Skewness premium](#95-skewness-premium) | Yes |
| 9.6 | [Pricing models](#96-pricing-models) | Card only |

### 9.1 Roll yield

Divide the price of the nearest futures contract by the next one. Buy commodities with the highest ratio and sell those with the lowest.

- **Wins when:** It makes money when contracts drift toward today's price as they age.
- **Loses when:** It loses when the spot price moves against the position.
- **You need:** prices of two futures contracts

### 9.2 Hedging pressure

Read the weekly CFTC report. Buy commodities where speculators mostly buy and producers mostly sell. Sell where the opposite is true. Hold for about 6 months.

- **Wins when:** It makes money when producers pay others to take their risk.
- **Loses when:** It loses when the crowd in the report is wrong.
- **You need:** weekly CFTC trader reports

### 9.3 Diversifying with commodities

Keep a fixed part of a stock portfolio in commodities and restore that share every month or year. An active version changes the share when the Federal Reserve changes rates.

- **Wins when:** It helps when commodities rise while stocks fall.
- **Loses when:** It hurts when stocks and commodities fall together.
- **You need:** daily prices

### 9.4 Commodity value

Divide the price of five years ago by the price today. Buy the third of commodities with the highest ratio, sell the lowest third, and update every month.

- **Wins when:** It makes money when prices return toward old levels.
- **Loses when:** It loses when supply or demand has changed for good.
- **You need:** daily prices
- **Code:** `algos/rules.py, commodity_value`
- **Our test:** crypto -8.2% per year after fees
- **Try it:** `algo test 9.4 --crypto`

### 9.5 Skewness premium

Check whether past big moves were mostly drops or jumps, which is called skewness. Buy commodities with more big drops, and sell those with more big jumps.

- **Wins when:** It makes money when buyers overpay for a chance of big jumps.
- **Loses when:** It loses when another big drop or jump arrives.
- **You need:** daily prices
- **Code:** `algos/rules.py, skewness_premium`
- **Our test:** crypto +3.5%, US stocks -1.8% per year after fees
- **Try it:** `algo test 9.5 --crypto`

### 9.6 Pricing models

Fit a model where the price is pulled back to a long-term level. Buy futures priced below the model and sell those priced above it.

- **Wins when:** It makes money when market prices move toward the model price.
- **Loses when:** It loses when the model only fits the past.
- **You need:** futures prices for many dates
