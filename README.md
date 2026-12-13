# eia-inventory-news

What do the EIA's weekly inventory reports (crude, gasoline and distillate on Wednesday, natural gas on Thursday) say
about energy futures prices: can the number be forecast, how do prices react to the surprise, and is anything left to
trade?

**Answer: the news moves prices on the release day and nothing is left to trade afterwards, except a weakened gas
Thursday.** A public nowcast beats the five-year average every report quotes, but more than 90 % of the release-day
move stays unexplained, because traders hold better expectations. The edge is in forecasting the number, not in
reacting to it.

## Key results

Walk-forward nowcasts 1995-2026; release-day reactions of WTI, Brent, RBOB, ULSD, gasoil and Henry Hub, 2004-2026.

| Measure | Result |
|---|---|
| Nowcast RMSE against the five-year average | 2-21 % lower for every stock |
| Release-day move per standard deviation of surprise: crude → WTI / gasoline → RBOB / distillate → ULSD | 0.41 % (t = -4.7) / 0.58 % / 0.45 % |
| Crude R² by expectation: no change / five-year average / model | 1.0 % / 1.5 % / 2.1 % |
| Drift in the five days after the release | none significant |
| Inventories relative to normal as a predictor at 1, 4 or 12 weeks, out of sample | none |
| Henry Hub on storage-report days, 2002-2026 | -0.38 % a day (t = -3.2), all of its negative return |
| Short gas on report days, Sharpe after costs: 2002-2019 / 2020-2026 | 0.62 / 0.21 (t = 0.5) |

A U.S. crude surprise moves Brent and European gasoil almost as much as WTI, and the distillate surprise moves gasoil
as much as ULSD, so hedges and spreads should be sized for it. The gas Thursday kept its sign after it was published
(Prokopczuk, Wese Simen and Wichmann 2021) but lost two thirds of its Sharpe ratio.

## How it was done

- **Nowcasts:** each week before the release, a walk-forward statistical model against the five-year average, scored
  by RMSE with Diebold-Mariano tests.
- **Event study:** settlement-to-settlement returns on release days (both reports come out at 10:30 ET, before the
  14:30 ET settlement), cross-market and state-dependent regressions, drift before and after; holiday weeks dropped.
- **Predictability:** the gas report-day pattern before and after its publication, and inventories relative to normal
  as an out-of-sample return predictor (Clark-West).

## More

- [DETAILS.md](DETAILS.md): literature, data and release calendar, design, every result, what it means for a
  portfolio manager, limitations and the module map
- `results/summary.md`: all tables, with the CSV files next to it

## Quick start

```bash
pip install -e .            # or pip install -r requirements-lock.txt for the tested versions
eianews download            # pinned futures prices (the EIA data are in data/eia/)
eianews run                 # everything in a few seconds; tables in results/*.csv and results/summary.md
pytest
```

## Data and licence

The weekly EIA series are public-domain U.S. government data, stored in `data/eia/` with SHA-256 checksums. Futures
prices come from Artur Sepp's [TrendFollowingSystems](https://github.com/ArturSepp/TrendFollowingSystems), downloaded
at run time from a pinned commit and not redistributed. There is no analyst consensus (surveys are proprietary), so
the betas are lower bounds on the reaction to true news. Code: MIT.
