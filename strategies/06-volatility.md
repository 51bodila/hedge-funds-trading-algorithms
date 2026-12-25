# Volatility: 7 strategies

[Home](../README.md) · [All 151 strategies](README.md)

| Number | Strategy | Code |
|---|---|---|
| 7.2 | [VIX futures basis](#72-vix-futures-basis) | Card only |
| 7.3 | [Volatility carry with VXX and VXZ](#73-volatility-carry-with-vxx-and-vxz) | Card only |
| 7.3.1 | [VXX hedged with VIX futures](#731-vxx-hedged-with-vix-futures) | Card only |
| 7.4 | [Volatility risk premium](#74-volatility-risk-premium) | Card only |
| 7.4.1 | [Volatility risk premium with hedging](#741-volatility-risk-premium-with-hedging) | Card only |
| 7.5 | [Volatility skew with a long combo](#75-volatility-skew-with-a-long-combo) | Card only |
| 7.6 | [Variance swaps](#76-variance-swaps) | Card only |

Some of these contracts are mostly open only to funds and banks. The cards still show how the money is made.

### 7.2 VIX futures basis

Take the nearest VIX future minus the VIX index, and divide by trading days left, at least ten. Sell the future above 0.10 and exit below 0.05. Buy below -0.10 and exit above -0.05.

- **Wins when:** The future drifts toward the index while the index stays calm.
- **Loses when:** Volatility jumps while you are short, or collapses while you are long.
- **You need:** VIX index and futures prices

### 7.3 Volatility carry with VXX and VXZ

VXX holds short-term VIX futures and usually loses value as it renews them. Sell VXX short and buy VXZ, which holds four to seven month futures. Past returns set the hedge size.

- **Wins when:** Markets stay calm, and VXX loses value faster than VXZ.
- **Loses when:** Fear spikes, and VXX jumps much more than VXZ.
- **You need:** VXX and VXZ price history

### 7.3.1 VXX hedged with VIX futures

Sell the VXX note short, and buy a basket of VIX futures with about four to seven months left. Past returns set the weight of each future. Rebalance monthly or more often.

- **Wins when:** VXX loses value faster than the basket of longer futures.
- **Loses when:** Volatility spikes, and VXX rises more than the basket.
- **You need:** VXX and VIX futures history

### 7.4 Volatility risk premium

Compare the VIX at the start of the month with the S&P 500's actual volatility this month. If the VIX is higher, sell S&P 500 straddles (a call plus a put).

- **Wins when:** The market moves sideways, and the options sold lose value.
- **Loses when:** The market falls sharply, and volatility jumps. Losses can be very large.
- **You need:** VIX, S&P 500 options and returns

### 7.4.1 Volatility risk premium with hedging

Sell a straddle (a call plus a put) on the S&P 500. Then buy the index when it rises and sell it when it falls, so that small moves do not hurt you.

- **Wins when:** The options lose value over time faster than the hedging costs you.
- **Loses when:** The index moves far from the strike, and hedging costs too much.
- **You need:** S&P 500 options and live prices

### 7.5 Volatility skew with a long combo

Puts below the current price usually cost more than calls equally far above it. Sell the expensive put and buy the cheaper call. This is also a bet that the price will rise.

- **Wins when:** The price rises above the call strike, or stays above the put strike.
- **Loses when:** The price falls below the put strike minus the net premium received.
- **You need:** Option prices at several strikes

### 7.6 Variance swaps

A variance swap pays the difference between actual variance (squared volatility) and a level agreed in advance. Buy it if you expect bigger swings than agreed, or sell it if you expect smaller ones.

- **Wins when:** For a buyer, actual price swings are larger than the agreed level.
- **Loses when:** For a buyer, swings are smaller. A seller loses heavily in crashes.
- **You need:** Variance swap quotes, daily prices
