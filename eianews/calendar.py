"""Release dates of the two weekly EIA reports.

* Weekly Petroleum Status Report: Wednesday 10:30 ET for the week ending the previous Friday.
* Weekly Natural Gas Storage Report: Thursday 10:30 ET for the week ending the previous Friday.

In weeks with a federal holiday on or before the usual release day the release moves (usually by one day). Those
weeks are flagged rather than guessed: the main analysis drops them, so a release-day return is never measured on
the wrong day. NYMEX settles at 14:30 ET, after the 10:30 release, so the settlement-to-settlement return of the
release day contains the news.
"""

from __future__ import annotations

import pandas as pd
from pandas.tseries.holiday import USFederalHolidayCalendar

LAG = {"petroleum": 5, "gas": 6}


def holidays(start="1990-01-01", end="2030-12-31") -> pd.DatetimeIndex:
    return USFederalHolidayCalendar().holidays(start=start, end=end)


def releases(weeks: pd.DatetimeIndex, report: str) -> pd.DataFrame:
    """Nominal release day of each week-ending date and whether a holiday may have moved it."""
    weeks = pd.DatetimeIndex(weeks)
    day = weeks + pd.Timedelta(days=LAG[report])
    monday = day - pd.to_timedelta(day.weekday, unit="D")
    hol = holidays(str(weeks.min().date()), str((weeks.max() + pd.Timedelta(days=14)).date()))
    shifted = [bool(((hol >= m) & (hol <= d)).any()) for m, d in zip(monday, day)]
    return pd.DataFrame({"release": day, "shifted": shifted}, index=weeks)


def release_days(weeks: pd.DatetimeIndex, report: str, include_shifted: bool = False) -> pd.DatetimeIndex:
    cal = releases(weeks, report)
    if not include_shifted:
        cal = cal[~cal.shifted]
    return pd.DatetimeIndex(cal.release)
