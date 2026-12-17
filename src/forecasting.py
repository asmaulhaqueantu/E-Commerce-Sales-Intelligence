"""Monthly revenue forecasting.

Baselines, Holt-Winters and ETS are compared with a rolling-origin backtest.
The winning model is refitted on the complete history.
"""
import numpy as np
import pandas as pd
from statsmodels.tsa.exponential_smoothing.ets import ETSModel
from statsmodels.tsa.holtwinters import ExponentialSmoothing

from . import config
from .metrics import evaluate


def build_monthly_revenue(delivered: pd.DataFrame) -> pd.Series:
    """Monthly revenue from delivered orders, with empty months filled with zero."""
    monthly = (delivered.set_index("order_date")["order_total_bdt"]
                        .resample("MS").sum()
                        .rename("revenue"))
    return monthly.loc[config.FIRST_FULL_MONTH:]


# ---------------------------------------------------------------------------
# Forecasting functions. Each takes the training series and a horizon and
# returns an array of length `horizon`.
# ---------------------------------------------------------------------------

def naive_forecast(train: pd.Series, horizon: int) -> np.ndarray:
    return np.repeat(train.iloc[-1], horizon)


def moving_average_forecast(train: pd.Series, horizon: int, window: int = 3) -> np.ndarray:
    return np.repeat(train.iloc[-window:].mean(), horizon)


def seasonal_naive_forecast(train: pd.Series, horizon: int) -> np.ndarray:
    last_cycle = train.iloc[-config.SEASONAL_PERIODS:].values
    repeats = int(np.ceil(horizon / config.SEASONAL_PERIODS))
    return np.tile(last_cycle, repeats)[:horizon]


def holt_winters_forecast(train: pd.Series, horizon: int) -> np.ndarray:
    model = ExponentialSmoothing(
        train,
        trend="add",
        damped_trend=True,
        seasonal="mul" if (train > 0).all() else "add",
        seasonal_periods=config.SEASONAL_PERIODS,
    ).fit()
    return model.forecast(horizon).values


def ets_forecast(train, horizon):
    return fit_final_ets(train, horizon)["forecast_bdt"].to_numpy()


MODELS = {
    "ETS_Damped": ets_forecast,
    "Naive": naive_forecast,
    "MA_3m": moving_average_forecast,
    "Seasonal_Naive": seasonal_naive_forecast,
    "Holt_Winters_Damped": holt_winters_forecast,
}


def rolling_backtest(series: pd.Series,
                     horizon: int = config.BACKTEST_HORIZON,
                     min_train: int = config.MIN_TRAIN_MONTHS,
                     models: dict | None = None) -> pd.DataFrame:
    """Refit each model at every origin and score its forecast over the next `horizon` months."""
    models = models or MODELS
    if len(series) < min_train + horizon:
        raise ValueError("Insufficient history for rolling backtest")
    rows = []
    for end in range(min_train, len(series) - horizon + 1):
        train = series.iloc[:end]
        actual = series.iloc[end:end + horizon]
        origin = train.index[-1].strftime("%Y-%m")
        for name, forecast_fn in models.items():
            scores = evaluate(actual.values, forecast_fn(train, horizon))
            rows.append({"origin": origin, "model": name, **scores})
    return pd.DataFrame(rows)


def summarise_backtest(backtest: pd.DataFrame) -> pd.DataFrame:
    """Average error across origins, best model first."""
    summary = (backtest.groupby("model")[["MAE", "RMSE", "WAPE_%"]]
                       .mean()
                       .sort_values("WAPE_%"))
    return summary


def fit_final_ets(series: pd.Series,
                  horizon: int = config.FORECAST_HORIZON,
                  alpha: float = 0.05) -> pd.DataFrame:
    """Fit on the full history and forecast the next `horizon` months with intervals."""
    model = ETSModel(
        series,
        error="add",
        trend="add",
        damped_trend=True,
        seasonal="mul" if (series > 0).all() else "add",
        seasonal_periods=config.SEASONAL_PERIODS,
    )
    result = model.fit(disp=False)
    prediction = result.get_prediction(start=len(series), end=len(series) + horizon - 1)
    frame = prediction.summary_frame(alpha=alpha)

    future_months = pd.date_range(series.index[-1] + pd.offsets.MonthBegin(1),
                                  periods=horizon, freq="MS")
    return pd.DataFrame({
        "month": future_months.strftime("%Y-%m"),
        "forecast_bdt": frame["mean"].values.clip(min=0),
        "lower_95_bdt": frame["pi_lower"].values.clip(min=0),
        "upper_95_bdt": frame["pi_upper"].values.clip(min=0),
    })
