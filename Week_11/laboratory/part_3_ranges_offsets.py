import pandas as pd
from pandas.tseries.offsets import Day, Hour, Minute, MonthEnd

# 3.1 date ranges
days = pd.date_range("2019-03-01", "2019-03-31")                       # freq="D" is the default
n_days = len(days)
wednesdays = pd.date_range("2019-03-01", "2019-03-31", freq="W-WED")   # weeks ending on Wednesday
n_wed = len(wednesdays)
every4h = pd.date_range("2019-03-10 00:00", periods=6, freq="4h")
third_friday = pd.date_range("2019-03-01", "2019-03-31", freq="WOM-3FRI")[0]   # Week Of Month, 3rd Friday
print("3.1) n_days:", n_days)
print("     wednesdays:", list(wednesdays.strftime("%d.%m")), "| n_wed:", n_wed)
print("     every4h:", list(every4h.strftime("%d.%m %H:%M")))
print("     third_friday:", third_friday.date(), third_friday.day_name())

# 3.2 move a date with an offset
start = pd.Timestamp("2019-03-10")
plus3 = start + 3 * Day()
late = start + Hour(2) + Minute(30)
month_end = start + MonthEnd()            # FORWARD to the end of the month
prev_end = MonthEnd().rollback(start)     # BACK to the last month end
print("\n3.2) plus3:", plus3, "| late:", late, "| month_end:", month_end, "| prev_end:", prev_end)
