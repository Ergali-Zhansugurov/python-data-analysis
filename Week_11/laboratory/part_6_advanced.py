import pandas as pd
from pandas.tseries.offsets import MonthEnd

from taxi_data import get_march

# A.1 a Period is an interval (the whole month), a Timestamp is a moment
p = pd.Period("2019-03")
p_start, p_end = p.start_time, p.end_time
next_month = p + 1                     # +1 step of the frequency = one month
in_march = pd.Timestamp("2019-03-15").to_period("M") == p
print("A.1)", p, p.freq, "| start:", p_start, "| end:", p_end)
print("     next_month:", next_month, "| in_march:", in_march)

# A.2 rollforward moves every date to the end of its month -> one group per month
march = get_march()
n_march = len(march)
rides_per_day = march.resample("D").size()
per_month = rides_per_day.groupby(MonthEnd().rollforward).sum()
print("\nA.2)", per_month, sep="\n")
print("equal to n_march:", per_month.iloc[0] == n_march)

# A.3 two zones: pandas aligns by the real moment, the result is in UTC
s_ny = pd.Series([10, 20, 30], index=pd.date_range("2019-03-20 08:00", periods=3, freq="h", tz="America/New_York"))
s_alm = s_ny.tz_convert("Asia/Almaty")        # same moments, other labels (18:00, 19:00, 20:00)
total = s_ny + s_alm
result_tz = str(total.index.tz)
print("\nA.3) s_ny:", s_ny, "s_alm:", s_alm, "total:", total, sep="\n")
print("result_tz:", result_tz)
