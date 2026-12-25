# Options: 58 strategies

### 2.2 Covered call

You own the stock and sell a call (right to buy) on it, usually at a higher price, to collect a fee.

- **Wins when:** It gains when the stock stays flat or rises modestly.
- **Loses when:** It loses when the stock falls by more than the fee you collected.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.3 Covered put

You sell borrowed stock and also sell a put (right to sell), usually at a lower price, to collect a fee.

- **Wins when:** It gains when the stock stays flat or falls modestly.
- **Loses when:** It loses without limit when the stock rises past your entry plus the fee.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.4 Protective put

You own the stock and buy a put (right to sell) that works as insurance against a fall.

- **Wins when:** It gains when the stock rises by more than the insurance cost.
- **Loses when:** It loses a limited amount when the stock falls or stays flat.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.5 Protective call

You sell borrowed stock and buy a call (right to buy) that works as insurance against a rise.

- **Wins when:** It gains when the stock falls by more than the insurance cost.
- **Loses when:** It loses a limited amount when the stock rises or stays flat.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.6 Bull call spread

You buy a call (right to buy) near today's price and sell another call at a higher price to cut the cost.

- **Wins when:** It gains when the stock rises, up to the higher strike (agreed price).
- **Loses when:** It loses the cost when the stock ends below the lower strike (agreed price).
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.7 Bull put spread

You sell a put (right to sell) below today's price and buy a cheaper put at an even lower price as protection.

- **Wins when:** It gains when the stock stays above the higher strike (agreed price).
- **Loses when:** It loses a limited amount when the stock falls below both agreed prices.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.8 Bear call spread

You sell a call (right to buy) above today's price and buy a cheaper call at an even higher price as protection.

- **Wins when:** It gains when the stock stays below the lower strike (agreed price).
- **Loses when:** It loses a limited amount when the stock rises above both agreed prices.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.9 Bear put spread

You buy a put (right to sell) near today's price and sell another put at a lower price to cut the cost.

- **Wins when:** It gains when the stock falls, down to the lower strike (agreed price).
- **Loses when:** It loses the cost when the stock ends above the higher strike (agreed price).
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.10 Long synthetic forward

You buy a call (right to buy) and sell a put (right to sell) at the same price, which copies owning the stock.

- **Wins when:** It gains when the stock rises above the agreed price plus any cost.
- **Loses when:** It loses heavily when the stock falls, much like owning it.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.11 Short synthetic forward

You buy a put (right to sell) and sell a call (right to buy) at the same price, which copies betting against the stock.

- **Wins when:** It gains when the stock falls below the agreed price minus any cost.
- **Loses when:** It loses without limit when the stock keeps rising.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.12 Long risk reversal

You buy a call (right to buy) above today's price and sell a put (right to sell) below it to help pay for the call.

- **Wins when:** It gains when the stock rises well above the call's agreed price.
- **Loses when:** It loses heavily when the stock falls well below the put's agreed price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.13 Short risk reversal

You buy a put (right to sell) below today's price and sell a call (right to buy) above it to help pay for the put.

- **Wins when:** It gains when the stock falls well below the put's agreed price.
- **Loses when:** It loses without limit when the stock rises well above the call's agreed price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.14 Bull call ladder

You buy one call (right to buy) near today's price and sell two calls at two higher prices to reduce the cost.

- **Wins when:** It gains most when the stock ends between the two higher prices.
- **Loses when:** It loses without limit when the stock rises far above the highest price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.15 Bull put ladder

You sell one put (right to sell) near today's price and buy two puts at two lower prices.

- **Wins when:** It gains when the stock falls sharply, below both lower prices.
- **Loses when:** It loses a limited amount when the stock ends between the two lower prices.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.16 Bear call ladder

You sell one call (right to buy) near today's price and buy two calls at two higher prices.

- **Wins when:** It gains when the stock rises sharply, above both higher prices.
- **Loses when:** It loses a limited amount when the stock ends between the two higher prices.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.17 Bear put ladder

You buy one put (right to sell) near today's price and sell two puts at two lower prices to reduce the cost.

- **Wins when:** It gains most when the stock ends between the two lower prices.
- **Loses when:** It loses heavily when the stock falls far below the lowest price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.18 Calendar call spread

You buy a call (right to buy) that expires later and sell a call at the same price that expires sooner.

- **Wins when:** It gains when the stock sits near the agreed price at the first expiry.
- **Loses when:** It loses up to the cost when the stock moves far either way.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.19 Calendar put spread

You buy a put (right to sell) that expires later and sell a put at the same price that expires sooner.

- **Wins when:** It gains when the stock sits near the agreed price at the first expiry.
- **Loses when:** It loses when the stock moves far from the agreed price either way.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.20 Diagonal call spread

You buy a later-expiring call (right to buy) far below today's price and sell a sooner-expiring call above today's price.

- **Wins when:** It gains when the stock rises toward the sold call's price by first expiry.
- **Loses when:** It loses up to the cost when the stock falls sharply.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.21 Diagonal put spread

