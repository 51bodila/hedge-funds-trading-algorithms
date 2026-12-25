"""Classic trading rules that need only daily prices (and sometimes volume).

Every function takes a Data object and returns a signal table: rows = days, columns = tickers,
higher = buy more. Row t uses only rows up to t, so the result can go straight into backtest.run.

backtest.run subtracts the average signal of the day. Rules that look at one ticker at a time
(moving averages, channel, trend) therefore become relative: if every ticker says "buy",
the default backtest holds nothing. dual_momentum and multi_asset_trend are buy-only rules,
so test them with long_only=True.

The numbers in the ids are the section numbers in "151 Trading Strategies" (Kakushadze, Serur, 2018).
A month is counted as 21 trading days. For crypto, which trades every day, use 30.
"""
import numpy as np
import pandas as pd

from .ops import indneutralize, rank

MONTH = 21


# --- helpers ---------------------------------------------------------------
def _past_return(price, days, skip=0):
    return price.shift(skip) / price.shift(skip + days) - 1


def _average(x, days):
    return x.rolling(days).mean()


def _hold(enter, leave, ready):
    """1 from the day `enter` is true until the day `leave` is true, else 0."""
    event = pd.DataFrame(np.where(enter, 1.0, np.where(leave, 0.0, np.nan)), enter.index, enter.columns)
    return event.ffill().fillna(0.0).where(ready)


# --- stocks ----------------------------------------------------------------
def momentum(data, lookback=12 * MONTH, skip=MONTH):
    """3.1  Return of the last 12 months, leaving out the most recent month."""
    return _past_return(data.close, lookback, skip)


def low_volatility(data, days=126):
    """3.4  Calm tickers score high, jumpy tickers score low."""
    return -data.returns.rolling(days).std()


def pairs_trading(data, days=5, history=252, refresh=MONTH, min_correlation=0.5):
    """3.8  Match the tickers that move together, then buy the laggard and sell the leader of each pair.

    Pairs are picked again every `refresh` days from the last `history` days. No partner means 0.
    """
    move = np.log(data.close).diff(days).to_numpy()
    out = np.full(move.shape, np.nan)
    pairs = []
    for t in range(history, len(move)):
        if (t - history) % refresh == 0:
            pairs = _match(data.returns.iloc[t - history + 1:t + 1].corr().to_numpy(), min_correlation)
        out[t] = 0.0
        for a, b in pairs:
            gap = (move[t, a] - move[t, b]) / 2
            out[t, a], out[t, b] = -gap, gap
    return pd.DataFrame(out, data.close.index, data.close.columns)


def _match(corr, minimum):
    """Closest pairs first, every ticker is used once."""
    rows, cols = np.triu_indices(len(corr), k=1)
    values = np.nan_to_num(corr[rows, cols], nan=-1.0)
    used, pairs = set(), []
    for i in np.argsort(-values, kind="stable"):
        a, b = int(rows[i]), int(cols[i])
        if values[i] < minimum:
            break
        if a not in used and b not in used:
            used |= {a, b}
            pairs.append((a, b))
    return pairs


def mean_reversion(data, days=5):
    """3.9  Buy what fell behind the group average, sell what ran ahead of it."""
    return -indneutralize(np.log(data.close).diff(days), None)


def mean_reversion_cluster(data, days=5):
    """3.9.1  The same, but every ticker is compared with its own sector (data.sector)."""
    return -indneutralize(np.log(data.close).diff(days), data.sector)


def single_moving_average(data, days=50):
    """3.11  1 when the price is above its average, -1 when it is below."""
    return np.sign(data.close - _average(data.close, days))


def two_moving_averages(data, fast=10, slow=30):
    """3.12  1 when the fast average is above the slow one, -1 when it is below."""
    return np.sign(_average(data.close, fast) - _average(data.close, slow))


def three_moving_averages(data, fast=3, middle=10, slow=21):
    """3.13  Enter when all three averages line up, leave when the fast one crosses the middle one."""
    a, b, c = (_average(data.close, d) for d in (fast, middle, slow))
    up = _hold((a > b) & (b > c), a <= b, c.notna())
    down = _hold((a < b) & (b < c), a >= b, c.notna())
    return up - down


