"""Run every analysis, write the tables, figures and ``results/summary.md``."""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

from . import events, nowcast, predict  # noqa: E402
from .data import FUTURES, LABELS, STOCKS  # noqa: E402

COLORS = {"zero": "#8a8a8a", "last": "#f47230", "five_year": "#257de0", "model": "#00b894", "crude": "#257de0", "gasoline": "#f47230", "distillate": "#00b894", "cushing": "#f2a600", "gas": "#ee7fac"}
EXP_LABELS = {"zero": "No change", "last": "Last week", "five_year": "Five-year average", "model": "Model"}


def _style(ax, title=None):
    ax.grid(True, color="#e6e6e6", linewidth=0.6)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    for side in ("left", "bottom"):
        ax.spines[side].set_color("#9c9c9c")
    ax.tick_params(colors="#555555", labelsize=8)
    if title:
        ax.set_title(title, fontsize=10, loc="left", color="#222222")


def _save(fig, path):
    fig.tight_layout()
    fig.savefig(path, dpi=140)
    plt.close(fig)


def fmt(df: pd.DataFrame, cols: dict, digits: dict | None = None) -> str:
    digits = digits or {}
    lines = ["| " + " | ".join(cols.values()) + " |", "|" + "|".join(["---"] + ["---:"] * (len(cols) - 1)) + "|"]
    for _, row in df.iterrows():
        cells = []
        for c in cols:
            v = row[c]
            if isinstance(v, str) or not np.isscalar(v) or isinstance(v, (pd.Timestamp,)) or hasattr(v, "isoformat"):
                cells.append(str(v))
            elif pd.isna(v):
                cells.append("")
            else:
                d = digits.get(c, 2)
                cells.append(f"{v:.1%}" if d == "%" else f"{v:.{d}f}")
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def event_paths(ev: dict, stock: str = "crude", fut: str = "CL1 Comdty", returns: pd.DataFrame | None = None, before: int = 3, after: int = 5) -> pd.DataFrame:
    """Average cumulative return (in ex-ante standard deviations) around releases, by surprise tercile."""
    t = ev[stock]
    r = returns[fut].dropna()
    sd = events.ex_ante_sd(r)
    z = (r / sd).to_numpy()
    pos = r.index.get_indexer(pd.DatetimeIndex(t.release))
    rows = []
    q = t.z_model.quantile([1 / 3, 2 / 3]).to_numpy()
    group = np.where(t.z_model <= q[0], "draw (bullish)", np.where(t.z_model > q[1], "build (bearish)", "in line"))
    for p, g in zip(pos, group):
        if p - before < 1 or p + after >= len(z):
            continue
        path = np.nancumsum(z[p - before : p + after + 1])
        rows.append(pd.Series(path, index=range(-before, after + 1), name=g))
    paths = pd.DataFrame(rows)
    return paths.groupby(level=0).mean().T


def run(eia: pd.DataFrame, returns: pd.DataFrame, out: Path, cost_bp: float = 2.0, end: str | None = None) -> dict:
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    end = end or str(returns.index[-1].date())
    tables = {}

    nc = {s: nowcast.walk_forward(eia, s, min_train=156 if s == "gas" else 260) for s in STOCKS}
    acc = nowcast.evaluate(nc)
    tables["nowcast_accuracy"] = acc

    ev = events.event_table(nc, returns, "2004-01-01", end)
    tables["reactions"] = events.reactions(ev)
    tables["joint_petroleum"] = pd.concat([events.joint_petroleum(ev, e).assign(expectation=e) for e in ("five_year", "model")])
    joint_c = events.joint_petroleum(ev, "model", stocks=("crude", "gasoline", "distillate", "cushing"))
    tables["joint_petroleum_cushing"] = joint_c
    tables["state_dependence"] = events.state_dependence(ev)
    tables["drift"] = events.drift(ev)

    gas_periods = {"2002-2019": ("2002-05-06", "2019-12-31"), "2020-2026": ("2020-01-01", end), "all": ("2002-05-06", end)}
    pet_periods = {"2004-2019": ("2004-01-01", "2019-12-31"), "2020-2026": ("2020-01-01", end), "all": ("2004-01-01", end)}
    tables["day_effects"] = pd.concat(
        [
            events.day_effects(returns, ["NG1 Comdty", "CL1 Comdty"], "gas", "2002-05-06", end, gas_periods),
            events.day_effects(returns, list(events.PETROLEUM_FUTURES) + ["NG1 Comdty"], "petroleum", "2004-01-01", end, pet_periods),
        ]
    )
    tables["weekday_ng"] = pd.concat(
        {
            "2002-2019": events.weekday_profile(returns, "NG1 Comdty", "2002-05-06", "2019-12-31"),
            "2020-2026": events.weekday_profile(returns, "NG1 Comdty", "2020-01-01", end),
        }
    ).reset_index(names=["period", "weekday"])
    tables["release_strategy"] = pd.concat([events.release_strategy(returns, "NG1 Comdty", "gas", "2002-05-06", end, c, gas_periods).assign(cost_bp=c) for c in (0.0, cost_bp, 5.0)])

    preds, timing = [], {}
    for h in (5, 20, 60):
        p, paths = predict.evaluate(eia, returns, h=h)
        preds.append(p.assign(horizon_days=h))
        timing[h] = paths
    tables["predictability"] = pd.concat(preds)

    for name, df in tables.items():
        df.to_csv(out / f"{name}.csv", index=False)

    figures(nc, ev, returns, tables, out)
    summary(tables, out)
    return tables


