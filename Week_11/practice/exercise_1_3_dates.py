import datetime

import pandas as pd

# Exercise 1
d1 = datetime.datetime(2012, 12, 12)               # 1. a datetime for 12.12.2012 (time 00:00)
d2 = datetime.datetime(2012, 12, 12, 15, 24)       # 2. 12.12.2012, 3:24 pm = 15:24
now = datetime.datetime.now()                      # 3. local date and time now
only_date = datetime.date(2012, 12, 12)            # 4. a date without time
only_time = datetime.time(15, 24)                  # 5. a time without date
today = datetime.date.today()                      # 6. the current date
now_time = datetime.datetime.now().time()          # 7. the current local time
print("Exercise 1")
for name, value in [("d1", d1), ("d2", d2), ("now", now), ("only_date", only_date),
                    ("only_time", only_time), ("today", today), ("now_time", now_time)]:
    print(f"  {name:10} {value!s:28} {type(value).__name__}")

# Exercise 2: the first day of the month three months before the month of ref
ref = pd.Timestamp("2026-11-15")
first_day = (ref - pd.DateOffset(months=3)).replace(day=1)       # way 1: back 3 months, then day 1
first_day2 = (ref.to_period("M") - 3).to_timestamp()              # way 2: Period minus 3 months -> its start
print("\nExercise 2:", first_day, "|", first_day2, "| equal:", first_day == first_day2)

# Exercise 3: the days around Nauryz
nauryz = pd.Timestamp("2021-03-22")
day_before = nauryz - pd.Timedelta(days=1)
day_after = nauryz + pd.Timedelta(days=1)
print("\nExercise 3")
print("  Nauryz:    ", nauryz.date(), nauryz.day_name())
print("  day before:", day_before.date(), day_before.day_name())
print("  day after: ", day_after.date(), day_after.day_name())
print("  days between:", (day_after - day_before).days)
