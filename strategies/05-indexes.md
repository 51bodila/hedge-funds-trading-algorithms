# Indexes: 5 strategies

[Home](../README.md) · [All 151 strategies](README.md)

| Number | Strategy | Code |
|---|---|---|
| 6.2 | [Index cash and carry](#62-index-cash-and-carry) | Card only |
| 6.3 | [Dispersion trading](#63-dispersion-trading) | Card only |
| 6.3.1 | [Dispersion trading with fewer stocks](#631-dispersion-trading-with-fewer-stocks) | Card only |
| 6.4 | [Index ETF arbitrage](#64-index-etf-arbitrage) | Card only |
| 6.5 | [Volatility targeting](#65-volatility-targeting) | Card only |

### 6.2 Index cash and carry

Work out the fair futures price from the index, interest rates and dividends. If the real futures price is higher, sell futures and buy the index stocks. If it is lower, do the opposite.

- **Wins when:** The price gap is bigger than your costs and then closes.
- **Loses when:** Faster traders take the gap, or trading costs exceed it.
- **You need:** Index, futures, dividends, interest rates

### 6.3 Dispersion trading

Sell a straddle (a call plus a put) on an index, and buy straddles on its member stocks. Use options near the current price with about one month left, and hold to expiry.

- **Wins when:** Individual stocks move a lot while the index stays fairly calm.
- **Loses when:** All stocks move together, so the index swings more than expected.
- **You need:** Index and stock options, stock returns

### 6.3.1 Dispersion trading with fewer stocks

Sell a straddle (a call plus a put) on the index, but buy straddles on only some members. For the S&P 500, choose about 100 stocks with the smallest company-specific risk.

- **Wins when:** The chosen stocks move a lot while the index stays calm.
- **Loses when:** Stocks move together, or the smaller group stops following the index.
- **You need:** Options prices, one year of returns

### 6.4 Index ETF arbitrage

Watch two funds tracking the same index, such as SPY and IVV. When one can be sold about 0.2% above the other's buying price, sell it and buy the other. Close when prices meet.

- **Wins when:** The two prices meet again after your orders are filled.
- **Loses when:** Orders fill slowly, and price slippage or fees exceed the small gap.
- **You need:** Live bid and ask quotes

### 6.5 Volatility targeting

Divide your target volatility (size of price swings) by the index's expected volatility. Put that share in the index and the rest in Treasury bonds. Adjust weekly, monthly, or after a large change.

- **Wins when:** The index rises calmly, so you hold a large share of it.
- **Loses when:** The index drops suddenly from calm, or rebounds while you hold little.
- **You need:** Index prices, expected volatility, Treasury yield