def figures(nc, ev, returns, tables, out: Path):
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.6))
    for ax, stock, unit in zip(axes, ("crude", "gas"), ("thousand barrels", "Bcf")):
        n = nc[stock].loc["2024-01-01":]
        ax.bar(n.index, n.actual, width=5, color="#c9c9c9", label="Reported change")
        ax.plot(n.index, n.five_year, color=COLORS["five_year"], linewidth=1.4, label="Five-year average")
        ax.plot(n.index, n.model, color=COLORS["model"], linewidth=1.4, label="Model nowcast")
        _style(ax, f"{LABELS[stock]}: weekly change in stocks ({unit})")
    axes[0].legend(frameon=False, fontsize=7)
    _save(fig, out / "nowcasts.png")

    rea = tables["reactions"]
    own = [("crude", "WTI"), ("gasoline", "RBOB"), ("distillate", "ULSD"), ("cushing", "WTI"), ("gas", "Henry Hub gas")]
    fig, axes = plt.subplots(1, 2, figsize=(11, 3.8))
    width = 0.2
    for i, e in enumerate(nowcast.EXPECTATIONS):
        vals = [rea[(rea.stock == s) & (rea.future == f) & (rea.expectation == e)].r2.iloc[0] * 100 for s, f in own]
        axes[0].bar(np.arange(len(own)) + (i - 1.5) * width, vals, width=width * 0.9, color=COLORS[e], label=EXP_LABELS[e])
    axes[0].set_xticks(range(len(own)), [f"{LABELS[s]}\n→ {f}" for s, f in own], fontsize=7)
    axes[0].set_ylabel("R² of release-day return (%)", fontsize=8)
    axes[0].legend(frameon=False, fontsize=7)
    _style(axes[0], "How much of the release-day move each surprise explains")
    j = tables["joint_petroleum"]
    j = j[j.expectation == "model"]
    for i, s in enumerate(("crude", "gasoline", "distillate")):
        axes[1].bar(np.arange(len(j)) + (i - 1) * 0.27, j[f"beta_{s}"], width=0.25, color=COLORS[s], label=LABELS[s])
        axes[1].errorbar(np.arange(len(j)) + (i - 1) * 0.27, j[f"beta_{s}"], yerr=1.96 * np.abs(j[f"beta_{s}"] / j[f"t_{s}"]), fmt="none", ecolor="#555555", linewidth=0.8)
    axes[1].axhline(0, color="#9c9c9c", linewidth=0.8)
    axes[1].set_xticks(range(len(j)), list(j.future), fontsize=8)
    axes[1].set_ylabel("% return per 1 sd surprise", fontsize=8)
    axes[1].legend(frameon=False, fontsize=7)
    _style(axes[1], "Release-day reaction to each petroleum surprise (95% CI)")
    _save(fig, out / "reactions.png")

    paths = event_paths(ev, "crude", "CL1 Comdty", returns)
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    for g, c in (("draw (bullish)", "#00b894"), ("in line", "#8a8a8a"), ("build (bearish)", "#ee7fac")):
        ax.plot(paths.index, paths[g], color=c, linewidth=1.8, marker="o", markersize=4, label=g)
    ax.axvline(0, color="#9c9c9c", linewidth=0.8)
    ax.set_xlabel("trading days relative to the petroleum release", fontsize=8)
    ax.set_ylabel("cumulative WTI return (ex-ante sd)", fontsize=8)
    ax.legend(frameon=False, fontsize=7)
    _style(ax, "WTI around releases, by crude surprise tercile (model)")
    _save(fig, out / "event_paths.png")

    cal = events.calendar_days("2002-05-06", str(returns.index[-1].date()), "gas")
    rel = pd.DatetimeIndex(cal.release[~cal.shifted])
    moved = pd.DatetimeIndex(cal.release[cal.shifted]).to_period("W-FRI")
    r = returns["NG1 Comdty"].dropna().loc["2002-05-06":]
    r = r[~r.index.to_period("W-FRI").isin(moved)]
    on = r.index.isin(rel)
    fig, ax = plt.subplots(figsize=(11, 3.6))
    ax.plot(r.index, np.where(on, r, 0).cumsum(), color="#ee7fac", linewidth=1.6, label="storage release days (Thursday)")
    ax.plot(r.index, np.where(~on, r, 0).cumsum(), color="#257de0", linewidth=1.6, label="all other days")
    ax.axvline(pd.Timestamp("2020-01-01"), color="#9c9c9c", linewidth=0.8, linestyle="--")
    ax.set_ylabel("cumulative log return", fontsize=8)
    ax.legend(frameon=False, fontsize=8)
    _style(ax, "Henry Hub front-month futures: where the return is earned (holiday weeks dropped)")
    _save(fig, out / "gas_release_days.png")


