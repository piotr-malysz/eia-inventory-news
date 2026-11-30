import numpy as np
import pandas as pd
import pytest

from eianews import nowcast


def _eia(n=900, seed=0):
    rng = np.random.default_rng(seed)
    idx = pd.date_range("2000-01-07", periods=n, freq="W-FRI")
    season = 3000 * np.sin(2 * np.pi * idx.dayofyear / 365.25)
    change = np.zeros(n)
    for t in range(1, n):
        change[t] = season[t] + 0.5 * (change[t - 1] - season[t - 1]) + 1500 * rng.standard_normal()
    stock = 300000 + np.cumsum(change)
    util = 90 + rng.standard_normal(n)
    return pd.DataFrame({"crude": stock, "refinery_util": util}, index=idx)


def test_five_year_average_uses_previous_years_only():
    idx = pd.date_range("2000-01-07", "2012-12-28", freq="W-FRI")
    s = pd.Series(idx.year.astype(float), index=idx)
    f = nowcast.five_year(s)
    assert f.loc["2010-06-04"] == pytest.approx(2007.0)
    assert f.loc[:"2004-12-31"].isna().all()


def test_walk_forward_has_no_look_ahead():
    eia = _eia()
    base = nowcast.walk_forward(eia, "crude")
    cut = base.index[300]
    moved = eia.copy()
    moved.loc[moved.index > cut, "crude"] += np.linspace(0, 5e5, (moved.index > cut).sum())
    other = nowcast.walk_forward(moved, "crude")
    pd.testing.assert_series_equal(base.model.loc[:cut], other.model.loc[:cut])


def test_model_beats_five_year_on_seasonal_ar_data():
    out = nowcast.evaluate({"crude": nowcast.walk_forward(_eia(), "crude")})
    rel = out.set_index("expectation").rmse_rel
    assert rel["model"] < 0.95
    assert rel["zero"] > 1.0
