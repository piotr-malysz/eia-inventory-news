import pandas as pd

from eianews import calendar, data


def _one(week, report):
    return calendar.releases(pd.DatetimeIndex([week]), report).iloc[0]


def test_normal_week():
    assert _one("2024-06-07", "petroleum").release == pd.Timestamp("2024-06-12")
    assert _one("2024-06-07", "gas").release == pd.Timestamp("2024-06-13")
    assert not _one("2024-06-07", "petroleum").shifted


def test_holiday_weeks_are_flagged():
    assert _one("2024-08-30", "petroleum").shifted  # Labor Day Monday
    assert _one("2024-11-22", "gas").shifted  # Thanksgiving Thursday
    assert not _one("2024-11-22", "petroleum").shifted  # Wednesday release before Thanksgiving


def test_release_days_drop_shifted():
    weeks = pd.date_range("2024-01-05", "2024-12-27", freq="W-FRI")
    days = calendar.release_days(weeks, "petroleum")
    assert (days.weekday == 2).all()
    assert len(days) < len(weeks)


def test_eia_files_match_checksums_and_are_weekly():
    eia = data.load_eia()
    assert set(data.EIA_FILES) == set(eia.columns)
    assert (eia.index.weekday == 4).all()
    assert eia.loc["2026-09-11", "gas"] == 3298.0
    assert eia.loc["2025-04-25", "crude"] == 440408.0
