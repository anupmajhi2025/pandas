import pandas as pd

data = {
    "String_date" : ["2025-01-01", "2026-01-01", "2026-01-05", "2025-01-10"]
}

df = pd.DataFrame(data)

print(df)

df["Dates"] = pd.to_datetime(df["String_date"])

print(df["Dates"].dt.year)
print(df["Dates"].dt.month)
print(df["Dates"].dt.weekday)
print(df["Dates"].dt.day_name())
print(df["Dates"].dt.is_month_end)
