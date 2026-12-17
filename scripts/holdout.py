"""Select on earlier history, then evaluate the last six months once."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import pandas as pd
from src import config
from src.data_loader import load_delivered_orders
from src.forecasting import build_monthly_revenue, rolling_backtest, summarise_backtest, MODELS
from src.metrics import evaluate
s = build_monthly_revenue(load_delivered_orders())
train, test = s.iloc[:-6], s.iloc[-6:]
selection = summarise_backtest(rolling_backtest(train))
winner = selection.index[0]
pred = MODELS[winner](train, 6)
out = config.OUTPUT_DIR
out.mkdir(exist_ok=True)
pd.DataFrame([{'model':winner,'holdout_start':str(test.index[0].date()),'holdout_end':str(test.index[-1].date()),**evaluate(test.values,pred)}]).to_csv(out/'holdout_summary.csv',index=False)
print(pd.read_csv(out/'holdout_summary.csv').to_string(index=False))
