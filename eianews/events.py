"""What happens to energy futures on and after EIA release days."""

from __future__ import annotations

import numpy as np
import pandas as pd

from . import calendar, stats
from .data import FUTURES, REPORT
from .nowcast import EXPECTATIONS

PETROLEUM_FUTURES = ("CL1 Comdty", "CO1 Comdty", "XB1 Comdty", "HO1 Comdty", "QS1 Comdty")
OWN_FUTURE = {"crude": "CL1 Comdty", "gasoline": "XB1 Comdty", "distillate": "HO1 Comdty", "cushing": "CL1 Comdty", "gas": "NG1 Comdty"}


def ex_ante_sd(r: pd.Series, halflife: int = 42) -> pd.Series:
    """EWMA standard deviation from returns up to the day before (so it is known before the release)."""
    s = r.dropna()
    return np.sqrt((s * s).ewm(halflife=halflife, min_periods=60).mean().shift(1))


def window_returns(r: pd.Series, days: pd.DatetimeIndex, after: int = 5) -> pd.DataFrame:
    """Return on each event day (``r0``), the day before (``pre``), the sum over the next ``after`` trading days
    (``post``) and the event-day return in units of its ex-ante standard deviation (``r0n``)."""
    s = r.dropna()
    sd = ex_ante_sd(s).to_numpy()
    pos = s.index.get_indexer(days)
    vals = s.to_numpy()
    c = np.concatenate([[0.0], np.cumsum(vals)])
    rows = []
    for p in pos:
        if p < 1 or p + after >= len(vals):
            rows.append((np.nan,) * 4)
            continue
        rows.append((vals[p - 1], vals[p], c[p + 1 + after] - c[p + 1], vals[p] / sd[p]))
    return pd.DataFrame(rows, index=days, columns=["pre", "r0", "post", "r0n"])


def event_table(nowcasts: dict, returns: pd.DataFrame, start: str, end: str | None = None) -> dict[str, pd.DataFrame]:
    """Per stock: release day, standardized surprises under each expectation, and returns of every future."""
    out = {}
    for stock, n in nowcasts.items():
        cal = calendar.releases(n.index, REPORT[stock])
        t = n.join(cal)
        t = t[~t.shifted & ~t.double & (t.release >= pd.Timestamp(start))]
        if end is not None:
            t = t[t.release <= pd.Timestamp(end)]
        for e in EXPECTATIONS:
            s = t.actual - t[e]
            t[f"z_{e}"] = s / s.std()
        for fut in FUTURES:
            w = window_returns(returns[fut], pd.DatetimeIndex(t.release))
            for col in w.columns:
                t[f"{col}_{fut.split()[0]}"] = w[col].to_numpy()
        out[stock] = t
    return out


def _code(fut: str) -> str:
    return fut.split()[0]


def reactions(events: dict, futures=tuple(FUTURES)) -> pd.DataFrame:
    """Release-day return (in %) on one standardized surprise, for every expectation, stock and future."""
    rows = []
    for stock, t in events.items():
        futs = futures if REPORT[stock] == "petroleum" else ("NG1 Comdty", "CL1 Comdty")
        for fut in futs:
            for e in EXPECTATIONS:
                res = stats.ols(100 * t[f"r0_{_code(fut)}"], t[f"z_{e}"], names=["z"])
                rows.append({"stock": stock, "future": FUTURES[fut], "expectation": e, "beta": res["coef"]["z"], "t": res["t"]["z"], "r2": res["r2"], "n": res["n"]})
    return pd.DataFrame(rows)


def joint_petroleum(events: dict, expectation: str = "model", stocks=("crude", "gasoline", "distillate"), futures=PETROLEUM_FUTURES) -> pd.DataFrame:
    """All petroleum surprises of the same report in one regression per future."""
    rows = []
    base = events[stocks[0]]
    for fut in futures:
        y = 100 * base[f"r0_{_code(fut)}"]
        x = pd.DataFrame({s: events[s][f"z_{expectation}"] for s in stocks}).reindex(y.index)
        res = stats.ols(y, x, names=list(stocks))
        row = {"future": FUTURES[fut], "r2": res["r2"], "n": res["n"]}
        for s in stocks:
            row[f"beta_{s}"] = res["coef"][s]
            row[f"t_{s}"] = res["t"][s]
        rows.append(row)
    return pd.DataFrame(rows)


def state_dependence(events: dict, expectation: str = "model") -> pd.DataFrame:
    """Does the reaction depend on how full storage is? ``gap`` is last week's stock vs its five-year average.

    Returns are measured in units of their ex-ante standard deviation, so a stronger reaction in volatile periods
    (which are also periods of unusual inventories) does not show up as state dependence.
    """
    rows = []
    for stock, t in events.items():
        fut = _code(OWN_FUTURE[stock])
        z = t[f"z_{expectation}"]
        y = t[f"r0n_{fut}"]
        gap = (t.gap - t.gap.mean()) / t.gap.std()
        res = stats.ols(y, pd.DataFrame({"z": z, "z_x_gap": z * gap, "gap": gap}), names=["z", "z_x_gap", "gap"])
        q = t.gap.quantile([1 / 3, 2 / 3]).to_numpy()
        row = {"stock": stock, "future": FUTURES[OWN_FUTURE[stock]], "beta": res["coef"]["z"], "beta_x_gap": res["coef"]["z_x_gap"], "t_x_gap": res["t"]["z_x_gap"], "n": res["n"]}
        for name, m in (("low", t.gap <= q[0]), ("normal", (t.gap > q[0]) & (t.gap <= q[1])), ("high", t.gap > q[1])):
            b = stats.ols(y[m], z[m], names=["z"])
            row[f"beta_{name}"], row[f"t_{name}"] = b["coef"]["z"], b["t"]["z"]
        rows.append(row)
    return pd.DataFrame(rows)


