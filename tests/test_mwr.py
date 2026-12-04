from datetime import date

import pytest

from mwr import modified_dietz, xirr


def test_xirr_of_a_one_year_gain():
    rate = xirr([(date(2025, 1, 1), -1000.0), (date(2026, 1, 1), 1100.0)])
    assert rate == pytest.approx(0.10, abs=1e-6)


def test_modified_dietz_weights_a_midpoint_deposit():
    result = modified_dietz(100, 121, [(15, 10)], period_days=30)
    assert result == pytest.approx(11 / 105)


def test_modified_dietz_without_flows_is_the_holding_period_return():
    assert modified_dietz(100, 110, [], 30) == pytest.approx(0.10)
