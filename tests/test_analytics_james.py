import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


@pytest.fixture
def aapl_prices():
    return [
        {"date": "2026-09-01", "ticker": "AAPL", "close": 250.0},
        {"date": "2026-09-02", "ticker": "AAPL", "close": 255.0},
        {"date": "2026-09-03", "ticker": "AAPL", "close": 262.5},
    ]


# 1. Cas nominal
def test_calculate_relative_performance_returns_the_difference():
    resultat = calculate_relative_performance(5.0, 3.0)
    assert resultat == 2.0


# 2. Valeur connue, calculée à la main : (262.5 / 250 - 1) * 100 = 5 %
def test_calculate_period_return_known_value(aapl_prices):
    resultat = calculate_period_return(aapl_prices)
    assert resultat == pytest.approx(5.0)


# 3. Cas limite : un seul élément -> la base 100 vaut exactement 100
def test_calculate_base_100_single_element_is_100():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250.0}]
    resultat = calculate_base_100(prices)
    assert resultat[0]["value"] == pytest.approx(100.0)


# 3 bis. Cas limite : aucune date commune -> deux listes vides
def test_align_series_without_common_dates_returns_empty_lists():
    instrument = [{"date": "2026-09-01", "ticker": "AAPL", "close": 250.0}]
    benchmark = [{"date": "2026-09-02", "ticker": "SP500", "close": 6600.0}]
    resultat = align_series(instrument, benchmark)
    assert resultat == ([], [])


# 4. Cas d'erreur : une série vide lève ValueError
def test_calculate_period_return_empty_series_raises():
    with pytest.raises(ValueError):
        calculate_period_return([])


# Bonus : même comportement sur plusieurs jeux de données
@pytest.mark.parametrize(
    ("first_close", "last_close", "expected"),
    [(100.0, 110.0, 10.0), (200.0, 150.0, -25.0), (50.0, 50.0, 0.0)],
)
def test_calculate_period_return_parametrized(first_close, last_close, expected):
    prices = [{"close": first_close}, {"close": last_close}]
    assert calculate_period_return(prices) == pytest.approx(expected)


def test_safe_double_handles_none():
    from analytics import safe_double

    assert safe_double(None) == 0
