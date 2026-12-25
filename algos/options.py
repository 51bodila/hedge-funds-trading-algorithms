"""Payoff engine for 58 option strategies.

Every strategy is a list of legs: (quantity, kind, strike label, expiry label).
A positive quantity is bought and a negative one is sold. The kind is "stock",
"call" or "put". The expiry label is "near" or "far" for calendar and diagonal
spreads and None when all options expire together.

All amounts are per share. Options are European, the stock pays no dividend,
and fees, taxes and bid-ask spreads are ignored.
"""

from math import erf, exp, inf, log, sqrt

import numpy as np


def _strategy(name, legs, **strikes):
    """Bundle a name, its legs and example strikes given as multiples of spot."""
    full_legs = [tuple(leg) + (None,) * (4 - len(leg)) for leg in legs]
    return {"name": name, "legs": full_legs, "example_strikes": strikes}


LONG_STOCK = (1, "stock")
SHORT_STOCK = (-1, "stock")

STRATEGIES = {
    "2.2": _strategy("Covered call", [LONG_STOCK, (-1, "call", "K")], K=1.05),
    "2.3": _strategy("Covered put", [SHORT_STOCK, (-1, "put", "K")], K=0.95),
    "2.4": _strategy("Protective put", [LONG_STOCK, (1, "put", "K")], K=0.95),
    "2.5": _strategy("Protective call", [SHORT_STOCK, (1, "call", "K")], K=1.05),
    "2.6": _strategy("Bull call spread", [(1, "call", "K1"), (-1, "call", "K2")], K1=1.0, K2=1.1),
    "2.7": _strategy("Bull put spread", [(1, "put", "K1"), (-1, "put", "K2")], K1=0.9, K2=0.95),
    "2.8": _strategy("Bear call spread", [(1, "call", "K1"), (-1, "call", "K2")], K1=1.1, K2=1.05),
    "2.9": _strategy("Bear put spread", [(1, "put", "K1"), (-1, "put", "K2")], K1=1.0, K2=0.9),
    "2.10": _strategy("Long synthetic forward", [(1, "call", "K"), (-1, "put", "K")], K=1.0),
    "2.11": _strategy("Short synthetic forward", [(1, "put", "K"), (-1, "call", "K")], K=1.0),
    "2.12": _strategy("Long risk reversal", [(1, "call", "K1"), (-1, "put", "K2")], K1=1.05, K2=0.95),
    "2.13": _strategy("Short risk reversal", [(1, "put", "K1"), (-1, "call", "K2")], K1=0.95, K2=1.05),
    "2.14": _strategy("Bull call ladder", [(1, "call", "K1"), (-1, "call", "K2"), (-1, "call", "K3")], K1=1.0, K2=1.05, K3=1.1),
    "2.15": _strategy("Bull put ladder", [(-1, "put", "K1"), (1, "put", "K2"), (1, "put", "K3")], K1=1.0, K2=0.95, K3=0.9),
    "2.16": _strategy("Bear call ladder", [(-1, "call", "K1"), (1, "call", "K2"), (1, "call", "K3")], K1=1.0, K2=1.05, K3=1.1),
    "2.17": _strategy("Bear put ladder", [(1, "put", "K1"), (-1, "put", "K2"), (-1, "put", "K3")], K1=1.0, K2=0.95, K3=0.9),
    "2.18": _strategy("Calendar call spread", [(1, "call", "K", "far"), (-1, "call", "K", "near")], K=1.0),
    "2.19": _strategy("Calendar put spread", [(1, "put", "K", "far"), (-1, "put", "K", "near")], K=1.0),
    "2.20": _strategy("Diagonal call spread", [(1, "call", "K1", "far"), (-1, "call", "K2", "near")], K1=0.85, K2=1.05),
    "2.21": _strategy("Diagonal put spread", [(1, "put", "K1", "far"), (-1, "put", "K2", "near")], K1=1.15, K2=0.95),
    "2.22": _strategy("Long straddle", [(1, "call", "K"), (1, "put", "K")], K=1.0),
    "2.23": _strategy("Long strangle", [(1, "call", "K1"), (1, "put", "K2")], K1=1.05, K2=0.95),
    "2.24": _strategy("Long guts", [(1, "call", "K1"), (1, "put", "K2")], K1=0.95, K2=1.05),
    "2.25": _strategy("Short straddle", [(-1, "call", "K"), (-1, "put", "K")], K=1.0),
    "2.26": _strategy("Short strangle", [(-1, "call", "K1"), (-1, "put", "K2")], K1=1.05, K2=0.95),
    "2.27": _strategy("Short guts", [(-1, "call", "K1"), (-1, "put", "K2")], K1=0.95, K2=1.05),
    "2.28": _strategy("Long call synthetic straddle", [SHORT_STOCK, (2, "call", "K")], K=1.0),
    "2.29": _strategy("Long put synthetic straddle", [LONG_STOCK, (2, "put", "K")], K=1.0),
    "2.30": _strategy("Short call synthetic straddle", [LONG_STOCK, (-2, "call", "K")], K=1.0),
    "2.31": _strategy("Short put synthetic straddle", [SHORT_STOCK, (-2, "put", "K")], K=1.0),
    "2.32": _strategy("Covered short straddle", [LONG_STOCK, (-1, "call", "K"), (-1, "put", "K")], K=1.05),
    "2.33": _strategy("Covered short strangle", [LONG_STOCK, (-1, "call", "K1"), (-1, "put", "K2")], K1=1.05, K2=0.95),
    "2.34": _strategy("Strap", [(2, "call", "K"), (1, "put", "K")], K=1.0),
    "2.35": _strategy("Strip", [(1, "call", "K"), (2, "put", "K")], K=1.0),
    "2.36": _strategy("Call ratio backspread", [(-1, "call", "K1"), (2, "call", "K2")], K1=1.0, K2=1.05),
    "2.37": _strategy("Put ratio backspread", [(-1, "put", "K1"), (2, "put", "K2")], K1=1.0, K2=0.95),
    "2.38": _strategy("Ratio call spread", [(-2, "call", "K1"), (1, "call", "K2")], K1=1.0, K2=0.95),
    "2.39": _strategy("Ratio put spread", [(-2, "put", "K1"), (1, "put", "K2")], K1=1.0, K2=1.05),
    "2.40": _strategy("Long call butterfly", [(1, "call", "K1"), (-2, "call", "K2"), (1, "call", "K3")], K1=1.05, K2=1.0, K3=0.95),
    "2.40.1": _strategy("Modified call butterfly", [(1, "call", "K1"), (-2, "call", "K2"), (1, "call", "K3")], K1=1.05, K2=1.0, K3=0.9),
    "2.41": _strategy("Long put butterfly", [(1, "put", "K1"), (-2, "put", "K2"), (1, "put", "K3")], K1=0.95, K2=1.0, K3=1.05),
    "2.41.1": _strategy("Modified put butterfly", [(1, "put", "K1"), (-2, "put", "K2"), (1, "put", "K3")], K1=0.9, K2=1.0, K3=1.05),
    "2.42": _strategy("Short call butterfly", [(-1, "call", "K1"), (2, "call", "K2"), (-1, "call", "K3")], K1=0.95, K2=1.0, K3=1.05),
    "2.43": _strategy("Short put butterfly", [(-1, "put", "K1"), (2, "put", "K2"), (-1, "put", "K3")], K1=1.05, K2=1.0, K3=0.95),
    "2.44": _strategy("Long iron butterfly", [(1, "put", "K1"), (-1, "put", "K2"), (-1, "call", "K2"), (1, "call", "K3")], K1=0.95, K2=1.0, K3=1.05),
    "2.45": _strategy("Short iron butterfly", [(-1, "put", "K1"), (1, "put", "K2"), (1, "call", "K2"), (-1, "call", "K3")], K1=0.95, K2=1.0, K3=1.05),
    "2.46": _strategy("Long call condor", [(1, "call", "K1"), (-1, "call", "K2"), (-1, "call", "K3"), (1, "call", "K4")], K1=0.925, K2=0.975, K3=1.025, K4=1.075),
    "2.47": _strategy("Long put condor", [(1, "put", "K1"), (-1, "put", "K2"), (-1, "put", "K3"), (1, "put", "K4")], K1=0.925, K2=0.975, K3=1.025, K4=1.075),
    "2.48": _strategy("Short call condor", [(-1, "call", "K1"), (1, "call", "K2"), (1, "call", "K3"), (-1, "call", "K4")], K1=0.925, K2=0.975, K3=1.025, K4=1.075),
    "2.49": _strategy("Short put condor", [(-1, "put", "K1"), (1, "put", "K2"), (1, "put", "K3"), (-1, "put", "K4")], K1=0.925, K2=0.975, K3=1.025, K4=1.075),
    "2.50": _strategy("Long iron condor", [(1, "put", "K1"), (-1, "put", "K2"), (-1, "call", "K3"), (1, "call", "K4")], K1=0.925, K2=0.975, K3=1.025, K4=1.075),
    "2.51": _strategy("Short iron condor", [(-1, "put", "K1"), (1, "put", "K2"), (1, "call", "K3"), (-1, "call", "K4")], K1=0.925, K2=0.975, K3=1.025, K4=1.075),
    "2.52": _strategy("Long box", [(1, "put", "K1"), (-1, "put", "K2"), (1, "call", "K2"), (-1, "call", "K1")], K1=1.05, K2=0.95),
    "2.53": _strategy("Collar", [LONG_STOCK, (1, "put", "K1"), (-1, "call", "K2")], K1=0.95, K2=1.05),
    "2.54": _strategy("Bullish short seagull spread", [(-1, "put", "K1"), (1, "call", "K2"), (-1, "call", "K3")], K1=0.95, K2=1.0, K3=1.05),
    "2.55": _strategy("Bearish long seagull spread", [(1, "put", "K1"), (-1, "call", "K2"), (1, "call", "K3")], K1=0.95, K2=1.0, K3=1.05),
    "2.56": _strategy("Bearish short seagull spread", [(-1, "put", "K1"), (1, "put", "K2"), (-1, "call", "K3")], K1=0.95, K2=1.0, K3=1.05),
    "2.57": _strategy("Bullish long seagull spread", [(1, "put", "K1"), (-1, "put", "K2"), (1, "call", "K3")], K1=0.95, K2=1.0, K3=1.05),
}


