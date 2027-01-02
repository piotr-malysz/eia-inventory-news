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
| Release-day move per standard deviation of surprise: crude → WTI / gasoline → RBOB / distillate → ULSD | 0.43 % (t = -5.0) / 0.63 % / 0.45 % |
| Crude R² by expectation: no change / five-year average / model | 0.9 % / 1.4 % / 2.3 % |
| Drift in the five days after the release | none significant |
| Inventories relative to normal as a predictor at 1, 4 or 12 weeks, out of sample | none |
| Henry Hub on storage-report days, 2002-2026 | -0.37 % a day (t = -3.1), all of its negative return |
| Short gas on report days, Sharpe after costs: 2002-2019 / 2020-2026 | 0.62 / 0.19 (t = 0.5) |

A U.S. crude surprise moves Brent and European gasoil 79-85 % as much as WTI, and the distillate surprise moves gasoil
as much as ULSD, so hedges and spreads should be sized for it. The gas Thursday kept its sign after it was published
(Prokopczuk, Wese Simen and Wichmann 2021) but lost two thirds of its Sharpe ratio.

![Release-day reactions to inventory surprises](results/reactions.png)

*How much of the release-day move each surprise explains, and the reaction of each market to each petroleum surprise.*

![Henry Hub return on storage-report days](results/gas_release_days.png)

*Henry Hub futures: cumulative return on storage-report Thursdays against all other days.*

## How it was done

- **Nowcasts:** each week before the release, a walk-forward statistical model against the five-year average, scored
  by RMSE with Diebold-Mariano tests.
- **Event study:** settlement-to-settlement returns on release days (both reports come out at 10:30 ET, before the
  14:30 ET settlement), cross-market and state-dependent regressions, drift before and after; weeks in which the
  report moved (holidays, storms, system failures) are dropped.
- **Predictability:** the gas report-day pattern before and after its publication, and inventories relative to normal
  as an out-of-sample return predictor (Clark-West).

## More

- [DETAILS.md](DETAILS.md): how to install and run it, literature, data and release calendar, design, every result,
  what it means for a portfolio manager, limitations and the module map
- `results/summary.md`: all tables, with the CSV files next to it

## Data and licence

The weekly EIA series are public-domain U.S. government data, stored in `data/eia/` with SHA-256 checksums. Futures
prices come from Artur Sepp's [TrendFollowingSystems](https://github.com/ArturSepp/TrendFollowingSystems), downloaded
at run time from a pinned commit and not redistributed; their missing roll days are filled from the EIA's futures
settlements. There is no analyst consensus (surveys are proprietary), so the betas are lower bounds on the reaction to
true news. Code: MIT.

**The author [withdrew the futures file](https://github.com/ArturSepp/TrendFollowingSystems/blob/main/CHANGELOG.md) on 5
December 2026** and now asks for licensed data. The pinned commit could still be downloaded on 2 January 2027 but may
stop working; a copy with the same hash at `data/tf_system_data_prices.csv` is used instead
([details](DETAILS.md#data)).
