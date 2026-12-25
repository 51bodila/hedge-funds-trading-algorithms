# Bonds: 15 strategies

[Home](../README.md) · [All 151 strategies](README.md)

| Number | Strategy | Code |
|---|---|---|
| 5.2 | [Bond bullet](#52-bond-bullet) | Card only |
| 5.3 | [Bond barbell](#53-bond-barbell) | Card only |
| 5.4 | [Bond ladder](#54-bond-ladder) | Card only |
| 5.5 | [Bond immunization](#55-bond-immunization) | Card only |
| 5.6 | [Dollar-duration-neutral butterfly](#56-dollar-duration-neutral-butterfly) | Card only |
| 5.7 | [Fifty-fifty butterfly](#57-fifty-fifty-butterfly) | Card only |
| 5.8 | [Regression-weighted butterfly](#58-regression-weighted-butterfly) | Card only |
| 5.8.1 | [Maturity-weighted butterfly](#581-maturity-weighted-butterfly) | Card only |
| 5.9 | [Low-risk bonds](#59-low-risk-bonds) | Card only |
| 5.10 | [Bond value](#510-bond-value) | Card only |
| 5.11 | [Bond carry](#511-bond-carry) | Card only |
| 5.12 | [Rolling down the yield curve](#512-rolling-down-the-yield-curve) | Card only |
| 5.13 | [Yield curve flattener and steepener](#513-yield-curve-flattener-and-steepener) | Card only |
| 5.14 | [CDS basis arbitrage](#514-cds-basis-arbitrage) | Card only |
| 5.15 | [Swap spread arbitrage](#515-swap-spread-arbitrage) | Card only |

Some of these contracts are mostly open only to funds and banks. The cards still show how the money is made.

### 5.2 Bond bullet

Buy bonds that all mature around the same date. Pick a far date if you expect interest rates to fall, or a near date if you expect them to rise. Spread purchases over time.

- **Wins when:** Rates move the way you expected for your chosen maturity.
- **Loses when:** Rates move the other way, and one maturity holds all your money.
- **You need:** Bond prices, yields and maturity dates

### 5.3 Bond barbell

Buy only short-term and long-term bonds, and skip the middle. The long bonds pay more, and the short bonds return cash that you can reinvest if interest rates rise.

- **Wins when:** Rates fall, or the gap between long and short rates shrinks.
- **Loses when:** Long rates rise, and reinvested short bonds do not make up the loss.
- **You need:** Bond yields, prices and maturities

### 5.4 Bond ladder

Split your money equally across bonds with evenly spaced maturity dates, for example ten steps. When the shortest bond is close to maturity, sell it and buy a new one at the far end.

- **Wins when:** Coupons arrive steadily, and maturing money is reinvested at good rates.
- **Loses when:** Interest rates rise and push down the price of every step.
- **You need:** Bond prices, coupons and maturity dates

### 5.5 Bond immunization

You owe a fixed sum on a known date. Buy two or three bonds whose average duration (price sensitivity to interest rates) matches that date, and rebalance the mix regularly.

- **Wins when:** All rates move together, so price changes and reinvested income roughly cancel.
- **Loses when:** Short and long rates move differently, or rebalancing costs pile up.
- **You need:** Payment date, bond yields and durations

### 5.6 Dollar-duration-neutral butterfly

Buy a short-term and a long-term bond, and sell a medium-term bond for the same total money. Choose sizes so that an equal move in all interest rates cancels out.

- **Wins when:** The medium-term yield rises compared with the short-term and long-term yields.
- **Loses when:** The medium-term yield falls compared with the other two yields.
- **You need:** Yields and durations of three bonds

### 5.7 Fifty-fifty butterfly

Buy a short-term and a long-term bond, and sell a medium-term one. Each bought bond carries exactly half of the sold bond's interest rate sensitivity, so the money amounts do not match.

- **Wins when:** The medium-term yield rises compared with the average of the other two.
- **Loses when:** The medium-term yield falls, or the extra cash needed costs too much.
- **You need:** Yields and durations of three bonds

### 5.8 Regression-weighted butterfly

Buy short-term and long-term bonds, and sell a medium-term one. Past data shows how much more the short side moves, usually more than one to one, and that ratio sets the sizes.

- **Wins when:** The medium-term yield rises, and the past ratio still holds.
- **Loses when:** The past ratio breaks, or the medium-term yield falls.
- **You need:** Yield history for three maturities

### 5.8.1 Maturity-weighted butterfly

Buy short-term and long-term bonds, and sell a medium-term one. The size ratio is the gap from short to medium maturity divided by the gap from medium to long maturity.

- **Wins when:** The medium-term yield rises compared with the short-term and long-term yields.
- **Loses when:** The medium-term yield falls, or the curve bends in an unexpected way.
- **You need:** Maturities, yields and durations

### 5.9 Low-risk bonds

Take company bonds rated AAA to A-, and buy the tenth with the shortest maturities. You can do the same with riskier bonds rated BB+ to B-.

- **Wins when:** Safer, shorter bonds keep giving better returns for the risk they carry.
- **Loses when:** Long or risky bonds rally, or companies in your list default.
- **You need:** Bond ratings, maturities and prices

### 5.10 Bond value

Estimate the fair extra yield of each bond over a risk-free bond from its credit rating and maturity. Buy the tenth of bonds whose real extra yield is highest compared with that estimate.

- **Wins when:** The market corrects, and the extra yield falls toward the estimate.
- **Loses when:** The bond looked cheap because the company really was in trouble.
- **You need:** Bond yields, ratings and maturities

### 5.11 Bond carry

For each bond, estimate the return if interest rates stay exactly as they are today. Buy the tenth of bonds with the highest estimate and sell short the tenth with the lowest.

- **Wins when:** The interest rate curve stays roughly the same while you hold.
- **Loses when:** Rates jump, and price moves wipe out the expected income.
- **You need:** Yields for all bond maturities

### 5.12 Rolling down the yield curve

Find where yields rise fastest as maturity gets longer. Buy medium-term or long-term bonds there, hold them as they age, sell them before maturity and buy new ones from the steepest part.

- **Wins when:** The curve stays steep, so ageing bonds gain value.
- **Loses when:** Rates rise, or the steep part of the curve becomes flat.
- **You need:** Yields for all bond maturities

### 5.13 Yield curve flattener and steepener

If you expect interest rates to rise, sell short-term bonds and buy long-term bonds of the same issuer. If you expect rates to fall, do the opposite. Match both sides' rate sensitivity.

- **Wins when:** The gap between long and short yields moves the way you expected.
- **Loses when:** The gap moves the other way, or the two sides are mismatched.
- **You need:** Two yields and durations, one issuer

### 5.14 CDS basis arbitrage

A credit default swap (CDS) is insurance against a bond default. When that insurance costs less than the bond's extra yield over a risk-free rate, buy both the bond and the insurance.

- **Wins when:** The bond's extra yield stays above insurance and borrowing costs.
- **Loses when:** Borrowing gets expensive, the insurer fails, or you must sell early.
- **You need:** CDS prices, bond yields, borrowing rates

### 5.15 Swap spread arbitrage

Enter a swap that pays you a fixed rate while you pay a floating rate, and sell short a Treasury bond of the same maturity. Reverse both sides if you expect rising floating rates.

- **Wins when:** In the first version, the floating rate falls against the repo (borrowing) rate.
- **Loses when:** In the first version, the floating rate rises against the repo rate.
- **You need:** Swap, Treasury, floating and repo rates
