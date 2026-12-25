# Futures: 7 strategies

[Home](../README.md) · [All 151 strategies](README.md)

| Number | Strategy | Code |
|---|---|---|
| 10.1 | [Hedging with futures](#101-hedging-with-futures) | Card only |
| 10.1.1 | [Cross-hedging](#1011-cross-hedging) | Card only |
| 10.1.2 | [Interest rate hedging](#1012-interest-rate-hedging) | Card only |
| 10.2 | [Calendar spread](#102-calendar-spread) | Card only |
| 10.3 | [Contrarian trading](#103-contrarian-trading) | Yes |
| 10.3.1 | [Contrarian trading with volume](#1031-contrarian-trading-with-volume) | Yes |
| 10.4 | [Trend following](#104-trend-following) | Yes |

### 10.1 Hedging with futures

If you must buy something later, buy a futures contract now to fix the price. If you must sell later, sell a contract now.

- **Wins when:** It pays when the price moves against your business.
- **Loses when:** It costs money when the price moves in your favor.
- **You need:** futures and spot prices

### 10.1.1 Cross-hedging

If your asset has no futures contract, use the contract of a similar asset. Choose the size from how closely the two prices moved in the past.

- **Wins when:** It works when the two prices move together.
- **Loses when:** It fails when the two prices drift apart.
- **You need:** futures and spot prices

### 10.1.2 Interest rate hedging

Protect a bond with interest rate futures. Sell futures if you fear higher rates, and buy if you fear lower ones. Match the size to each side's sensitivity to rates.

- **Wins when:** It pays when rates move the way you feared.
- **Loses when:** It fails when the bond and the futures move differently.
- **You need:** bond and futures prices, bond durations

### 10.2 Calendar spread

Buy the nearest contract and sell a later one if you expect scarce supply or strong demand. Do the reverse if you expect plenty of supply or weak demand.

- **Wins when:** It makes money when the near contract moves more, as expected.
- **Loses when:** It loses when supply or demand surprises the other way.
- **You need:** prices of two futures contracts

### 10.3 Contrarian trading

Each week, compare every futures contract with the average return of all. Buy last week's losers and sell last week's winners, with more money on bigger gaps.

- **Wins when:** It makes money when last week's moves are partly undone.
- **Loses when:** It loses when last week's trend continues.
- **You need:** daily prices
- **Code:** `algos/rules.py, contrarian`
- **Our test:** crypto -34.5%, US stocks -6.4% per year after fees
- **Try it:** `algo test 10.3 --crypto`

### 10.3.1 Contrarian trading with volume

Keep the half of contracts whose weekly volume grew most, then the half of those where open interest (contracts still open) grew least. Buy last week's losers and sell the winners.

- **Wins when:** It makes money when heavy trading pushed prices too far.
- **Loses when:** It loses when heavy trading marks the start of a trend.
- **You need:** daily prices, volume and open interest
- **Code:** `algos/rules.py, contrarian_volume`
- **Our test:** crypto -48.1%, US stocks -8.4% per year after fees
- **Try it:** `algo test 10.3.1 --crypto`

### 10.4 Trend following

Buy futures that rose over the past period and sell those that fell. Give each one less money when its price is jumpier.

- **Wins when:** It makes money when markets move one way for months.
- **Loses when:** It loses when markets go sideways or turn suddenly.
- **You need:** daily prices
- **Code:** `algos/rules.py, trend_following`
- **Our test:** crypto +4.4%, US stocks 0.0% per year after fees
- **Try it:** `algo test 10.4 --crypto`
