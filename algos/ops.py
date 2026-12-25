"""Building blocks used by the 101 formulas.

Every input is a pandas DataFrame: one row per day, one column per ticker.
Nothing here looks into the future: row t only uses rows up to t.
"""
import numpy as np
import pandas as pd


def _days(d):
    """The paper rounds fractional windows down (for example 8.93 days -> 8)."""
    return max(int(np.floor(d)), 1)


def _num(x):
    return x.astype(float) if isinstance(x, pd.DataFrame) else float(x)


# --- across tickers, on the same day -------------------------------------
def rank(x):
    """Cross-sectional rank from 0 to 1."""
    return _num(x).rank(axis=1, pct=True)


def scale(x, a=1.0):
    """Resize every day so that the absolute values add up to a."""
    x = _num(x)
    return x.mul(a).div(x.abs().sum(axis=1).replace(0, np.nan), axis=0)


def indneutralize(x, groups):
    """Subtract the group average (sector, industry, ...) on every day."""
    x = _num(x)
    if groups is None:
        return x.sub(x.mean(axis=1), axis=0)
    g = pd.Series(groups).reindex(x.columns).fillna("other")
    out = x.copy()
    for _, cols in g.groupby(g).groups.items():
        out[cols] = x[cols].sub(x[cols].mean(axis=1), axis=0)
    return out


# --- through time, for one ticker ----------------------------------------
def delay(x, d):
    return _num(x).shift(_days(d))


def delta(x, d):
    x = _num(x)
    return x - x.shift(_days(d))


def ts_sum(x, d):
    return _num(x).rolling(_days(d)).sum()


def product(x, d):
    return _num(x).rolling(_days(d)).apply(np.prod, raw=True)


def stddev(x, d):
    return _num(x).rolling(_days(d)).std()


def ts_min(x, d):
    return _num(x).rolling(_days(d)).min()


def ts_max(x, d):
    return _num(x).rolling(_days(d)).max()


def _windows(x, d):
    v = _num(x).to_numpy()
    if len(v) < d:
        return None
    return np.lib.stride_tricks.sliding_window_view(v, d, axis=0)


def _from_windows(x, d, values):
    out = np.full(x.shape, np.nan)
    if values is not None:
        out[d - 1:] = values
    return pd.DataFrame(out, index=x.index, columns=x.columns)


def _arg(x, d, pick):
    d = _days(d)
    w = _windows(x, d)
    if w is None:
        return _from_windows(x, d, None)
    bad = np.isnan(w).any(axis=2)
    pos = pick(np.where(np.isnan(w), 0.0, w), axis=2).astype(float) + 1
    pos[bad] = np.nan
    return _from_windows(x, d, pos)


def ts_argmax(x, d):
    """Which day of the window had the maximum (1 = oldest, d = today)."""
    return _arg(x, d, np.argmax)


def ts_argmin(x, d):
    """Which day of the window had the minimum (1 = oldest, d = today)."""
    return _arg(x, d, np.argmin)


def ts_rank(x, d):
    """Where today's value stands inside its own last d days, from 0 to 1."""
    d = _days(d)
    w = _windows(x, d)
    if w is None:
        return _from_windows(x, d, None)
    last = w[:, :, -1:]
    r = ((w < last).sum(axis=2) + ((w == last).sum(axis=2) + 1) / 2) / d
    r[np.isnan(w).any(axis=2)] = np.nan
    return _from_windows(x, d, r)


def decay_linear(x, d):
    """Weighted average, today weighs the most."""
    d = _days(d)
    w = _windows(x, d)
    if w is None:
        return _from_windows(x, d, None)
    k = np.arange(1, d + 1, dtype=float)
    return _from_windows(x, d, w @ (k / k.sum()))


def covariance(x, y, d):
    d = _days(d)
    x, y = _num(x), _num(y)
    ok = x.notna() & y.notna()
    x, y = x.where(ok), y.where(ok)
    m = lambda v: v.rolling(d).mean()
    return (m(x * y) - m(x) * m(y)) * d / max(d - 1, 1)


def correlation(x, y, d):
    """Rolling correlation. If one side did not move at all in the window, the answer is 0."""
    d = _days(d)
    x, y = _num(x), _num(y)
    a, b = _windows(x, d), _windows(y, d)
    if a is None:
        return _from_windows(x, d, None)
    a = a - a.mean(axis=2, keepdims=True)
    b = b - b.mean(axis=2, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        sa, sb = np.sqrt((a * a).sum(axis=2)), np.sqrt((b * b).sum(axis=2))
        r = (a * b).sum(axis=2) / (sa * sb)
    r[(sa < 1e-12) | (sb < 1e-12)] = 0.0
    return _from_windows(x, d, np.clip(r, -1, 1))


# --- element by element ---------------------------------------------------
def signed_power(x, a):
    x = _num(x)
    a = _num(a)
    with np.errstate(over="ignore", divide="ignore"):
        return np.sign(x) * np.power(x.abs(), a)


def power(x, a):
    x = _num(x)
    with np.errstate(over="ignore", divide="ignore", invalid="ignore"):
        return np.power(x, _num(a))


def log(x):
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.log(_num(x))


def sign(x):
    return np.sign(_num(x))


def absolute(x):
    return _num(x).abs()


def elementwise_min(x, y):
    return np.minimum(_num(x), _num(y))


def elementwise_max(x, y):
    return np.maximum(_num(x), _num(y))


def where(condition, yes, no):
    """condition ? yes : no"""
    c = condition.to_numpy(dtype=bool)
    pick = lambda v: v.to_numpy(dtype=float) if isinstance(v, pd.DataFrame) else float(v)
    return pd.DataFrame(np.where(c, pick(yes), pick(no)), index=condition.index, columns=condition.columns)
