# eia-inventory-news: details

The short version is in [README.md](README.md). This file holds the full write-up.

Contents: [What the literature says, and what is left open](#what-the-literature-says-and-what-is-left-open) · [Data](#data) · [Design](#design) · [Results](#results) · [What this means for a portfolio manager](#what-this-means-for-a-portfolio-manager) · [Limitations](#limitations) · [Corrections](#corrections) · [Usage](#usage) · [References](#references)

Every Wednesday the U.S. Energy Information Administration (EIA) publishes U.S. stocks of crude oil, gasoline and
distillate. Every Thursday it publishes natural gas in storage. Both reports are the most watched scheduled news in
energy markets. This project asks four questions a portfolio manager on an energy desk would ask:

1. **Can the weekly number be forecast?** Every week, before the release, a public statistical nowcast is compared
   with the five-year average that every report quotes. The comparison is walk-forward, 1995-2026.
2. **How do prices react to the surprise?** WTI, Brent, RBOB, ULSD, gasoil and Henry Hub gas on release days,
   2004-2026: the reaction to each surprise, the cross-market effects, the dependence on how full storage is, and
   what happens before and after the release.
3. **Is any part of the price move predictable?** Natural gas futures earn their (negative) return on Thursdays,
   the storage-report days (Prokopczuk, Wese Simen and Wichmann 2021). Does that pattern survive after its
   publication?
4. **Do inventories relative to normal predict returns over the next weeks?** The theory of storage says they should.
   This is tested out of sample.

**Answer in one paragraph.**
- **The news moves prices, the same day.** A model nowcast beats the five-year average for every stock (RMSE 2-21%
  lower). One standard deviation of crude surprise moves WTI by 0.43% on the release day (t = -5.0). Gasoline moves
  RBOB by 0.63% and distillate moves ULSD by 0.45%. The crude surprise moves Brent and European gasoil 79-85% as much
  as WTI, and the distillate surprise moves gasoil as much as ULSD.
- **The better the expectation, the more of the move it explains.** For crude the R² rises from 0.9% (no change) to
  1.4% (five-year average) to 2.3% (model). That is the measurement-error point of Halova, Kurov and Kucher (2014).
  Even so, more than 90% of the release-day move is not explained, because traders hold better expectations
  (analyst surveys, the API report the evening before).
- **Nothing is left to trade afterwards.** There is no significant drift in the five days after the release.
  Inventory levels relative to the five-year average do not predict returns out of sample at one, four or twelve
  weeks.
- **One pattern remains.** Henry Hub futures lose 0.37% per storage-report day (t = -3.1, 2002-2026), which is all of
  their negative return. Shorting gas only on report days earned a Sharpe ratio of 0.62 after costs in 2002-2019. In
  2020-2026, after the pattern was published, it is the same sign but much weaker (Sharpe 0.19, t = 0.5).

## What the literature says, and what is left open

- **Prices react to inventory surprises.** Linn and Zhu (2004) show that natural gas futures volatility jumps when
  the storage report is released. Gay, Simkins and Turac (2009) show that the market forms its expectation from
  analyst forecasts rather than from statistical models. Halova, Kurov and Kucher (2014) show that earlier estimates
  of the price effect are biased by measurement error in the expectation, so that prices react more strongly to
  unexpected inventory changes than measured before. Bu (2014) finds that crude returns react to inventory
  information shocks on the release day, not to the inventory change itself. Miao, Ramchander, Wang and Yang (2018)
  document a strong announcement-day effect in crude futures and options.
- **Analysts and informed trading.** Ederington, Lin, Linn and Yang (2019) find that analyst storage forecasts add
  information beyond seasonal patterns and past flows, and that the market incorporates them before the release.
  They also find that gas storage surprises partly reverse the following week. Rousse and Sévi (2019) report
  suspicious trading patterns in WTI on release days. Alturki and Kurov (2022) use sequential inventory announcements to show
  inefficiency in crude futures. Wen, Indriawan, Lien and Xu (2023) find intraday momentum on EIA days.
- **The gas announcement-day puzzle.** Prokopczuk, Wese Simen and Wichmann (2021) show that more than half of the
  annual return of natural gas futures is earned on storage-report days. The surprise does not explain the
  difference, and a simple trading strategy earns substantial returns after costs.
- **Inventories and expected returns.** Gorton, Hayashi and Rouwenhorst (2013) show that risk premia of commodity
  futures vary with inventories, as the theory of storage predicts. Ye, Zyren and Shore (2005) forecast monthly WTI
  prices with relative inventories. Alquist and Kilian (2010) find that futures prices are hard to beat as
  forecasts of the spot price.

What is left open:
- **Surprise without a survey.** Analyst surveys (Bloomberg, Reuters) are proprietary. Measuring the surprise
  against a public nowcast instead shows how far a statistical model gets toward the market's expectation.
- **Cross-market effects on one dataset.** The reactions of the whole oil complex, including European gasoil and
  Brent, are estimated on the same releases.
- **Persistence after publication.** The gas puzzle is followed beyond the end of its original sample.
- **Out-of-sample timing.** Inventory-based timing is tested with Clark-West tests and a trading rule, rather than
  only with in-sample regressions.

## Data

**Inventories.** The weekly EIA series below are public-domain U.S. government data. They are stored in
`data/eia/` as the EIA API v2 export: one row per week ending on a Friday, with SHA-256 checksums checked at load.
The export was obtained from a public GitHub repository that stores raw EIA API output
(`junpyolee2003/CME-Financial-Market-Analysis`, commit `669ad77`). Its values were spot-checked against the EIA's
published reports: commercial crude of 440.4 mb for 25 April 2025 (WPSR table 4) and 3,298 Bcf of gas for
11 September 2026.

| Series | EIA id | From |
|---|---|---|
| Commercial crude stocks (ex SPR) | PET.WCESTUS1.W | 1982 |
| Total gasoline stocks | PET.WGTSTUS1.W | 1990 |
| Distillate stocks | PET.WDISTUS1.W | 1982 |
| Cushing crude stocks | PET.W_EPC0_SAX_YCUOK_MBBL.W | 2004 |
| Refinery utilization, crude production | PET.WPULEUS3.W, PET.WCRFPUS2.W | 1990, 1983 |
| Lower 48 working gas in storage | NG.NW2_EPG0_SWO_R48_BCF.W | 2010 |

**Prices.** Daily first-generic futures settlements (back-adjusted) for WTI, Brent, RBOB, ULSD (heating oil),
ICE gasoil and Henry Hub gas. They come from Artur Sepp's
[TrendFollowingSystems](https://github.com/ArturSepp/TrendFollowingSystems) repository, downloaded at run time from
a pinned commit with a SHA-256 check (not redistributed), and run to 10 July 2026.

**The file was withdrawn.** On 5 December 2026 version 2.0.0 of TrendFollowingSystems [removed its historical market
data](https://github.com/ArturSepp/TrendFollowingSystems/blob/main/CHANGELOG.md) and asks users to bring their own
licensed files. The pinned commit is no longer on any branch or tag of that repository. It could still be downloaded on
2 January 2027, but that can end at any time. The code looks for `data/tf_system_data_prices.csv` first and uses it if
its SHA-256 hash is `454c0292dea4d817526042ff10db9e7b35b6c5c1ebb210f97ca97a449a739ace`. The EIA's own data are in
`data/eia/`, and the tests need no price file. The file is not in this repository and is not passed on.

**Roll days.** On the first session after a contract expires the file repeats the last price for WTI, RBOB and ULSD, so
the return of that day is missing. Without it, 76 crude, 25 gasoline and 28 distillate releases since 2004 would fall
out of the regressions. The return is computed from the EIA's daily futures settlements: contract 1 on the day over
contract 2 on the session before, which are the same contract. `data/eia/roll_returns.csv` lists the two settlements
behind each of the 1,220 filled days (339 of them, mostly before 1994, are other days on which the file repeats a
price). They come from `fill_missing` in [refining-margins](https://github.com/piotr-malysz/refining-margins), which
checks them against the file and describes the gap. The EIA stopped publishing futures prices in April 2024, so later
roll days stay missing, among them nine crude releases.

**Release calendar.**
- Petroleum: Wednesday for the week ending the previous Friday. Gas: Thursday.
- Both reports come out at 10:30 ET, before the 14:30 ET NYMEX settlement, so the release-day settlement-to-settlement
  return contains the news.
- Weeks with a federal holiday on or before the release day are dropped. So are ten reports that moved for another
  reason: snow, Hurricane Sandy, days of mourning, closed offices, or trouble with the EIA's computers. `calendar.py`
  lists them with the day on which they came out. Together that is 14% of petroleum weeks and 18% of gas weeks.
- Two petroleum reports and one gas report came out on the usual day together with the late one of the week before.
  The expectation would have needed a number that was not out yet, so these weeks are left out of the nowcast scores
  and of the regressions on the surprise.
- The test of predictability keeps all weeks. Where the new number may not have been out on the usual day, it uses the
  one of the week before.

## Design

### Nowcasts

The target is the weekly change in each stock. All four expectations use only data published before the release.

| Expectation | Definition |
|---|---|
| No change | zero |
| Last week | last week's change |
| Five-year average | the average change in the same calendar week of the previous five years (the reference in every EIA report) |
| Model | OLS on the five-year average, the last two changes, last week's stock relative to its five-year average, two annual Fourier terms and, for petroleum, last week's refinery utilization and its change. Re-estimated every 52 weeks on the previous 520 weeks (156 minimum for gas, whose series starts in 2010), always out of sample |

### Event study

A surprise is the reported change minus an expectation, divided by its standard deviation. The release-day return
(in %) is regressed on it with heteroskedasticity-robust errors. The analysis covers:

- every stock on every future, under each of the four expectations;
- a joint regression of the three petroleum surprises of the same report;
- state dependence: interaction with last week's stock relative to its five-year average, with returns measured in
  ex-ante standard deviations so that volatile periods do not drive it;
- the day before and the five days after the release.

### Release days

- **Return.** The mean return on release days against all other days, with a Newey-West t-statistic for the
  difference.
- **Volatility.** The share of variance that falls on release days.
- **Weekday profile.** The mean return by weekday.
- **Gas trading rule.** Short Henry Hub gas from the Wednesday settlement to the Thursday settlement in report weeks,
  flat otherwise, with costs of 0, 2 and 5 bp per side.
- **Sample split.** 2002-2019 against 2020-2026. The 2020 cut is roughly when the puzzle paper was posted (SSRN, May
  2020).

### Predictability

- **Predictor and target.** At each release settlement the predictor is the last stock published, as a % deviation
  from its five-year average. In a holiday week, or when the report was late, that is the stock of the week before.
  The target is the log return of the matching future over the next 5, 20 or 60 trading days.
- **Matching futures.** Crude → WTI, gasoline → RBOB, distillate → ULSD, gas → Henry Hub, and Cushing → the
  WTI-Brent spread.
- **Out-of-sample forecasts.** Expanding-window OLS using only targets whose last session is over by the day of the
  forecast. Accuracy is the R² against the historical mean, with the Clark-West (2007) test.
- **Trading rule.** Long or short by the sign of the forecast, held from one release day to the next, with a cost of
  3 bp per side. WTI against Brent is traded with the same amount in both.

## Results

### 1. A public nowcast beats the five-year average, but not the market

![Nowcasts](results/nowcasts.png)

| Stock | Weeks (from) | RMSE, five-year average | RMSE, model | Model vs five-year | DM t | Sign hit, model |
|---|---|---:|---:|---:|---:|---:|
| Crude (mb) | 1,608 (1995) | 4.48 | 4.17 | -6.9% | 4.7 | 64.7% |
| Gasoline (mb) | 1,391 (2000) | 2.44 | 2.33 | -4.5% | 3.4 | 67.8% |
| Distillate (mb) | 1,608 (1995) | 2.13 | 2.07 | -2.5% | 1.6 | 70.3% |
| Cushing (mb) | 647 (2014) | 1.51 | 1.20 | -20.9% | 4.6 | 65.5% |
| Natural gas (Bcf) | 453 (2018) | 44.6 | 41.3 | -7.4% | 2.4 | 94.3% |

- **Last week's change is a poor forecast.** It is worse than assuming no change for crude, gasoline and
  distillate.
- **The five-year average is no better than zero for crude.** For crude, the seasonal pattern is weak.
- **Gas is the opposite.** Gas changes are almost entirely seasonal and weather-driven: the model gets the sign right
  94% of the time, but its error of 41 Bcf is far from what professional forecasters achieve. They see the weather
  forecasts this project does not use.

### 2. Prices react to the surprise on the release day, across the whole oil complex

![Reactions](results/reactions.png)

**Each surprise on its own future**, % return per one standard deviation of model surprise, 2004-2026:

| Surprise → future | Return per 1 sd | t | R² (no change) | R² (five-year) | R² (model) | Releases |
|---|---:|---:|---:|---:|---:|---:|
| Crude → WTI | -0.43% | -5.0 | 0.9% | 1.4% | 2.3% | 989 |
| Gasoline → RBOB | -0.63% | -6.5 | 3.2% | 5.6% | 5.2% | 909 |
| Distillate → ULSD | -0.45% | -4.8 | 2.2% | 2.8% | 3.2% | 993 |
| Cushing → WTI | -0.05% | -0.4 | 0.5% | 0.8% | 0.0% | 533 |
| Gas → Henry Hub | -0.25% | -1.2 | 0.0% | 0.2% | 0.4% | 358 |

**All three petroleum surprises together**, model expectation (`results/joint_petroleum.csv`):

| Future | Crude | t | Gasoline | t | Distillate | t | R² |
|---|---:|---:|---:|---:|---:|---:|---:|
| WTI | -0.43 | -4.9 | -0.12 | -1.1 | 0.11 | 0.7 | 2.6% |
| Brent | -0.34 | -4.3 | -0.16 | -1.8 | -0.08 | -0.8 | 2.6% |
| RBOB | -0.19 | -2.0 | -0.66 | -6.6 | 0.11 | 0.7 | 5.9% |
| ULSD | -0.25 | -3.0 | -0.10 | -1.0 | -0.42 | -4.0 | 4.3% |
| Gasoil | -0.37 | -5.4 | -0.09 | -1.1 | -0.42 | -4.9 | 6.9% |

- **Each product reacts to its own stocks.**
- **Crude stocks move everything.** Brent and ICE gasoil react to U.S. crude 79-85% as much as WTI does.
- **U.S. distillate stocks move European diesel (gasoil) as much as ULSD.**
- **Cushing stocks add nothing once total crude is known.** The Cushing coefficient in WTI is 0.03 (t = 0.2) in
  `results/joint_petroleum_cushing.csv`.
- **The better the expectation, the larger the explained share.** For crude and distillate the model gives the
  highest R². For gasoline the five-year average and the model are close.
- **Gas is the exception.** The model surprise barely moves Henry Hub on the day (t = -1.2), but it is correlated
  with the return of the *previous* day (-0.51% per sd, t = -2.4). The market already knew most of what our model
  calls a surprise: it was in the weather.

![Event paths](results/event_paths.png)

**Before and after.** The release-day reaction does not continue:

- the five-day return after the release is not related to the surprise (crude t = -1.1, gasoline t = -0.6,
  distillate t = -0.3);
- nor is the day before for these three, though crude comes close (t = -1.8). For Cushing stocks it is (t = -2.1).

The figure averages WTI returns, in ex-ante standard deviations, by tercile of the crude surprise. The move happens
on day 0.

**Does the reaction depend on how full storage is?** For crude it does, but opposite to the simple intuition:

| Crude stocks vs five-year average | Low third | Middle third | High third |
|---|---:|---:|---:|
| WTI per 1 sd surprise (in ex-ante sd) | -0.09 (t = -1.6) | -0.32 (t = -4.9) | -0.24 (t = -4.1) |

The interaction term has t = -2.6. When U.S. crude stocks are low, a U.S. build matters less for WTI. One reading,
not tested here, is that prices are then driven more by global balances than by U.S. stocks. Gasoline and
distillate show no state dependence (t = 0.2 and 0.6).

**Release-day volatility.** In daily data, release days carry only a little more than their share of variance:

- in 2004-2019, 25% of WTI variance fell on the 20.3% of days with a release (variance ratio 1.31);
- in 2020-2026 the ratio was 0.92 for WTI, but 1.40 for ULSD and 1.20 for RBOB;
- for Henry Hub on gas-report days the ratio is 1.22.

### 3. The natural gas Thursday

![Gas release days](results/gas_release_days.png)

| Period | Mean return, report days | Mean return, other days | t (difference) | Report days |
|---|---:|---:|---:|---:|
| 2002-2019 | -0.41% | -0.01% | -3.1 | 761 |
| 2020-2026 | -0.29% | +0.03% | -1.1 | 276 |
| 2002-2026 | -0.37% | 0.00% | -3.1 | 1,037 |

Over 2002-2026 the whole cumulative return of front-month Henry Hub futures comes from report days. The front month
loses on average through the roll in contango, and the other four days of the week add up to nothing. Thursday is the
only weekday with a significant mean (-0.42%, t = -3.7 in 2002-2019). With daily data the release cannot be
separated from a Thursday effect. Prokopczuk et al. do that intraday and find half of the return before 10:30.

**Short gas on report days only**, from the Wednesday settlement to the Thursday settlement:

| Period | Cost per side | Annual return | Volatility | Sharpe | t |
|---|---:|---:|---:|---:|---:|
| 2002-2019 | 0 bp | 13.7% | 21.7% | 0.70 | 2.9 |
| 2002-2019 | 2 bp | 11.8% | 21.7% | 0.62 | 2.6 |
| 2020-2026 | 0 bp | 2.2% | 31.2% | 0.25 | 0.6 |
| 2020-2026 | 2 bp | 0.4% | 31.2% | 0.19 | 0.5 |
| Buy and hold, 2002-2026 | 0 bp | -21.2% | 56.1% | -0.15 | -0.7 |

After publication the report-day mean is still negative, though smaller (-0.29%). Gas volatility rose so much
that the strategy's Sharpe ratio fell by two thirds and is no longer significant. It is the only predictable
component of energy prices found here, and it is a weak one now.

### 4. Inventories relative to normal do not time the market

Out-of-sample R² against the historical mean, Clark-West p-value, and the Sharpe ratio of a weekly long/short rule
against buy and hold (`results/predictability.csv`):

| Stock → future | R² OOS, 4 weeks | CW p | R² OOS, 12 weeks | CW p | SR timing | SR long |
|---|---:|---:|---:|---:|---:|---:|
| Crude → WTI | -1.4% | 0.97 | -2.5% | 0.91 | -0.08 | 0.35 |
| Gasoline → RBOB | -0.5% | 0.03 | -4.9% | 0.38 | 0.80 | 0.55 |
| Distillate → ULSD | -0.6% | 0.66 | -1.5% | 0.47 | 0.38 | 0.44 |
| Cushing → WTI-Brent | -0.9% | 0.98 | -3.5% | 0.94 | -0.01 | -0.02 |
| Gas → Henry Hub | -1.1% | 0.95 | -3.4% | 0.98 | -0.14 | 0.09 |

The theory of storage predicts a negative slope: low stocks, high premium. Over the full sample the slopes are close
to zero, except for gasoline, where it is positive. The one significant Clark-West result (gasoline, 4 weeks)
has the wrong sign and disappears at 12 weeks. No timing rule beats holding the future by a margin that matters: only
the gasoline rule has a clearly higher Sharpe ratio (0.80 against 0.55), and the difference in return has t = 0.6.
Weekly stocks relative to their five-year average are known to everyone at the moment they are published, and the
futures price absorbs them. This is in line with Alquist and Kilian (2010).

## What this means for a portfolio manager

1. **The edge in inventory news is in the expectation, not in the reaction.**
   - Prices move about 0.4-0.6% per standard deviation of surprise and are done by the close.
   - Measured against the five-year average, almost all of the move is unexplained.
   - A desk that forecasts the weekly number better than the consensus (refinery runs, imports, tanker tracking,
     weather) earns the reaction. A desk that waits for the number does not.
2. **Cross-market exposure is large.** A U.S. crude surprise is a Brent and gasoil event, and U.S. distillate stocks
   are a gasoil event. Hedges and spread trades should be sized for it.
3. **Do not use the inventory level as a timing signal.** It is public and priced.
4. **The gas Thursday is worth monitoring, not betting the book on.** It has the same sign after publication and a
   third of the Sharpe ratio, so it is better used as a filter on long gas exposure into the report than as a
   stand-alone strategy.

## Limitations

- **No analyst consensus.** Surveys are proprietary, so every surprise here is measured against a public
  statistical nowcast. Measurement error attenuates the betas (Halova et al. 2014); they are lower bounds on the
  reaction to true news.
- **Daily settlement data.** The Wednesday return also contains the API report, published Tuesday after the
  settlement. Intraday data would separate the two.
- **Latest data vintage.** The EIA data are the latest revised values, not the first release. The weekly
  petroleum data are rarely revised. Gas storage is occasionally reclassified.
- **Short gas history and no weather.** The gas storage series used here starts in 2010, and weather data are not
  used. That is why the gas nowcast is far from the market's expectation.
- **Calendar.** The list of reports that moved without a holiday comes from the EIA's schedules and notices and from
  the press. It may not be complete, above all for the early years.
- **Back-adjusted futures.** The prices are back-adjusted first-generic futures. The gas strategy assumes trading at
  the settlement and ignores margin financing.
- **Roll days after April 2024.** WTI, RBOB and ULSD have no return on them, because the EIA no longer publishes the
  settlements that would fill the gap.

## Corrections

**29 December 2026.** Two mistakes in the use of dates.
- Reports that moved without a holiday were treated as if they had come out on the usual day. The petroleum report due
  on 24 December 2025, for example, came out on the 29th. These weeks are now flagged (see [Data](#data)).
- The weekly timing rule earned five sessions after every decision, although the next decision often came after four.
  Some sessions around holidays were counted twice and some not at all. A position is now held until the next decision,
  and so is the future it is compared with.

No conclusion changed. The Sharpe ratios of the timing rules and of holding the futures moved most:

| Result | Before | Now |
|---|---:|---:|
| Crude surprise → WTI: % per 1 sd / t / releases | -0.44 / -5.0 / 996 | -0.43 / -5.0 / 989 |
| Short gas on report days after costs, 2020-2026: Sharpe | 0.21 | 0.19 |
| RBOB, 4 weeks: Sharpe of timing / of holding | 0.82 / 0.64 | 0.80 / 0.55 |
| ULSD, 4 weeks: Sharpe of timing / of holding | 0.45 / 0.56 | 0.38 / 0.44 |
| Henry Hub, 4 weeks: Sharpe of timing / of holding | -0.32 / 0.23 | -0.14 / 0.09 |

**26 December 2026.** Two dates in the test of predictability were wrong. In holiday weeks it used a stock on the
usual release day although the report came out later, and 220 of the 5,137 forecasts over 60 sessions had learned
from returns that were still running. Now a number or a return is used only once it is known. No conclusion changed:
the R² moved by at most 0.1 percentage points, and the Sharpe ratio of timing RBOB over 4 weeks went from 0.75 to
0.82. The nowcasts, the reactions and the gas results are not affected.

**25 December 2026.** The futures file has no return for WTI, RBOB and ULSD on the first session after a contract
expires, so the releases on those days were missing. They are now filled from the EIA's settlements (see
[Data](#data)). The nowcasts, the gas results and the conclusions do not change.

| Result | Before | Now |
|---|---:|---:|
| Crude surprise → WTI: % per 1 sd / t / releases | -0.41 / -4.7 / 920 | -0.44 / -5.0 / 996 |
| Gasoline surprise → RBOB | -0.58 / -6.0 / 890 | -0.62 / -6.4 / 915 |
| Distillate surprise → ULSD | -0.45 / -4.8 / 972 | -0.45 / -4.9 / 1000 |
| WTI the day before a crude release: t | -1.1 | -1.9 |
| Timing RBOB on gasoline stocks, 4 weeks: R² OOS / Sharpe | +0.7% / 0.27 | -0.4% / 0.75 |
| Timing WTI-Brent on Cushing stocks, 4 weeks: R² OOS / Sharpe | -0.1% / 0.20 | -0.9% / -0.04 |

The gasoline rule changes most. Almost two thirds of that change comes from three weeks in March 2020 in which its
position flipped, so its new Sharpe ratio is no more reliable than the old one.

## Usage

```bash
pip install -e .            # or pip install -r requirements-lock.txt for the tested versions
eianews download            # pinned futures prices (the EIA data are in data/eia/)
eianews run                 # everything below in a few seconds; tables in results/*.csv and results/summary.md
pytest
```

- `eianews run --cost-bp 5` changes the cost of the gas strategy.
- `--end 2019-12-31` stops the sample at a date.

Tested with Python 3.13, numpy 2.5, pandas 3.0, scipy 1.18 and matplotlib 3.11.

| Module | Contents |
|---|---|
| `data.py` | EIA files with checksums, futures returns and the fill of their missing roll days |
| `calendar.py` | release days and holiday weeks |
| `nowcast.py` | five-year averages, walk-forward model, accuracy |
| `events.py` | reactions, joint and state-dependent regressions, drift, release-day returns and volatility, gas strategy |
| `predict.py` | relative inventories and future returns, out of sample |
| `stats.py` | robust OLS, Diebold-Mariano, Clark-West |
| `report.py` | tables, figures, summary |

## References

- Alquist R., Kilian L. (2010), What do we learn from the price of crude oil futures?, Journal of Applied
  Econometrics 25(4), 539-573.
- Alquist R., Ellwanger R., Jin J. (2020), The effect of oil price shocks on asset markets: evidence from oil
  inventory news, Journal of Futures Markets 40(8), 1212-1230.
- Alturki S., Kurov A. (2022), Market inefficiencies surrounding energy announcements, Journal of Futures Markets
  42(1), 172-188.
- Bu H. (2014), Effect of inventory announcements on crude oil price volatility, Energy Economics 46, 485-494.
- Clark T., West K. (2007), Approximately normal tests for equal predictive accuracy in nested models, Journal of
  Econometrics 138(1), 291-311.
- Diebold F., Mariano R. (1995), Comparing predictive accuracy, Journal of Business and Economic Statistics 13(3).
- Ederington L. H., Lin F., Linn S. C., Yang L. (2019), EIA storage announcements, analyst storage forecasts, and
  energy prices, The Energy Journal 40(5), 121-142.
- Gay G. D., Simkins B. J., Turac M. (2009), Analyst forecasts and price discovery in futures markets: the case of
  natural gas storage, Journal of Futures Markets 29(5), 451-477.
- Gorton G. B., Hayashi F., Rouwenhorst K. G. (2013), The fundamentals of commodity futures returns, Review of
  Finance 17(1), 35-105.
- Halova M. W., Kurov A., Kucher O. (2014), Noisy inventory announcements and energy prices, Journal of Futures
  Markets 34(10), 911-933.
- Linn S. C., Zhu Z. (2004), Natural gas prices and the gas storage report: public news and volatility in energy
  futures markets, Journal of Futures Markets 24(3), 283-313.
- Miao H., Ramchander S., Wang T., Yang J. (2018), The impact of crude oil inventory announcements on prices:
  evidence from derivatives markets, Journal of Futures Markets.
- Prokopczuk M., Wese Simen C., Wichmann R. (2021), The natural gas announcement day puzzle, The Energy Journal
  42(2), 91-112.
- Rousse O., Sévi B. (2019), Informed trading in the WTI oil futures market, The Energy Journal 40(2), 139-160.
- Wen Z., Indriawan I., Lien D., Xu Y. (2023), Intraday return predictability in the crude oil market: the role of
  EIA inventory announcements, The Energy Journal 44(5).
- Ye M., Zyren J., Shore J. (2005), A monthly crude oil spot price forecasting model using relative inventories,
  International Journal of Forecasting 21(3), 491-501.
- Sepp A., TrendFollowingSystems (GitHub), source of the futures data.
- U.S. Energy Information Administration, Weekly Petroleum Status Report and Weekly Natural Gas Storage Report.
