import pytest

from src.metrics import evaluate, mae, rmse, wape


def test_perfect_forecast_has_zero_error():
    actual = [100, 200, 300]
    assert mae(actual, actual) == 0
    assert rmse(actual, actual) == 0
    assert wape(actual, actual) == 0


def test_wape_known_value():
    # |100 - 90| + |200 - 220| = 30, and the actuals sum to 300, so WAPE = 10%
    assert wape([100, 200], [90, 220]) == pytest.approx(10.0)


def test_mae_and_rmse_known_values():
    actual, forecast = [10, 20], [12, 16]
    assert mae(actual, forecast) == pytest.approx(3.0)
    assert rmse(actual, forecast) == pytest.approx(((4 + 16) / 2) ** 0.5)


def test_wape_rejects_zero_actuals():
    with pytest.raises(ValueError):
        wape([0, 0], [1, 1])


def test_evaluate_returns_all_metrics():
    result = evaluate([100, 200], [90, 220])
    assert set(result) == {"MAE", "RMSE", "WAPE_%"}