def summary(tables: dict, out: Path):
    parts = ["# Results", ""]
    acc = tables["nowcast_accuracy"]
    parts += ["## Nowcast accuracy", "", fmt(acc, {"stock": "Stock", "expectation": "Expectation", "weeks": "weeks", "from": "from", "rmse": "RMSE", "rmse_rel": "RMSE vs 5y", "dm_t": "DM t", "sign_hit": "sign hit"}, {"weeks": 0, "rmse": 0, "rmse_rel": 3, "sign_hit": "%"}), ""]
    rea = tables["reactions"]
    parts += ["## Release-day reaction (% per 1 sd surprise)", "", fmt(rea, {"stock": "Stock", "future": "Future", "expectation": "Expectation", "beta": "beta", "t": "t", "r2": "R²", "n": "n"}, {"r2": "%", "n": 0}), ""]
    for name in ("joint_petroleum", "joint_petroleum_cushing"):
        j = tables[name]
        cols = {"future": "Future"} | ({"expectation": "Expectation"} if "expectation" in j else {})
        for s in ("crude", "gasoline", "distillate", "cushing"):
            if f"beta_{s}" in j:
                cols[f"beta_{s}"] = f"{s} beta"
                cols[f"t_{s}"] = "t"
        cols |= {"r2": "R²", "n": "n"}
        parts += [f"## {name}", "", fmt(j, cols, {"r2": "%", "n": 0}), ""]
    parts += ["## State dependence (returns in ex-ante sd)", "", fmt(tables["state_dependence"], {"stock": "Stock", "future": "Future", "beta": "beta", "beta_x_gap": "beta x gap", "t_x_gap": "t", "beta_low": "low stocks", "t_low": "t", "beta_normal": "normal", "t_normal": "t", "beta_high": "high stocks", "t_high": "t", "n": "n"}, {"n": 0}), ""]
    parts += ["## Before and after the release", "", fmt(tables["drift"], {"stock": "Stock", "future": "Future", "beta_pre": "day -1", "t_pre": "t", "beta_r0": "day 0", "t_r0": "t", "beta_post": "days +1..+5", "t_post": "t"}), ""]
    parts += ["## Release days vs other days", "", fmt(tables["day_effects"], {"future": "Future", "report": "Report", "period": "Period", "days_release": "release days", "mean_release": "mean % (release)", "mean_other": "mean % (other)", "diff_t": "t (diff)", "share_of_variance": "share of variance", "variance_ratio": "variance ratio"}, {"days_release": 0, "mean_release": 3, "mean_other": 3, "share_of_variance": "%"}), ""]
    parts += ["## Natural gas by weekday", "", fmt(tables["weekday_ng"], {"period": "Period", "weekday": "Day", "mean": "mean %", "t": "t", "n": "n"}, {"mean": 3, "n": 0}), ""]
    parts += ["## Release-day strategy, natural gas", "", fmt(tables["release_strategy"], {"period": "Period", "strategy": "Strategy", "cost_bp": "cost bp/side", "ann_return": "ann. return", "ann_vol": "ann. vol", "sharpe": "Sharpe", "t": "t"}, {"ann_return": "%", "ann_vol": "%", "cost_bp": 0}), ""]
    parts += ["## Do relative inventories predict returns?", "", fmt(tables["predictability"], {"stock": "Stock", "target": "Future", "horizon_days": "horizon (days)", "slope_full": "slope (full)", "t_full": "t", "oos_from": "OOS from", "r2_oos_vs_mean": "R² OOS", "cw_t": "CW t", "cw_p": "CW p", "sharpe_timing": "SR timing", "sharpe_long": "SR long", "t_timing_vs_long": "t (timing - long)"}, {"horizon_days": 0, "slope_full": 3, "r2_oos_vs_mean": "%", "cw_p": 3}), ""]
    (out / "summary.md").write_text("\n".join(parts))


__all__ = ["run", "FUTURES"]
