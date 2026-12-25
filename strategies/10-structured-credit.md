# Structured credit: 6 strategies

[Home](../README.md) · [All 151 strategies](README.md)

| Number | Strategy | Code |
|---|---|---|
| 11.2 | [Equity tranche hedged with an index](#112-equity-tranche-hedged-with-an-index) | Card only |
| 11.3 | [Senior tranche hedged with an index](#113-senior-tranche-hedged-with-an-index) | Card only |
| 11.4 | [Low tranche hedged with a high tranche](#114-low-tranche-hedged-with-a-high-tranche) | Card only |
| 11.5 | [Tranche hedged with a single CDS](#115-tranche-hedged-with-a-single-cds) | Card only |
| 11.6 | [CDO curve trade](#116-cdo-curve-trade) | Card only |
| 11.7 | [Mortgage-backed securities](#117-mortgage-backed-securities) | Card only |

Some of these contracts are mostly open only to funds and banks. The cards still show how the money is made.

### 11.2 Equity tranche hedged with an index

Buy the riskiest slice of a credit pool, which absorbs the first losses and pays the highest premium. Sell a credit index against it, sized by how both react to credit spread changes.

- **Wins when:** Few borrowers default, and premiums received exceed premiums paid.
- **Loses when:** Defaults hit the pool, because your slice takes the first losses.
- **You need:** Slice prices, index spreads, default model

### 11.3 Senior tranche hedged with an index

Sell a safer slice of a credit pool, which means that you pay a small premium for protection. Buy the credit index, which pays you more. Size it so that small spread changes cancel.

- **Wins when:** Few borrowers default, and the index pays more than the slice costs.
- **Loses when:** Defaults hit the index but do not reach the safer slice.
- **You need:** Slice prices, index spreads, default model

### 11.4 Low tranche hedged with a high tranche

Buy a risky slice of a credit pool, which pays a high premium. Sell a safer slice of the pool as a hedge, sized by how each one reacts to credit spread changes.

- **Wins when:** Defaults stay low, and you keep the difference between the two premiums.
- **Loses when:** Defaults hit the risky slice, while the safer slice barely reacts.
- **You need:** Slice prices and a default model

### 11.5 Tranche hedged with a single CDS

Buy a risky slice of a credit pool. As a hedge, buy default insurance (a CDS) on one company, with a premium lower than the slice pays. Size it by sensitivity to credit spreads.

- **Wins when:** Defaults stay low, and the slice pays more than the insurance costs.
- **Loses when:** Companies that you did not insure default and damage the slice.
- **You need:** Slice prices, CDS spreads, default model

### 11.6 CDO curve trade

Trade two maturities of a credit pool slice. If you expect the gap between long and short spreads to shrink, sell the short-term slice and buy the long-term one. Otherwise, do the opposite.

- **Wins when:** The gap between long and short credit spreads moves as you expected.
- **Loses when:** The gap moves the other way, or defaults hit the slice you own.
- **You need:** Slice spreads for several maturities

### 11.7 Mortgage-backed securities

Buy a security that passes on homeowners' mortgage payments, and hedge its interest rate risk with swaps. Use past data to estimate how its price reacts to the five-year swap rate.

- **Wins when:** Rates stay steady, and mortgage income exceeds the cost of the hedge.
- **Loses when:** Rates fall and owners repay early, or rates jump beyond the hedge.
- **You need:** Mortgage security prices, five-year swap rates