def _normal_cdf(x):
    return 0.5 * (1.0 + erf(x / sqrt(2.0)))


def black_scholes(kind, spot, strike, vol, days, rate=0.0):
    """Price of a European call or put; vol and rate are yearly decimals."""
    years = days / 365.0
    discounted_strike = strike * exp(-rate * max(years, 0.0))
    if spot <= 0 or years <= 0 or vol <= 0:
        sign = 1 if kind == "call" else -1
        return max(sign * (spot - discounted_strike), 0.0)
    spread = vol * sqrt(years)
    d1 = log(spot / discounted_strike) / spread + spread / 2.0
    d2 = d1 - spread
    if kind == "call":
        return spot * _normal_cdf(d1) - discounted_strike * _normal_cdf(d2)
    return discounted_strike * _normal_cdf(-d2) - spot * _normal_cdf(-d1)


def example_strikes(strategy_id, spot):
    """Sample strike prices around the given spot price."""
    multiples = STRATEGIES[strategy_id]["example_strikes"]
    return {label: round(multiple * spot, 4) for label, multiple in multiples.items()}


def payoff(strategy_id, spot_at_expiry, strikes, net_cost=0.0, entry_spot=None,
           vol=0.2, rate=0.0, extra_days=30):
    """Profit or loss per share at the (near) expiry.

    strikes: prices by label, for example {"K1": 100, "K2": 110}.
    net_cost: option premiums paid minus premiums received (negative = credit).
    entry_spot: stock price at the start, required when a leg is stock.
    vol, rate, extra_days: used only to value a far leg, which still has
    extra_days left when the near leg expires.
    Returns a float for one price and an array for many prices.
    """
    prices = np.asarray(spot_at_expiry, dtype=float)
    total = np.full(prices.shape, -float(net_cost))
    for quantity, kind, label, expiry in STRATEGIES[strategy_id]["legs"]:
        if kind == "stock":
            if entry_spot is None:
                raise ValueError(f"strategy {strategy_id} holds stock: pass entry_spot")
            value = prices - entry_spot
        elif expiry == "far":
            value = np.array([black_scholes(kind, price, strikes[label], vol, extra_days, rate)
                              for price in prices.ravel()]).reshape(prices.shape)
        elif kind == "call":
            value = np.maximum(prices - strikes[label], 0.0)
        else:
            value = np.maximum(strikes[label] - prices, 0.0)
        total = total + quantity * value
    return float(total) if total.ndim == 0 else total