def drift(events: dict, expectation: str = "model") -> pd.DataFrame:
    """Return the day before and over the five days after the release, on the release-day surprise."""
    rows = []
    for stock, t in events.items():
        fut = _code(OWN_FUTURE[stock])
        z = t[f"z_{expectation}"]
        row = {"stock": stock, "future": FUTURES[OWN_FUTURE[stock]]}
        for col in ("pre", "r0", "post"):
            res = stats.ols(100 * t[f"{col}_{fut}"], z, names=["z"])
            row[f"beta_{col}"], row[f"t_{col}"] = res["coef"]["z"], res["t"]["z"]
        rows.append(row)
    return pd.DataFrame(rows)


def calendar_days(start: str, end: str, report: str) -> pd.DataFrame:
    weeks = pd.date_range(pd.Timestamp(start) - pd.Timedelta(days=14), end, freq="W-FRI")
    cal = calendar.releases(weeks, report)
    return cal[(cal.release >= pd.Timestamp(start)) & (cal.release <= pd.Timestamp(end))]


def day_effects(returns: pd.DataFrame, futures, report: str, start: str, end: str, periods: dict | None = None) -> pd.DataFrame:
    """Mean return and variance on release days vs all other days (weeks with a moved report dropped from both)."""
    cal = calendar_days(start, end, report)
    rel = pd.DatetimeIndex(cal.release[~cal.shifted])
    moved = pd.DatetimeIndex(cal.release[cal.shifted])
    periods = periods or {"all": (start, end)}
    rows = []
    for fut in futures:
        r = returns[fut].dropna().loc[start:end]
        week_moved = r.index.to_period("W-FRI").isin(pd.DatetimeIndex(moved).to_period("W-FRI"))
        r = r[~week_moved]
        for name, (a, b) in periods.items():
            x = r.loc[a:b]
            d = x.index.isin(rel).astype(float)
            res = stats.ols(100 * x.to_numpy(), d, lags=None, names=["release"])
            on, off = x[d == 1], x[d == 0]
            rows.append(
                {
                    "future": FUTURES[fut],
                    "report": report,
                    "period": name,
                    "days_release": len(on),
                    "mean_release": 100 * on.mean(),
                    "mean_other": 100 * off.mean(),
                    "diff_t": res["t"]["release"],
                    "share_of_return": on.sum() / x.sum() if x.sum() != 0 else np.nan,
                    "share_of_days": len(on) / len(x),
                    "variance_ratio": (on**2).mean() / (off**2).mean(),
                    "share_of_variance": (on**2).sum() / (x**2).sum(),
                }
            )
    return pd.DataFrame(rows)


def weekday_profile(returns: pd.DataFrame, fut: str, start: str, end: str) -> pd.DataFrame:
    r = returns[fut].dropna().loc[start:end]
    g = r.groupby(r.index.weekday)
    out = pd.DataFrame({"mean": 100 * g.mean(), "t": g.apply(lambda x: stats.mean_test(x.to_numpy(), lags=0)[1]), "n": g.size()})
    out.index = ["Mon", "Tue", "Wed", "Thu", "Fri"][: len(out)]
    return out


def release_strategy(returns: pd.DataFrame, fut: str, report: str, start: str, end: str, cost_bp: float = 2.0, periods: dict | None = None, direction: float = -1.0) -> pd.DataFrame:
    """Hold the future only over release days (in at the previous settlement, out at the release-day settlement).

    ``direction`` -1 is short, the sign of the release-day return documented by Prokopczuk, Wese Simen and Wichmann.
    """
    cal = calendar_days(start, end, report)
    rel = pd.DatetimeIndex(cal.release[~cal.shifted])
    r = np.expm1(returns[fut].dropna().loc[start:end])
    on = r.index.isin(rel)
    strat = pd.Series(np.where(on, direction * r - 2e-4 * cost_bp, 0.0), index=r.index)
    periods = periods or {"all": (start, end)}
    rows = []
    for name, (a, b) in periods.items():
        side = "short" if direction < 0 else "long"
        for label, x in ((f"{side} on release days only", strat.loc[a:b]), ("buy and hold", r.loc[a:b])):
            years = len(x) / 252
            mean, t, p = stats.mean_test(x.to_numpy(), lags=0)
            rows.append({"future": FUTURES[fut], "period": name, "strategy": label, "ann_return": float((1 + x).prod() ** (1 / years) - 1), "ann_vol": x.std() * np.sqrt(252), "sharpe": x.mean() / x.std() * np.sqrt(252), "t": t, "p": p})
    return pd.DataFrame(rows)
