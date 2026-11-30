import numpy as np
import pandas as pd
import pytest

from eianews import events, predict, stats


def test_ols_recovers_coefficients_and_classical_se():
    rng = np.random.default_rng(0)
    x = rng.standard_normal(5000)
    y = 1.0 + 2.0 * x + rng.standard_normal(5000)
    res = stats.ols(y, x, names=["x"])
    assert res["coef"]["x"] == pytest.approx(2.0, abs=0.05)
    assert res["se"]["x"] == pytest.approx(1 / np.sqrt(5000), rel=0.05)
    nw = stats.ols(y, x, lags=5, names=["x"])
    assert nw["se"]["x"] == pytest.approx(res["se"]["x"], rel=0.1)


def test_forecast_tests():
    rng = np.random.default_rng(1)
    signal = rng.standard_normal(3000)
    actual = 0.3 * signal + rng.standard_normal(3000)
    assert stats.r2_oos(actual, np.zeros(3000), 0.3 * signal) > 0.05
    t, p = stats.clark_west(actual, np.zeros(3000), 0.3 * signal)
    assert p < 0.01
    t, _ = stats.diebold_mariano((actual - 0.3 * signal) ** 2, actual**2)
    assert t > 3


def test_window_returns():
    idx = pd.bdate_range("2024-01-01", periods=12)
    r = pd.Series(np.arange(12, dtype=float) / 100, index=idx)
    w = events.window_returns(r, pd.DatetimeIndex([idx[3]]), after=2)
    assert w.pre.iloc[0] == pytest.approx(0.02)
    assert w.r0.iloc[0] == pytest.approx(0.03)
    assert w.post.iloc[0] == pytest.approx(0.04 + 0.05)


def test_day_effects_find_a_release_day_drop():
    idx = pd.bdate_range("2010-01-01", "2019-12-31")
    rng = np.random.default_rng(2)
    r = pd.Series(0.01 * rng.standard_normal(len(idx)), index=idx)
    days = events.calendar_days("2010-01-01", "2019-12-31", "gas")
    rel = pd.DatetimeIndex(days.release[~days.shifted])
    r[r.index.isin(rel)] -= 0.005
    df = events.day_effects(pd.DataFrame({"NG1 Comdty": r}), ["NG1 Comdty"], "gas", "2010-01-01", "2019-12-31")
    assert df.mean_release.iloc[0] == pytest.approx(-0.5, abs=0.1)
    assert df.diff_t.iloc[0] < -5
    assert df.share_of_days.iloc[0] == pytest.approx(0.2, abs=0.02)


def test_predictive_forecasts_use_only_realized_targets():
    idx = pd.date_range("2000-01-05", periods=400, freq="W-WED")
    rng = np.random.default_rng(3)
    p = pd.DataFrame({"gap": rng.standard_normal(400), "y": rng.standard_normal(400), "next_week": rng.standard_normal(400)}, index=idx)
    a = predict.out_of_sample(p, h=20, min_train=200)
    q = p.copy()
    q.iloc[300:, q.columns.get_loc("y")] += 100.0
    b = predict.out_of_sample(q, h=20, min_train=200)
    t = p.index[304]
    pd.testing.assert_series_equal(a.model.loc[:t], b.model.loc[:t])
    assert a.model.loc[p.index[305]] != b.model.loc[p.index[305]]