You buy a later-expiring put (right to sell) far above today's price and sell a sooner-expiring put below today's price.

- **Wins when:** It gains when the stock falls toward the sold put's price by first expiry.
- **Loses when:** It loses up to the cost when the stock rises sharply.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.22 Long straddle

You buy a call (right to buy) and a put (right to sell) at the same price, near today's stock price.

- **Wins when:** It gains when the stock moves either way by more than the total cost.
- **Loses when:** It loses up to the total cost when the stock barely moves.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.23 Long strangle

You buy a call (right to buy) above today's price and a put (right to sell) below it, which costs less than a straddle.

- **Wins when:** It gains when the stock makes a very large move either way.
- **Loses when:** It loses the full cost when the stock ends between the two prices.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.24 Long guts

You buy a call (right to buy) below today's price and a put (right to sell) above it, so both already have value.

- **Wins when:** It gains when the stock makes a large move either way.
- **Loses when:** It loses a limited amount when the stock ends between the two prices.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.25 Short straddle

You sell a call (right to buy) and a put (right to sell) at the same price, near today's stock price, to collect both fees.

- **Wins when:** It gains when the stock stays close to the agreed price.
- **Loses when:** It loses without limit when the stock moves far, especially upward.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.26 Short strangle

You sell a call (right to buy) above today's price and a put (right to sell) below it to collect both fees.

- **Wins when:** It gains when the stock ends between or near the two prices.
- **Loses when:** It loses without limit when the stock moves far, especially upward.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.27 Short guts

You sell a call (right to buy) below today's price and a put (right to sell) above it to collect two larger fees.

- **Wins when:** It gains when the stock ends between or near the two prices.
- **Loses when:** It loses without limit when the stock moves far, especially upward.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.28 Long call synthetic straddle

You sell borrowed stock and buy two of the same call (right to buy) near today's price, which copies a long straddle.

- **Wins when:** It gains when the stock makes a large move either way.
- **Loses when:** It loses a limited amount when the stock barely moves.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.29 Long put synthetic straddle

You buy the stock and two of the same put (right to sell) near today's price, which copies a long straddle.

- **Wins when:** It gains when the stock makes a large move either way.
- **Loses when:** It loses a limited amount when the stock barely moves.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.30 Short call synthetic straddle

You buy the stock and sell two of the same call (right to buy) near today's price, which copies a short straddle.

- **Wins when:** It gains when the stock stays close to the agreed price.
- **Loses when:** It loses without limit when the stock moves far, especially upward.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.31 Short put synthetic straddle

You sell borrowed stock and sell two of the same put (right to sell) near today's price, which copies a short straddle.

- **Wins when:** It gains when the stock stays close to the agreed price.
- **Loses when:** It loses without limit when the stock moves far, especially upward.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.32 Covered short straddle

You own the stock and sell both a call (right to buy) and a put (right to sell) at the same price to collect two fees.

- **Wins when:** It gains most when the stock ends at or above the agreed price.
- **Loses when:** It loses about twice as fast as the stock when the price falls.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.33 Covered short strangle

You own the stock, sell a call (right to buy) above today's price and sell a put (right to sell) below it.

- **Wins when:** It gains most when the stock ends at or above the call's price.
- **Loses when:** It loses when the stock falls, and faster below the put's agreed price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.34 Strap

You buy two of the same call (right to buy) and one put (right to sell) at one price near today's stock price.

- **Wins when:** It gains on a large move either way, and more on a rise.
- **Loses when:** It loses up to the total cost when the stock barely moves.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.35 Strip

You buy one call (right to buy) and two of the same put (right to sell) at one price near today's stock price.

- **Wins when:** It gains on a large move either way, and more on a fall.
- **Loses when:** It loses up to the total cost when the stock barely moves.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.36 Call ratio backspread

You sell one call (right to buy) near today's price and buy two calls at a higher price.

- **Wins when:** It gains when the stock rises sharply, well past the higher price.
- **Loses when:** It loses most when the stock ends exactly at the higher price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.37 Put ratio backspread

You sell one put (right to sell) near today's price and buy two puts at a lower price.

- **Wins when:** It gains when the stock falls sharply, well past the lower price.
- **Loses when:** It loses most when the stock ends exactly at the lower price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.38 Ratio call spread

You buy one call (right to buy) below today's price and sell two calls near today's price.

- **Wins when:** It gains most when the stock ends at the price of the sold calls.
- **Loses when:** It loses without limit when the stock rises sharply.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.39 Ratio put spread

You buy one put (right to sell) above today's price and sell two puts near today's price.

- **Wins when:** It gains most when the stock ends at the price of the sold puts.
- **Loses when:** It loses heavily when the stock falls sharply.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.40 Long call butterfly

You buy one call (right to buy) below and one above today's price, and sell two calls exactly halfway between them.

- **Wins when:** It gains most when the stock ends at the middle price.
- **Loses when:** It loses the small cost when the stock ends beyond either outer price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.40.1 Modified call butterfly

You buy one call (right to buy) below and one above today's price, and sell two between them, closer to the upper one.