def support_resistance(data):
    """3.14  Trade between levels that come from yesterday's high, low and close."""
    high, low, price = data.high.shift(1), data.low.shift(1), data.close
    center = (high + low + price.shift(1)) / 3
    resistance, support = 2 * center - low, 2 * center - high
    up = (price > center) & (price < resistance)
    down = (price < center) & (price > support)
    return (up.astype(float) - down.astype(float)).where(center.notna() & price.notna())


def channel(data, days=20):
    """3.15  Buy at the lowest close of the window, sell at the highest, keep the position in between."""
    low, high = data.close.rolling(days).min(), data.close.rolling(days).max()
    ready = low.notna() & (high > low)
    side = (data.close <= low).astype(float) - (data.close >= high).astype(float)
    return side.where(ready & (side != 0)).ffill().fillna(0.0).where(low.notna())


def knn(data, horizon=5, history=252, k=None):
    """3.17  Find the k past days that looked most like today and average what happened next.

    A day looks like today when price and volume stand in a similar place against their averages.
    Only days whose next `horizon` days are already known are used.
    """
    p, v = data.close, data.volume
    features = np.stack([(p / _average(p, 10) - 1).to_numpy(), (p / _average(p, 30) - 1).to_numpy(),
                         (_average(v, 10) / _average(v, 30)).to_numpy()], axis=2)
    features[~np.isfinite(features)] = np.nan
    result = (p.shift(-horizon) / p - 1).to_numpy()  # row s is known on day s + horizon
    k = k or int(np.sqrt(history))
    out = np.full(p.shape, np.nan)
    for t in range(history + horizon - 1, len(p)):
        past = slice(t - horizon - history + 1, t - horizon + 1)
        x, y, today = features[past], result[past], features[t]
        ok = np.isfinite(x).all(axis=2) & np.isfinite(y)
        lo = np.where(ok[..., None], x, np.inf).min(axis=0)
        hi = np.where(ok[..., None], x, -np.inf).max(axis=0)
        with np.errstate(invalid="ignore", divide="ignore"):
            distance = (((x - today) / (hi - lo)) ** 2).sum(axis=2)
        distance = np.where(ok & np.isfinite(distance), distance, np.inf)
        near = np.argsort(distance, axis=0, kind="stable")[:k]
        enough = np.isfinite(np.take_along_axis(distance, near, axis=0)).all(axis=0)
        guess = np.take_along_axis(y, near, axis=0).mean(axis=0)
        out[t] = np.where(enough, guess, np.nan)
    return pd.DataFrame(out, p.index, p.columns)


# --- ETFs --------------------------------------------------------------------
def sector_momentum(data, lookback=6 * MONTH):
    """4.1  Return of the last 6 months."""
    return _past_return(data.close, lookback)


def sector_momentum_filtered(data, lookback=6 * MONTH, average=200):
    """4.1.1  Leaders count only above their long average, laggards only below it."""
    ma = _average(data.close, average)
    place = rank(sector_momentum(data, lookback))
    place = place.sub(place.mean(axis=1), axis=0)
    agree = ((place > 0) & (data.close > ma)) | ((place < 0) & (data.close < ma))
    return place.where(agree, 0.0).where(place.notna() & ma.notna())


def dual_momentum(data, lookback=6 * MONTH, average=200, top=0.2, market=None, safe=None):
    """4.1.2  Hold the leaders while the market is above its long average, else hold `safe`.

    market  ticker of the index fund. If missing, the equal average of all other tickers is used.
    safe    ticker of the shelter, for example gold or Treasuries. If missing, the rule stays in cash.
    """
    picks = [c for c in data.close.columns if c not in (market, safe)]
    index = ((1 + data.returns[picks].mean(axis=1).fillna(0.0)).cumprod() if market is None
             else data.close[market])
    ma = _average(index, average)
    up = index > ma
    score = _past_return(data.close[picks], lookback)
    count = max(int(len(picks) * top), 1)
    leaders = (score.rank(axis=1, ascending=False, method="first") <= count).astype(float)
    out = pd.DataFrame(0.0, data.close.index, data.close.columns)
    out[picks] = leaders.mul(up.astype(float), axis=0)
    if safe is not None:
        out[safe] = (~up).astype(float)
    return out.where(ma.notna() & score.notna().any(axis=1), axis=0)


