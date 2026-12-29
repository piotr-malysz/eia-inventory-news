"""Do inventories relative to their five-year average predict futures returns over the next weeks?

The theory of storage says the risk premium is higher when inventories are low (Gorton, Hayashi and Rouwenhorst
2013), and relative inventories are a classic input of oil price forecasting models (Ye, Zyren and Shore 2005). Each
week, at the settlement of the release day, the predictor is the stock just published relative to its five-year
average; the target is the log return of the matching future over the next ``h`` trading days. Forecasts are
out of sample: the slope is estimated on an expanding window of past weeks only, starting after ``min_train`` weeks.

Nothing is used before it is known. When a report comes out after its usual day, because of a holiday or for another
reason, the predictor on that day is still the stock of the week before. And a past return enters the estimation only
once its last session is over; sixty sessions can take more than twelve weeks.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import calendar, stats
from .data import FUTURES, REPORT
from .nowcast import five_year

TARGET = {"crude": ("CL1 Comdty",), "gasoline": ("XB1 Comdty",), "distillate": ("HO1 Comdty",), "gas": ("NG1 Comdty",), "cushing": ("CL1 Comdty", "CO1 Comdty")}


def forward_sum(r: pd.Series, days: pd.DatetimeIndex, h: int) -> pd.Series:
    s = r.dropna()
    pos = s.index.get_indexer(days)
    c = np.concatenate([[0.0], np.cumsum(s.to_numpy())])
    out = [c[p + 1 + h] - c[p + 1] if 0 <= p and p + 1 + h <= len(s) else np.nan for p in pos]
    return pd.Series(out, index=days)


def last_session(r: pd.Series, days: pd.DatetimeIndex, h: int) -> pd.Series:
    """The session on which the return of ``forward_sum`` is complete."""
    s = r.dropna()
    pos = s.index.get_indexer(days)
    return pd.Series([s.index[p + h] if 0 <= p and p + h < len(s) else pd.NaT for p in pos], index=days)


def until_next(r: pd.Series, days: pd.DatetimeIndex) -> pd.Series:
    """What a position earns that is held from the settlement of each day to the settlement of the next one in ``days``.

    Holidays make some weeks shorter than five sessions, so a fixed five would count some sessions twice. The last
    position is held for five."""
    s = r.dropna()
    start = s.index.get_indexer(days)
    end = np.append(start[1:], min(start[-1] + 5, len(s) - 1))
    c = np.cumsum(s.to_numpy())
    return pd.Series(np.expm1(c[end] - c[start]), index=days)


def panel(eia: pd.DataFrame, returns: pd.DataFrame, stock: str, h: int = 20) -> pd.DataFrame:
    level = eia[stock].dropna()
    gap = 100 * (level / five_year(level) - 1.0)
    cal = calendar.releases(level.index, REPORT[stock])
    gap = gap.where(~cal.late, gap.shift(1))  # the last number published by the usual release day
    days = pd.DatetimeIndex(cal.release)
    fut = TARGET[stock]
    y = forward_sum(returns[fut[0]], days, h)
    if len(fut) == 2:
        y = y - forward_sum(returns[fut[1]], days, h)
    ends = pd.concat([last_session(returns[f], days, h) for f in fut], axis=1).max(axis=1)
    p = pd.DataFrame({"gap": gap.to_numpy(), "y": y.to_numpy(), "ends": ends.to_numpy()}, index=days).dropna()
    p["held"] = until_next(returns[fut[0]], p.index)
    if len(fut) == 2:
        p["held"] -= until_next(returns[fut[1]], p.index)  # the same amount in both legs
    return p


def out_of_sample(p: pd.DataFrame, min_train: int = 260) -> pd.DataFrame:
    """Expanding-window forecasts; a forecast uses only the targets that have ended by its day."""
    x, y = p.gap.to_numpy(), p.y.to_numpy()
    ended = p.ends.searchsorted(p.index, side="right")  # the targets end in the order of their weeks
    rows = []
    for t in range(min_train, len(p)):
        known = ended[t]
        X = np.column_stack([np.ones(known), x[:known]])
        coef, *_ = np.linalg.lstsq(X, y[:known], rcond=None)
        rows.append((p.index[t], y[t], y[:known].mean(), coef[0] + coef[1] * x[t], coef[1], p.held.iloc[t]))
    return pd.DataFrame(rows, columns=["date", "actual", "mean", "model", "slope", "held"]).set_index("date")


def evaluate(eia: pd.DataFrame, returns: pd.DataFrame, stocks=("crude", "gasoline", "distillate", "cushing", "gas"), h: int = 20, cost_bp: float = 3.0) -> tuple[pd.DataFrame, dict]:
    rows, paths = [], {}
    for stock in stocks:
        p = panel(eia, returns, stock, h)
        full = stats.ols(100 * p.y, p.gap, lags=int(np.ceil(h / 5)) + 2, names=["gap"])
        oos = out_of_sample(p, min_train=260 if stock != "gas" else 156)
        lags = int(np.ceil(h / 5)) + 2
        cw_t, cw_p = stats.clark_west(oos.actual, oos["mean"], oos.model, lags=lags)
        pos = np.sign(oos.model - 0.0)
        weekly = pos * oos.held - 1e-4 * cost_bp * pos.diff().abs().fillna(1.0) * len(TARGET[stock])
        long = oos.held
        paths[stock] = pd.DataFrame({"timing": weekly, "long": long})
        rows.append(
            {
                "stock": stock,
                "target": " - ".join(FUTURES[f] for f in TARGET[stock]),
                "weeks": len(p),
                "slope_full": full["coef"]["gap"],
                "t_full": full["t"]["gap"],
                "oos_from": oos.index[0].date(),
                "r2_oos_vs_mean": stats.r2_oos(oos.actual, oos["mean"], oos.model),
                "r2_oos_vs_zero": stats.r2_oos(oos.actual, np.zeros(len(oos)), oos.model),
                "cw_t": cw_t,
                "cw_p": cw_p,
                "sharpe_timing": weekly.mean() / weekly.std() * np.sqrt(52),
                "sharpe_long": long.mean() / long.std() * np.sqrt(52),
                "t_timing_vs_long": stats.mean_test(weekly - long, lags=4)[1],
            }
        )
    return pd.DataFrame(rows), paths
