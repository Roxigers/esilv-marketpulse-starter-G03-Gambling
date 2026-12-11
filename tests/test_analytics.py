import pytest

from analytics import (
    calculate_average_close,
    calculate_period_return,
    calculate_relative_performance,
)


def test_period_return():
    prices = [
        {"close": 100},
        {"close": 110},
    ]

    assert calculate_period_return(prices) == pytest.approx(10)


def test_relative_performance():
    result = calculate_relative_performance(6.48, 2.15)

    assert result == pytest.approx(4.33)


def test_period_return_unchanged_price():
    prices = [
        {"close": 100},
        {"close": 100},
    ]

    assert calculate_period_return(prices) == pytest.approx(0)


def test_period_return_empty_prices():
    with pytest.raises(ValueError, match="empty series"):
        calculate_period_return([])


def test_average_close():
    prices = [{"close": 100}, {"close": 110}, {"close": 120}]

    assert calculate_average_close(prices) == pytest.approx(110)


def test_relative_performance_string_inputs():
    result = calculate_relative_performance("6.48", "2.15")
    assert result == pytest.approx(4.33)
