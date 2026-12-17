import numpy as np
import pandas as pd
import pytest
from src.forecasting import rolling_backtest, naive_forecast
from src.rfm import _quintile_score
from src.meta_ads import purchase_campaigns
from src import config

def test_backtest_no_future_leakage():
    series = pd.Series(np.arange(1, 37), index=pd.date_range('2023-01-01', periods=36, freq='MS'))
    result = rolling_backtest(series, horizon=6, min_train=24, models={'naive':naive_forecast})
    assert len(result)==7
    assert result.iloc[0].MAE == 3.5
    assert result.iloc[0].origin == '2024-12'

def test_short_history():
    with pytest.raises(ValueError): rolling_backtest(pd.Series(range(10)))

def test_rfm_ties():
    score = _quintile_score(pd.Series([1,1,2,3,4]), [1,2,3,4,5])
    assert score.iloc[0] == score.iloc[1]

def test_purchase_cost_zero():
    meta = pd.DataFrame({'Campaign name':['a','b'], 'Result indicator':[config.PURCHASE_INDICATOR]*2, 'Amount spent (USD)':[10,20], 'Results':[2,0]})
    result = purchase_campaigns(meta)
    assert result.iloc[0].cost_per_purchase_usd == 5
    assert pd.isna(result.iloc[1].cost_per_purchase_usd)
