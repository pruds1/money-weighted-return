"""Money-weighted return calculations."""

from __future__ import annotations

from datetime import date


def xirr(flows: list[tuple[date, float]]) -> float:
    """Investor sign convention: contributions negative, withdrawals and terminal value positive."""
    if len(flows) < 2:
        raise ValueError("Need at least two cash flows")
    amounts = [amount for _, amount in flows]
    if not any(amount > 0 for amount in amounts) or not any(amount < 0 for amount in amounts):
        raise ValueError("Cash flows need both signs")
    origin = min(day for day, _ in flows)

    def net_present_value(rate: float) -> float:
        total = 0.0
        for day, amount in flows:
            years = (day - origin).days / 365.0
            total += amount / (1.0 + rate) ** years
        return total

    low, high = -0.9999, 5.0
    low_value, high_value = net_present_value(low), net_present_value(high)
    expands = 0
    while low_value * high_value > 0 and expands < 20:
        high = high * 2 + 1.0
        high_value = net_present_value(high)
        expands += 1
    if low_value * high_value > 0:
        raise ValueError("IRR root was not found")
    for _ in range(80):
        mid = (low + high) / 2.0
        mid_value = net_present_value(mid)
        if abs(mid_value) < 1e-10:
            return mid
        if low_value * mid_value <= 0:
            high, high_value = mid, mid_value
        else:
            low, low_value = mid, mid_value
    return (low + high) / 2.0


def modified_dietz(beginning: float, ending: float, flows: list[tuple[int, float]], period_days: int) -> float:
    """`flows` are (day_index, signed amount). A deposit is positive. Day 0 is the start of the period."""
    if period_days <= 0:
        raise ValueError("Period length must be positive")
    if beginning < 0 or ending < 0:
        raise ValueError("Market values cannot be negative")
    weighted = 0.0
    total_flow = 0.0
    for day_index, amount in flows:
        if not 0 <= day_index <= period_days:
            raise ValueError("Flow is outside the period")
        weight = (period_days - day_index) / period_days
        weighted += weight * amount
        total_flow += amount
    denominator = beginning + weighted
    if abs(denominator) < 1e-12:
        raise ValueError("Modified Dietz denominator is zero")
    return (ending - beginning - total_flow) / denominator