def _bisect(profit, low, high):
    """Find the price between low and high where the profit changes sign."""
    low_is_positive = profit(low) > 0
    for _ in range(60):
        middle = (low + high) / 2.0
        if (profit(middle) > 0) == low_is_positive:
            low = middle
        else:
            high = middle
    return (low + high) / 2.0


def summary(strategy_id, spot, strikes=None, vol=0.2, days=30, rate=0.0, far_days=None):
    """Price the legs with Black-Scholes and describe the result at expiry.

    Returns name, net_cost, max_profit, max_loss and break_evens. max_loss is a
    positive number, or 0 when the position cannot lose. Unlimited values are inf.
    far_days is the life of the far leg and defaults to days + 30.
    """
    strategy = STRATEGIES[strategy_id]
    strikes = example_strikes(strategy_id, spot) if strikes is None else strikes
    far_days = days + 30 if far_days is None else far_days
    if far_days <= days:
        raise ValueError("far_days must be greater than days")

    net_cost = 0.0
    slope_above = 0
    for quantity, kind, label, expiry in strategy["legs"]:
        if kind != "put":
            slope_above += quantity
        if kind != "stock":
            life = far_days if expiry == "far" else days
            net_cost += quantity * black_scholes(kind, spot, strikes[label], vol, life, rate)

    def profit(price):
        return payoff(strategy_id, price, strikes, net_cost, spot, vol, rate, far_days - days)

    top = 10.0 * max(spot, *strikes.values())
    points = {0.0, top, *strikes.values()}
    if any(leg[3] == "far" for leg in strategy["legs"]):
        points.update(np.linspace(0.0, 3.0 * max(spot, *strikes.values()), 1501).tolist())
    points = sorted(points)
    profits = [profit(price) for price in points]

    break_evens = [round(_bisect(profit, points[i], points[i + 1]), 4)
                   for i in range(len(points) - 1)
                   if (profits[i] > 0) != (profits[i + 1] > 0)]
    return {
        "name": strategy["name"],
        "net_cost": net_cost,
        "max_profit": inf if slope_above > 0 else max(profits),
        "max_loss": inf if slope_above < 0 else max(0.0, -min(profits)),
        "break_evens": break_evens,
    }


if __name__ == "__main__":
    print("Stock at 100, volatility 20%, 30 days, rate 4%")
    print(f"{'id':<7}{'strategy':<31}{'net cost':>9}{'max gain':>10}{'max loss':>10}  break-even")
    for key in STRATEGIES:
        row = summary(key, spot=100, vol=0.2, days=30, rate=0.04)
        levels = ", ".join(f"{level:.2f}" for level in row["break_evens"]) or "none"
        print(f"{key:<7}{row['name']:<31}{row['net_cost']:>9.2f}{row['max_profit']:>10.2f}"
              f"{row['max_loss']:>10.2f}  {levels}")
