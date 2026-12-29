"""Release dates of the two weekly EIA reports.

* Weekly Petroleum Status Report: Wednesday 10:30 ET for the week ending the previous Friday.
* Weekly Natural Gas Storage Report: Thursday 10:30 ET for the week ending the previous Friday.

In weeks with a federal holiday on or before the usual release day the release moves (usually by one day). Those
weeks are flagged rather than guessed: the main analysis drops them, so a release-day return is never measured on
the wrong day. The reports in ``MOVED`` came out on another day for other reasons and are flagged too. NYMEX settles at
14:30 ET, after the 10:30 release, so the settlement-to-settlement return of the release day contains the news.
"""

from __future__ import annotations

import pandas as pd
from pandas.tseries.holiday import USFederalHolidayCalendar

LAG = {"petroleum": 5, "gas": 6}
# Reports that did not come out as the holidays tell: the end of their week and the day on which they did come out.
# Collected from EIA's schedules and notices and from the press. The list may not be complete, above all for early years.
MOVED = {
    "petroleum": {
        "2010-02-05": "2010-02-12",  # snow in Washington
        "2012-10-26": "2012-11-01",  # Hurricane Sandy
        "2018-11-30": "2018-12-06",  # day of mourning for George H. W. Bush
        "2022-06-17": "2022-06-29",  # failure of EIA's servers
        "2023-11-03": "2023-11-15",  # upgrade of EIA's systems
        "2025-12-19": "2025-12-29",  # federal offices closed on 24 and 26 December
    },
    "gas": {
        "2010-02-05": "2010-02-12",  # snow in Washington
        "2020-12-18": "2020-12-23",  # federal offices closed on 24 December: a day early
        "2023-11-03": "2023-11-16",  # upgrade of EIA's systems
        "2025-01-03": "2025-01-08",  # day of mourning for Jimmy Carter: a day early
    },
}
# Reports that came out on their usual day, but together with the late one of the week before.
DOUBLE = {"petroleum": ("2022-06-24", "2023-11-10"), "gas": ("2023-11-10",)}


def holidays(start="1990-01-01", end="2030-12-31") -> pd.DatetimeIndex:
    return USFederalHolidayCalendar().holidays(start=start, end=end)


def releases(weeks: pd.DatetimeIndex, report: str) -> pd.DataFrame:
    """Usual release day of each week-ending date, with three flags.

    ``shifted``: the report came out on another day, or may have because of a holiday. ``late``: its number may not have
    been out by the settlement of the usual day (always so in a holiday week). ``double``: it came out on the usual day
    together with the one before, so the change of the week before was not known in time for an expectation."""
    weeks = pd.DatetimeIndex(weeks)
    day = weeks + pd.Timedelta(days=LAG[report])
    monday = day - pd.to_timedelta(day.weekday, unit="D")
    hol = holidays(str(weeks.min().date()), str((weeks.max() + pd.Timedelta(days=14)).date()))
    holiday = pd.Series([bool(((hol >= m) & (hol <= d)).any()) for m, d in zip(monday, day)], index=weeks)
    out = pd.DataFrame({"release": day, "shifted": holiday, "late": holiday, "double": weeks.isin(pd.to_datetime(DOUBLE[report]))}, index=weeks)
    for week, actual in MOVED[report].items():
        if pd.Timestamp(week) in out.index:
            out.loc[week, "shifted"] = True
            out.loc[week, "late"] = pd.Timestamp(actual) > out.loc[week, "release"]
    return out


def release_days(weeks: pd.DatetimeIndex, report: str, include_shifted: bool = False) -> pd.DatetimeIndex:
    cal = releases(weeks, report)
    if not include_shifted:
        cal = cal[~cal.shifted]
    return pd.DatetimeIndex(cal.release)