def etf_mean_reversion(data):
    """4.4  Buy a close near the low of the day, sell a close near the high (internal bar strength)."""
    size = (data.high - data.low).where(data.high > data.low)
    return 0.5 - (data.close - data.low) / size


def multi_asset_trend(data, lookback=6 * MONTH, average=200):
    """4.6  Return divided by volatility, only for tickers that are up and above their long average."""
    ma = _average(data.close, average)
    move = _past_return(data.close, lookback)
    vol = data.returns.rolling(lookback).std().replace(0, np.nan)
    return (move / vol).where((move > 0) & (data.close > ma), 0.0).where(move.notna() & ma.notna())


# --- currencies --------------------------------------------------------------
def hp_moving_averages(data, fast=21, slow=63, history=504, smooth=100 * 252 ** 2):
    """8.1  Two moving averages of a price that was cleaned with the Hodrick-Prescott filter.

    The filter is fitted again every day on the last `history` days, so it never sees the future.
    """
    bend = np.diff(np.eye(history), n=2, axis=0)
    trend = np.linalg.inv(np.eye(history) + smooth * bend.T @ bend)
    w = trend[-fast:].mean(axis=0) - trend[-slow:].mean(axis=0)
    out = np.full(data.close.shape, np.nan)
    if len(out) >= history:
        prices = np.log(data.close).to_numpy()
        out[history - 1:] = np.sign(np.lib.stride_tricks.sliding_window_view(prices, history, axis=0) @ w)
    return pd.DataFrame(out, data.close.index, data.close.columns)


# --- commodities ---------------------------------------------------------------
def commodity_value(data, days=5 * 252):
    """9.4  Price five years ago divided by the price today: high means cheap."""
    return data.close.shift(days) / data.close


def skewness_premium(data, days=252):
    """9.5  Buy tickers with rare big drops, sell tickers with rare big jumps."""
    return -data.returns.rolling(days).skew()


# --- futures -------------------------------------------------------------------
def contrarian(data, days=5):
    """10.3  Buy last week's losers and sell last week's winners, measured against the average."""
    return -indneutralize(_past_return(data.close, days), None)


def contrarian_volume(data, days=5):
    """10.3.1  The same, only for the half of tickers whose weekly volume grew the most.

    The full rule also asks for falling open interest, which daily price tables do not have.
    """
    week = data.volume.rolling(days).sum()
    growth = np.log((week / week.shift(days)).where(lambda x: x > 0))
    move = _past_return(data.close, days)
    busy = move.where(growth.ge(growth.median(axis=1), axis=0))
    return (-indneutralize(busy, None)).fillna(0.0).where(move.notna() & growth.notna())


def trend_following(data, lookback=12 * MONTH):
    """10.4  Direction of the past return, with smaller positions in jumpy markets."""
    vol = data.returns.rolling(lookback).std().replace(0, np.nan)
    return np.sign(_past_return(data.close, lookback)) / vol


RULES = {
    "3.1": momentum,
    "3.4": low_volatility,
    "3.8": pairs_trading,
    "3.9": mean_reversion,
    "3.9.1": mean_reversion_cluster,
    "3.11": single_moving_average,
    "3.12": two_moving_averages,
    "3.13": three_moving_averages,
    "3.14": support_resistance,
    "3.15": channel,
    "3.17": knn,
    "4.1": sector_momentum,
    "4.1.1": sector_momentum_filtered,
    "4.1.2": dual_momentum,
    "4.4": etf_mean_reversion,
    "4.6": multi_asset_trend,
    "8.1": hp_moving_averages,
    "9.4": commodity_value,
    "9.5": skewness_premium,
    "10.3": contrarian,
    "10.3.1": contrarian_volume,
    "10.4": trend_following,
}
