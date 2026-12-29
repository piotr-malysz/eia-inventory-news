import numpy as np
import pandas as pd
import pytest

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


def test_reports_that_moved_without_a_holiday_are_flagged():
    for week, report, late in (("2012-10-26", "petroleum", True), ("2018-11-30", "petroleum", True), ("2025-12-19", "petroleum", True),
                               ("2023-11-03", "gas", True), ("2020-12-18", "gas", False), ("2025-01-03", "gas", False)):
        row = _one(week, report)
        assert row.shifted and row.late == late  # an early number was already known on the usual day
    assert not _one("2025-01-03", "petroleum").shifted  # the petroleum report of that week was not moved
    both = _one("2023-11-10", "gas")  # two reports on the usual day
    assert both.double and not both.shifted and not both.late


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


def test_roll_returns_are_those_of_one_contract():
    table = pd.read_csv(data.EIA_DIR / data.ROLL_RETURNS[0], parse_dates=["date"]).set_index(["date", "market"])
    assert (table[["settlement", "before"]] > 0).all().all() and not table.index.duplicated().any()
    # 1 March 2022: the April ULSD contract went from 2.931 (contract 2 on 28 February) to 3.151 (contract 1)
    day = table.loc[(pd.Timestamp("2022-03-01"), "HO1 Comdty")]
    assert day.kind == "roll" and (day.before, day.settlement) == (2.931, 3.151)
    returns = data.load_roll_returns()
    assert returns.loc["2022-03-01", "HO1 Comdty"] == pytest.approx(np.log(3.151 / 2.931))
    assert returns.abs().max().max() < 0.2


def test_repeated_prices_are_filled_and_other_returns_kept(tmp_path):
    idx = pd.DatetimeIndex(["2022-02-25", "2022-02-28", "2022-03-01", "2022-03-02"])
    prices = pd.DataFrame({"HO1 Comdty": [100.0, 102.0, 102.0, 110.0], "NG1 Comdty": [50.0, 51.0, 51.0, 52.0]}, index=idx)
    prices.to_csv(tmp_path / "prices.csv")
    r = data.load_returns(tmp_path / "prices.csv")
    # ULSD rolled on 1 March and the EIA has the contract; gas repeats its price and stays missing
    assert r.loc["2022-03-01", "HO1 Comdty"] == pytest.approx(np.log(3.151 / 2.931))
    assert np.isnan(r.loc["2022-03-01", "NG1 Comdty"])
    assert r.loc["2022-03-02", "HO1 Comdty"] == pytest.approx(np.log(110 / 102))
