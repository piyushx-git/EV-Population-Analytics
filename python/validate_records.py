
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "ev_population.csv"

df = pd.read_csv(file_path, low_memory=False)

# Check transaction date against record year
df["Transaction Date Parsed"] = pd.to_datetime(
    df["Transaction Date"], errors="coerce"
)

df["Transaction Year"] = df["Transaction Date Parsed"].dt.year

print("\n--- YEAR VS TRANSACTION DATE ---")
print("Unparseable transaction dates:", df["Transaction Year"].isna().sum())
print(
    "Year mismatches:",
    (df["Year"] != df["Transaction Year"]).sum()
)

# Compare total records and unique vehicles by year
print("\n--- YEAR-WISE RECORDS VS UNIQUE VEHICLES ---")
year_analysis = df.groupby("Year").agg(
    Total_Records=("DOL Vehicle ID", "size"),
    Unique_Vehicles=("DOL Vehicle ID", "nunique")
)

print(year_analysis)

# Inspect repeated vehicle IDs
print("\n--- REPEATED VEHICLE ID DETAILS ---")

repeated = df[
    df["DOL Vehicle ID"].duplicated(keep=False)
]

print(
    repeated[
        [
            "DOL Vehicle ID",
            "Make",
            "Model",
            "Model Year",
            "Year",
            "Transaction Date",
            "Transaction Type"
        ]
    ].sort_values("DOL Vehicle ID").head(20)
)

# Investigate zero electric range by vehicle type
print("\n--- ELECTRIC RANGE BY VEHICLE TYPE ---")

range_analysis = df.groupby(
    "Clean Alternative Fuel Vehicle Type"
).agg(
    Total_Records=("Electric Range", "size"),
    Zero_Range=("Electric Range", lambda x: (x == 0).sum()),
    Non_Zero_Range=("Electric Range", lambda x: (x > 0).sum()),
    Missing_Range=("Electric Range", lambda x: x.isna().sum())
)

print(range_analysis)

# Check zero range by model year
print("\n--- ZERO RANGE BY MODEL YEAR ---")

print(
    df[df["Electric Range"] == 0]
    .groupby("Model Year")
    .size()
    .sort_index()
)

print("\n--- VALIDATION COMPLETED ---")
