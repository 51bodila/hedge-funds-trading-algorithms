# Currencies: 6 strategies

[Home](../README.md) · [All 151 strategies](README.md)

| Number | Strategy | Code |
|---|---|---|
| 8.1 | [Moving averages with a noise filter](#81-moving-averages-with-a-noise-filter) | Yes |
| 8.2 | [Carry trade](#82-carry-trade) | Card only |
| 8.2.1 | [High-minus-low carry](#821-high-minus-low-carry) | Card only |
| 8.3 | [Dollar carry trade](#83-dollar-carry-trade) | Card only |
| 8.4 | [Momentum and carry combo](#84-momentum-and-carry-combo) | Card only |
| 8.5 | [Triangular arbitrage](#85-triangular-arbitrage) | Card only |

### 8.1 Moving averages with a noise filter

Smooth the exchange rate with the Hodrick-Prescott filter, which removes small jumps. Buy when the short average of the smooth line is above the long one, and sell when below.

- **Wins when:** It makes money when a currency trends for months.
- **Loses when:** It loses when the filter notices a turn too late.
- **You need:** daily or monthly prices
- **Code:** `algos/rules.py, hp_moving_averages`
- **Our test:** crypto +7.9%, US stocks +1.0% per year after fees
- **Try it:** `algo test 8.1 --crypto`

### 8.2 Carry trade

Borrow a currency with a low interest rate and hold one with a high interest rate. In practice, buy the currency whose forward price is below today's price.

- **Wins when:** It makes money when exchange rates stay calm and interest adds up.
- **Loses when:** It loses when the high-rate currency drops suddenly.
- **You need:** spot and forward exchange rates

### 8.2.1 High-minus-low carry

Rank many currencies by interest rate gap. Buy the group with the highest rates and sell the group with the lowest, using contracts of about one month.

- **Wins when:** It makes money when high-rate currencies fall less than expected.
- **Loses when:** It loses in crises, when high-rate currencies fall together.
- **You need:** spot and forward exchange rates

### 8.3 Dollar carry trade

Average the interest rate gap between a basket of foreign currencies and the dollar. If foreign rates are higher, buy the whole basket. If lower, sell it.

- **Wins when:** It makes money when foreign currencies hold their value and pay more interest.
- **Loses when:** It loses when the dollar rises in a panic.
- **You need:** spot and forward exchange rates

### 8.4 Momentum and carry combo

Run a trend rule and a carry rule together. Choose the split of money that would have given the smallest swings in the past.

- **Wins when:** It makes money when one rule covers the weak periods of the other.
- **Loses when:** It loses when both rules fail together.
- **You need:** exchange rates and interest rates

### 8.5 Triangular arbitrage

Change currency A into B, B into C, and C back into A at live prices. Trade only when you end with more than you started with.

- **Wins when:** It makes money when three quotes disagree for a moment.
- **Loses when:** It loses when prices move before all three trades finish.
- **You need:** live currency quotes
