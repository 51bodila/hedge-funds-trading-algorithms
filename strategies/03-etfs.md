# ETFs: 8 strategies

### 4.1 Sector momentum rotation

Rank sector funds by their return over the last 6 to 12 months. Buy the strongest ones and hold them for 1 to 3 months.

- **Wins when:** It makes money when strong sectors stay strong.
- **Loses when:** It loses when leadership changes quickly between sectors.
- **You need:** daily prices
- **Code:** `algos/rules.py, sector_momentum`

### 4.1.1 Sector momentum with a moving average

Rank sector funds by momentum (past return). Buy a leader only above its average price of the last 100 to 200 days, and sell a laggard only below its own.

- **Wins when:** It makes money when sector strength and the long trend agree.
- **Loses when:** It loses when the filter reacts late to a turn.
- **You need:** daily prices
- **Code:** `algos/rules.py, sector_momentum_filtered`

### 4.1.2 Dual momentum

Buy the strongest sector funds only while the whole market is above its 100 to 200 day average. Otherwise hold something unrelated, such as gold or Treasury bonds.

- **Wins when:** It makes money in long rises and can avoid long falls.
- **Loses when:** It loses when the market crosses its average again and again.
- **You need:** daily prices
- **Code:** `algos/rules.py, dual_momentum`

### 4.2 Alpha rotation

Over about one year, measure the part of each fund's return that market, size and value do not explain. Buy the funds where this extra return is highest.

- **Wins when:** It makes money when the extra return continues.
- **Loses when:** It loses when the extra return was only luck.
- **You need:** daily prices and factor returns

### 4.3 R-squared

Measure how closely each fund follows common market factors. Buy funds that follow them least and have high extra return. Sell funds that follow them most and have low extra return.

- **Wins when:** It makes money when independent funds keep their extra return.
- **Loses when:** It loses when being different only means more risk.
- **You need:** fund returns and factor returns

### 4.4 ETF mean reversion

See where the fund closed between its low and high of the day. Buy funds that closed near the low and sell funds that closed near the high.

- **Wins when:** It makes money when one-day moves are partly undone.
- **Loses when:** It loses when the move continues or trading costs are high.
- **You need:** daily prices
- **Code:** `algos/rules.py, etf_mean_reversion`

### 4.5 Leveraged ETFs

Bet against a 2x or 3x fund and its inverse twin on the same index. Put the cash in Treasury bonds. Daily rebalancing tends to wear both funds down.

- **Wins when:** It makes money when the index swings without a direction.
- **Loses when:** It loses when the index moves strongly one way.
- **You need:** daily prices and borrowing fees

### 4.6 Multi-asset trend following

Keep only funds that rose over the last 6 to 12 months and trade above their 100 to 200 day average. Give more money to strong and calm ones.

- **Wins when:** It makes money when several markets trend up for months.
- **Loses when:** It loses when trends reverse suddenly.
- **You need:** daily prices
- **Code:** `algos/rules.py, multi_asset_trend`
