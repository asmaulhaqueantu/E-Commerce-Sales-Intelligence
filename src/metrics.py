"""Forecast accuracy metrics."""
import numpy as np


def mae(actual, forecast) -> float:
    """Mean absolute error, in the units of the series."""
    actual, forecast = np.asarray(actual, dtype=float), np.asarray(forecast, dtype=float)
    return float(np.mean(np.abs(actual - forecast)))


def rmse(actual, forecast) -> float:
    """Root mean squared error. Penalises large misses more than MAE."""
    actual, forecast = np.asarray(actual, dtype=float), np.asarray(forecast, dtype=float)
    return float(np.sqrt(np.mean((actual - forecast) ** 2)))


def wape(actual, forecast) -> float:
    """Weighted absolute percentage error, in percent.

    Unlike MAPE, it does not blow up when individual actual values are small.
    """
    actual, forecast = np.asarray(actual, dtype=float), np.asarray(forecast, dtype=float)
    denominator = np.sum(np.abs(actual))
    if denominator == 0:
        raise ValueError("WAPE is undefined when the actual values sum to zero.")
    return float(np.sum(np.abs(actual - forecast)) / denominator * 100)


def evaluate(actual, forecast) -> dict:
    """Return MAE, RMSE and WAPE together."""
    return {
        "MAE": mae(actual, forecast),
        "RMSE": rmse(actual, forecast),
        "WAPE_%": wape(actual, forecast),
    }
