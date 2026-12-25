import numpy as np
import pandas as pd
import pytest

from algos import ops
from algos.alpha101 import FORMULAS, compute
from algos.backtest import run, weights
from algos.data import Data


def fake(days=420, tickers=12, seed=7):
    r = np.random.default_rng(seed)
    idx = pd.date_range("2024-01-01", periods=days)
    cols = [f"T{i}" for i in range(tickers)]
    t = lambda x: pd.DataFrame(x, idx, cols)
    close = 50 * np.exp(np.cumsum(r.normal(0, 0.02, (days, tickers)), axis=0))
    open_ = close * np.exp(r.normal(0, 0.008, close.shape))
    high = np.maximum(open_, close) * (1 + r.uniform(0, 0.01, close.shape))
    low = np.minimum(open_, close) * (1 - r.uniform(0, 0.01, close.shape))
    groups = {c: f"G{i % 3}" for i, c in enumerate(cols)}
    return dict(open=t(open_), high=t(high), low=t(low), close=t(close),
                volume=t(r.lognormal(12, 0.5, close.shape))), groups


FRAMES, GROUPS = fake()
DATA = Data(**FRAMES, sector=GROUPS)
CUT = Data(**{k: v.iloc[:-30] for k, v in FRAMES.items()}, sector=GROUPS)


def test_there_are_101():
    assert sorted(FORMULAS) == list(range(1, 102))


@pytest.mark.parametrize("n", range(1, 102))
def test_formula_runs_and_never_sees_the_future(n):
    full, cut = compute(n, DATA), compute(n, CUT)
    assert full.shape == DATA.close.shape
    assert full.iloc[-1].notna().any()
    pd.testing.assert_frame_equal(full.iloc[:-30], cut, check_freq=False)


def test_by_hand():
    d, t = DATA, -1
    o, h, l, c = (x.iloc[t] for x in (d.open, d.high, d.low, d.close))
    v, c1 = d.volume, d.close.iloc[t - 1]
    np.testing.assert_allclose(compute(101, d).iloc[t], (c - o) / (h - l + 0.001))
    np.testing.assert_allclose(compute(12, d).iloc[t], np.sign(v.iloc[t] - v.iloc[t - 1]) * -(c - c1))
    np.testing.assert_allclose(compute(54, d).iloc[t], -((l - c) * o**5) / ((l - h) * c**5))
    want = -np.corrcoef(d.open.iloc[-10:, 0], v.iloc[-10:, 0])[0, 1]
    np.testing.assert_allclose(compute(6, d).iloc[t, 0], want)


def test_operators():
    x = pd.DataFrame({"a": [3.0, 1.0, 2.0, 5.0]})
    assert ops.ts_rank(x, 3).iloc[2, 0] == pytest.approx(2 / 3)
    assert ops.ts_argmax(x, 4).iloc[3, 0] == 4
    assert ops.ts_argmin(x, 4).iloc[3, 0] == 2
    assert ops.decay_linear(x, 3).iloc[2, 0] == pytest.approx((3 * 1 + 1 * 2 + 2 * 3) / 6)
    assert ops.delay(x, 1.9).iloc[1, 0] == 3.0


def test_backtest_positions_and_fees():
    s = compute(3, DATA)
    assert weights(s).abs().sum(axis=1).iloc[-1] == pytest.approx(1)
    assert weights(s).sum(axis=1).iloc[-1] == pytest.approx(0, abs=1e-9)
    assert run(s, DATA, fee=0.001)["return_after_fees"] < run(s, DATA, fee=0)["return_after_fees"]
