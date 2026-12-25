# Stocks: 21 strategies

### 3.1 Price momentum

Rank stocks by their return over the past 12 months, skipping the latest month. Buy the top 10% and bet against the bottom 10%.

- **Wins when:** It makes money when past winners keep beating past losers.
- **Loses when:** It loses when the market turns sharply and old losers jump.
- **You need:** daily prices
- **Code:** `algos/rules.py, momentum`

### 3.2 Earnings momentum

Compare the latest quarterly profit per share with the one a year ago, divided by its usual variation over 8 quarters. Buy the top 10% and sell the bottom 10%.

- **Wins when:** It makes money when prices react slowly to surprising profits.
- **Loses when:** It loses when the surprise is already in the price.
- **You need:** quarterly earnings per share

### 3.3 Value

Divide each company's book value (assets minus debts) by its market value. Buy the 10% that look cheapest and bet against the 10% that look most expensive.

- **Wins when:** It makes money when cheap companies recover toward a normal price.
- **Loses when:** It loses when cheap companies stay cheap or fail.
- **You need:** book value and prices

### 3.4 Low volatility

Measure how much each stock moved per day over the last 6 to 12 months. Buy the calmest 10% and bet against the jumpiest 10%.

- **Wins when:** It makes money when calm stocks do better than jumpy ones.
- **Loses when:** It loses in fast rallies led by risky stocks.
- **You need:** daily prices
- **Code:** `algos/rules.py, low_volatility`

### 3.5 Implied volatility change

See how expected price swings in options changed last month. Buy stocks where they rose most in calls (bets on a rise), and sell where they rose most in puts (bets on a fall).

- **Wins when:** It makes money when option traders know something before stock traders.
- **Loses when:** It loses when the option move was only noise or hedging.
- **You need:** option prices

### 3.6 Multifactor portfolio

Score every stock on several measures, such as value and momentum, and average the ranks. Buy the best scores and sell the worst.

- **Wins when:** It makes money when one measure works while another one rests.
- **Loses when:** It loses when all the measures fail at the same time.
- **You need:** prices and book value

### 3.7 Residual momentum

Remove the part of each stock's return that comes from the market, company size and value, using 36 months. Rank what is left over 12 months, skipping the latest month.

- **Wins when:** It makes money when company-specific strength continues.
- **Loses when:** It loses when that strength was luck and fades.
- **You need:** monthly returns and factor returns

### 3.8 Pairs trading

Find two stocks that usually move together. When one runs ahead of the other, sell the leader and buy the laggard for the same amount of dollars.

- **Wins when:** It makes money when the gap between the two closes.
- **Loses when:** It loses when the gap keeps growing for a real reason.
- **You need:** daily prices
- **Code:** `algos/rules.py, pairs_trading`

### 3.9 Mean reversion in one group

Take a group of similar stocks and compute the average recent return. Buy those below the average and sell those above it, with more money on bigger gaps.

- **Wins when:** It makes money when stocks return to the group average.
- **Loses when:** It loses when the leaders keep leading.
- **You need:** daily prices
- **Code:** `algos/rules.py, mean_reversion`

### 3.9.1 Mean reversion in several groups

Split stocks into sectors. Inside each sector, buy the stocks that fell behind the sector average and sell the ones that ran ahead.

- **Wins when:** It makes money when stocks return to their sector average.
- **Loses when:** It loses when news about one company changes its price for good.
- **You need:** daily prices and sectors
- **Code:** `algos/rules.py, mean_reversion_cluster`

### 3.10 Mean reversion with weighted regression

Remove sector and other shared risks from recent returns with a regression (a line fit) that trusts calm stocks more. Buy what fell too much and sell what rose too much.

- **Wins when:** It makes money when unexplained moves are undone.
- **Loses when:** It loses when the unexplained move was real news.
- **You need:** daily prices, sectors and risk factors

### 3.11 Single moving average

Compute the average price of the last days. Hold the stock while its price is above that average, and sell or bet against it while the price is below.

- **Wins when:** It makes money in long, steady trends.
- **Loses when:** It loses when the price crosses its average back and forth.
- **You need:** daily prices
- **Code:** `algos/rules.py, single_moving_average`

### 3.12 Two moving averages

Compare the average price of the last 10 days with that of the last 30 days. Buy when the short average is above the long one, and sell when it is below.

- **Wins when:** It makes money when a trend lasts for weeks.
- **Loses when:** It loses in sideways markets with many false crossings.
- **You need:** daily prices
- **Code:** `algos/rules.py, two_moving_averages`

### 3.13 Three moving averages

Use averages of 3, 10 and 21 days. Buy when 3 is above 10 and 10 is above 21. Leave when the 3-day average falls to the 10-day one. Mirror this for falls.

- **Wins when:** It makes money in clear trends and skips some false signals.
- **Loses when:** It loses when it enters late and the trend ends.
- **You need:** daily prices
- **Code:** `algos/rules.py, three_moving_averages`

### 3.14 Support and resistance

Average yesterday's high, low and close to get a center. Buy above the center and take profit at the upper level. Sell below it and take profit at the lower level.

- **Wins when:** It makes money when the price travels from the center to a level.
- **Loses when:** It loses when the price keeps swinging around the center.
- **You need:** daily prices
- **Code:** `algos/rules.py, support_resistance`

### 3.15 Channel

Mark the highest and lowest price of the last days. Buy when the price touches the lowest, and sell when it touches the highest.

- **Wins when:** It makes money while the price bounces inside a range.
- **Loses when:** It loses when the price breaks out and keeps going.
- **You need:** daily prices
- **Code:** `algos/rules.py, channel`

### 3.16 Merger arbitrage

After a takeover is announced, buy the company being bought. If payment is in shares, also bet against the buyer's shares in the agreed ratio.

- **Wins when:** It makes money when the deal closes as announced.
- **Loses when:** It loses, often a lot, when the deal falls apart.
- **You need:** merger news and prices

### 3.17 Nearest neighbors

Find the past days whose price and volume looked most like today, and average what the stock did next. Buy if that average is clearly positive, and sell if clearly negative.

- **Wins when:** It makes money when similar days lead to similar results.
- **Loses when:** It loses when the future stops looking like the past.
- **You need:** daily prices and volume
- **Code:** `algos/rules.py, knn`

### 3.18 Statistical arbitrage

Forecast the return of many stocks, then let an optimizer choose position sizes with the best balance of expected return and risk, with equal dollars bought and sold.

- **Wins when:** It makes money when many small forecasts are slightly right.
- **Loses when:** It loses when forecasts fail or risk estimates are wrong.
- **You need:** return forecasts and daily prices

### 3.19 Market making

Offer to buy at the bid (the lower quoted price) and to sell at the ask (the higher one), and earn the difference between them.

- **Wins when:** It makes money when most other traders have no special information.
- **Loses when:** It loses when better informed or faster traders fill its orders.
- **You need:** live order book

### 3.20 Alpha combo

Combine a very large number of weak trading signals into one. Give more weight to steady signals and less to jumpy or overlapping ones.

- **Wins when:** It makes money when many weak signals add up and share costs.
- **Loses when:** It loses when the signals fade or share one mistake.
- **You need:** returns of many signals
