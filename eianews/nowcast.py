"""Walk-forward nowcasts of the weekly inventory change, made before each EIA release.

Four expectations of the change ``y_w = stock_w - stock_{w-1}``:

* ``zero``: no change.
* ``last``: last week's change.
* ``five_year``: the average change in the same week of the previous five years, the reference quoted in every
  EIA report and most market commentary.
* ``model``: OLS on the five-year average, the last two changes, the gap of last week's stock to its five-year
  average, two annual Fourier terms and, for petroleum, last week's refinery utilization and its change. It is
  re-estimated every 52 weeks on the previous 520 weeks and only predicts weeks after its estimation window.

Everything on the right-hand side is published before the release of week ``w``. The few weeks in which two reports came
out together are the exception, so they are not scored.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import calendar
from .data import REPORT, STOCKS

EXPECTATIONS = ("zero", "last", "five_year", "model")


def five_year(series: pd.Series, years: int = 5, tolerance_days: int = 3) -> pd.Series:
    """Average of the values on the same calendar week of each of the previous ``years`` years (all required)."""
    s = series.dropna()
    lagged = []
    for k in range(1, years + 1):
        target = s.index - pd.DateOffset(years=k)
        v = s.reindex(target, method="nearest", tolerance=pd.Timedelta(days=tolerance_days))
        lagged.append(v.to_numpy())
    out = np.vstack(lagged).mean(axis=0)
    return pd.Series(out, index=s.index).reindex(series.index)


def features(eia: pd.DataFrame, stock: str) -> pd.DataFrame:
    level = eia[stock].dropna()
    y = level.diff()
    f = pd.DataFrame({"y": y})
    f["five_year"] = five_year(y)
    f["lag1"] = y.shift(1)
    f["lag2"] = y.shift(2)
    lvl5 = five_year(level)
    f["gap"] = (level / lvl5 - 1.0).shift(1)
    f["level_gap"] = (level - lvl5).shift(1)
    doy = 2 * np.pi * f.index.dayofyear / 365.25
    for k in (1, 2):
        f[f"sin{k}"] = np.sin(k * doy)
        f[f"cos{k}"] = np.cos(k * doy)
    if REPORT[stock] == "petroleum":
        util = eia["refinery_util"].reindex(f.index)
        f["util"] = util.shift(1)
        f["dutil"] = util.diff().shift(1)
    return f


def _design(f: pd.DataFrame) -> np.ndarray:
    cols = [c for c in f.columns if c not in ("y", "level_gap")]
    return np.column_stack([np.ones(len(f)), f[cols].to_numpy()])


def walk_forward(eia: pd.DataFrame, stock: str, window: int = 520, min_train: int = 260, step: int = 52) -> pd.DataFrame:
    f = features(eia, stock).dropna()
    x, y = _design(f), f.y.to_numpy()
    pred = np.full(len(f), np.nan)
    start = min_train
    while start < len(f):
        lo = max(0, start - window)
        coef, *_ = np.linalg.lstsq(x[lo:start], y[lo:start], rcond=None)
        stop = min(start + step, len(f))
        pred[start:stop] = x[start:stop] @ coef
        start = stop
    out = pd.DataFrame({"actual": f.y, "zero": 0.0, "last": f.lag1, "five_year": f.five_year, "model": pred, "gap": f.gap, "level_gap": f.level_gap}, index=f.index)
    return out.dropna(subset=["model"])


def all_nowcasts(eia: pd.DataFrame, stocks=STOCKS) -> dict[str, pd.DataFrame]:
    return {s: walk_forward(eia, s) for s in stocks}


def evaluate(nowcasts: dict, start: str | None = None, reference: str = "five_year") -> pd.DataFrame:
    """RMSE and MAE of each expectation, relative RMSE and Diebold-Mariano t against ``reference``, sign hit rate.

    Weeks whose report came out together with the one before are left out: their expectations use a number that was not
    published yet."""
    from .stats import diebold_mariano

    rows = []
    for stock, n in nowcasts.items():
        n = n[~calendar.releases(n.index, REPORT[stock]).double]
        if start is not None:
            n = n.loc[start:]
        for e in EXPECTATIONS:
            err = n.actual - n[e]
            row = {"stock": stock, "expectation": e, "weeks": len(n), "from": n.index[0].date(), "rmse": float(np.sqrt((err**2).mean())), "mae": float(err.abs().mean())}
            row["sign_hit"] = float((np.sign(n[e]) == np.sign(n.actual)).mean()) if e != "zero" else np.nan
            ref = n.actual - n[reference]
            row["rmse_rel"] = row["rmse"] / float(np.sqrt((ref**2).mean()))
            row["dm_t"] = diebold_mariano(err**2, ref**2)[0] if e != reference else np.nan
            rows.append(row)
    return pd.DataFrame(rows)
