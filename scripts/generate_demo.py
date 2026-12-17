"""Generate independent fictional orders and advertising records; no original data used."""
from pathlib import Path
import numpy as np
import pandas as pd

def main():
    rng = np.random.default_rng(42)
    root = Path(__file__).resolve().parents[1] / 'data/sample'
    root.mkdir(parents=True, exist_ok=True)
    rows = []
    for i, month in enumerate(pd.date_range('2023-11-01', periods=37, freq='MS')):
        n = int(95 + i*2 + 25*np.cos(2*np.pi*(month.month-11)/12))
        for _ in range(n):
            rows.append(dict(order_id=f'O{len(rows)+1:06}', customer_id=f'C{rng.integers(1,1100):04}', order_date=month+pd.Timedelta(days=int(rng.integers(0,28))), order_status=rng.choice(['Delivered','Returned','Cancelled'],p=[.9,.06,.04]), order_total_bdt=round(float(rng.uniform(500,3500)),2), campaign_source=rng.choice(['demo sales a','demo sales b','organic']), is_synthetic=True))
    pd.DataFrame(rows).to_csv(root/'orders.csv',index=False)
    pd.DataFrame({'Campaign name':['demo sales a','demo sales b','demo awareness'], 'Amount spent (USD)':[120,90,30], 'Result indicator':['actions:offsite_conversion.fb_pixel_purchase']*2+['reach'], 'Results':[24,0,2000]}).to_csv(root/'meta.csv',index=False)
if __name__ == '__main__': main()
