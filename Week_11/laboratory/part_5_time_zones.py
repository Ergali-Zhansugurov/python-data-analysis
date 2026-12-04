import pandas as pd
from pandas.tseries.offsets import Hour

from taxi_data import get_rides

first_pickup = get_rides().index.min()

# 5.1 tz_localize ATTACHES a zone (clock time stays), tz_convert CHANGES the clock (moment stays)
first_local = first_pickup.tz_localize("America/New_York")
first_utc = first_local.tz_convert("UTC")
first_almaty = first_local.tz_convert("Asia/Almaty")
print("5.1) naive:", first_pickup, "| New York:", first_local)
print("     UTC:", first_utc, "| Almaty:", first_almaty)
print("     same moment:", first_local == first_utc == first_almaty)

# 5.2 the same rush hour (18:00 New York), two different gaps
rush_mar5 = pd.Timestamp("2019-03-05 18:00", tz="America/New_York")
rush_mar20 = pd.Timestamp("2019-03-20 18:00", tz="America/New_York")
alm_mar5 = rush_mar5.tz_convert("Asia/Almaty")
alm_mar20 = rush_mar20.tz_convert("Asia/Almaty")
gap_mar5 = (alm_mar5.utcoffset() - rush_mar5.utcoffset()) / pd.Timedelta(hours=1)
gap_mar20 = (alm_mar20.utcoffset() - rush_mar20.utcoffset()) / pd.Timedelta(hours=1)
print("\n5.2) 5 March: ", rush_mar5, "->", alm_mar5, "| gap:", gap_mar5)
print("     20 March:", rush_mar20, "->", alm_mar20, "| gap:", gap_mar20)
# why: on 10 March New York moved from EST (UTC-5) to EDT (UTC-4); Almaty (UTC+6 in 2019) has no DST
# 6 - (-5) = 11 hours, 6 - (-4) = 10 hours

# 5.3 the day with 23 hours: on 10 March 2019 clocks jumped from 2:00 to 3:00
after_jump = pd.Timestamp("2019-03-10 01:30", tz="America/New_York") + Hour()
n_hours_dst = len(pd.date_range("2019-03-10", "2019-03-11", freq="h", tz="America/New_York", inclusive="left"))
n_hours_normal = len(pd.date_range("2019-03-17", "2019-03-18", freq="h", tz="America/New_York", inclusive="left"))
print("\n5.3) after_jump:", after_jump, "(02:30 does not exist that night)")
print("     n_hours_dst:", n_hours_dst, "| n_hours_normal:", n_hours_normal)