- **Wins when:** It gains most when the stock ends at the middle price.
- **Loses when:** It loses the full cost when the stock ends below the lowest price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.41 Long put butterfly

You buy one put (right to sell) below and one above today's price, and sell two puts exactly halfway between them.

- **Wins when:** It gains most when the stock ends at the middle price.
- **Loses when:** It loses the small cost when the stock ends beyond either outer price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.41.1 Modified put butterfly

You buy one put (right to sell) below and one above today's price, and sell two between them, closer to the upper one.

- **Wins when:** It gains most when the stock ends at the middle price.
- **Loses when:** It loses most when the stock ends below the lowest price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.42 Short call butterfly

You sell one call (right to buy) below and one above today's price, and buy two calls exactly halfway between them.

- **Wins when:** It gains the small fee when the stock ends beyond either outer price.
- **Loses when:** It loses most when the stock ends at the middle price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.43 Short put butterfly

You sell one put (right to sell) below and one above today's price, and buy two puts exactly halfway between them.

- **Wins when:** It gains the small fee when the stock ends beyond either outer price.
- **Loses when:** It loses most when the stock ends at the middle price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.44 Long iron butterfly

You sell a call (right to buy) and a put (right to sell) near today's price, then buy a higher call and a lower put as protection.

- **Wins when:** It gains when the stock stays close to the middle price.
- **Loses when:** It loses a limited amount when the stock moves beyond either outer price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.45 Short iron butterfly

You buy a call (right to buy) and a put (right to sell) near today's price, then sell a higher call and a lower put.

- **Wins when:** It gains when the stock moves far from the middle price either way.
- **Loses when:** It loses up to the cost when the stock stays near the middle price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.46 Long call condor

At four rising prices, you buy the first call (right to buy), sell the second and third, and buy the fourth.

- **Wins when:** It gains most when the stock ends between the two middle prices.
- **Loses when:** It loses the small cost when the stock ends beyond either outer price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.47 Long put condor

At four rising prices, you buy the first put (right to sell), sell the second and third, and buy the fourth.

- **Wins when:** It gains most when the stock ends between the two middle prices.
- **Loses when:** It loses the small cost when the stock ends beyond either outer price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.48 Short call condor

At four rising prices, you sell the first call (right to buy), buy the second and third, and sell the fourth.

- **Wins when:** It gains the small fee when the stock ends beyond either outer price.
- **Loses when:** It loses most when the stock ends between the two middle prices.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.49 Short put condor

At four rising prices, you sell the first put (right to sell), buy the second and third, and sell the fourth.

- **Wins when:** It gains the small fee when the stock ends beyond either outer price.
- **Loses when:** It loses most when the stock ends between the two middle prices.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.50 Long iron condor

You sell a put (right to sell) below and a call (right to buy) above today's price, then buy a further put and call as protection.

- **Wins when:** It gains the fee when the stock ends between the two sold prices.
- **Loses when:** It loses a limited amount when the stock moves beyond either outer price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.51 Short iron condor

You buy a put (right to sell) below and a call (right to buy) above today's price, then sell a further put and call.

- **Wins when:** It gains when the stock moves far enough either way to cover the cost.
- **Loses when:** It loses the cost when the stock ends between the two bought prices.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.52 Long box

You buy a low call (right to buy) and a high put (right to sell), then sell a high call and a low put at the same prices.

- **Wins when:** It gains when the fixed final payment is larger than the cost.
- **Loses when:** It loses when the cost and trading fees exceed the fixed final payment.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.53 Collar

You own the stock, buy a put (right to sell) below today's price and sell a call (right to buy) above it to help pay.

- **Wins when:** It gains when the stock rises, up to the call's agreed price.
- **Loses when:** It loses a limited amount when the stock falls toward the put's price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.54 Bullish short seagull spread

You buy a call (right to buy) near today's price, then sell a higher call and a lower put (right to sell) to pay for it.

- **Wins when:** It gains when the stock rises, up to the highest price.
- **Loses when:** It loses heavily when the stock falls well below the put's agreed price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.55 Bearish long seagull spread

You buy a put (right to sell) below today's price, sell a call (right to buy) near it, and buy a higher call as protection.

- **Wins when:** It gains when the stock falls well below the put's agreed price.
- **Loses when:** It loses a limited amount when the stock rises to the highest price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.56 Bearish short seagull spread

You buy a put (right to sell) near today's price, then sell a lower put and a higher call (right to buy) to pay for it.

- **Wins when:** It gains when the stock falls, down to the lowest price.
- **Loses when:** It loses without limit when the stock rises above the call's agreed price.
- **You need:** option chain
- **Code:** `algos/options.py`

### 2.57 Bullish long seagull spread

You buy a call (right to buy) above today's price, sell a put (right to sell) near it, and buy a lower put as protection.

- **Wins when:** It gains when the stock rises well above the call's agreed price.
- **Loses when:** It loses a limited amount when the stock falls to the lowest price.
- **You need:** option chain
- **Code:** `algos/options.py`
