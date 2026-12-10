
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
file_path = BASE_DIR / "data" / "ev_population.csv"

print("\nLoading EV Population dataset...")
df = pd.read_csv(file_path, low_memory=False)

print("\n--- DATASET SHAPE ---")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

print("\n--- FIRST 5 ROWS ---")
print(df.head())

print("\n--- DATA TYPES ---")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATES ---")
print("Duplicate rows:", df.duplicated().sum())

print("\n--- NUMERICAL SUMMARY ---")
print(df.describe())

print("\n--- RECORD YEAR DISTRIBUTION ---")
print(df["Year"].value_counts().sort_index())

print("\n--- MODEL YEAR DISTRIBUTION ---")
print(df["Model Year"].value_counts().sort_index())

print("\n--- STATE DISTRIBUTION ---")
print(df["State"].value_counts(dropna=False).head(20))

print("\n--- TOP 15 MANUFACTURERS ---")
print(df["Make"].value_counts().head(15))

print("\n--- ELECTRIC VEHICLE TYPE DISTRIBUTION ---")
print(df["Clean Alternative Fuel Vehicle Type"].value_counts(dropna=False))

print("\n--- UNIQUE VEHICLE IDS ---")
print("Unique DOL Vehicle IDs:", df["DOL Vehicle ID"].nunique())
print("Total records:", len(df))

print("\n--- DUPLICATES BY VEHICLE ID ---")
print("Repeated vehicle IDs:", df["DOL Vehicle ID"].duplicated().sum())

print("\n--- DUPLICATE VEHICLE ID EXAMPLES ---")
duplicate_ids = df[df["DOL Vehicle ID"].duplicated(keep=False)]

print(
    duplicate_ids[
        ["DOL Vehicle ID", "VIN (1-10)", "Make", "Model", "Model Year"]
    ].head(10)
)

print("\n--- ELECTRIC RANGE CHECK ---")
print("Zero range:", (df["Electric Range"] == 0).sum())
print("Negative range:", (df["Electric Range"] < 0).sum())
print("Missing range:", df["Electric Range"].isna().sum())

print("\n--- INSPECTION COMPLETED ---")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Exact Duplicate Rows:", df.duplicated().sum())
print("Unique Vehicle IDs:", df["DOL Vehicle ID"].nunique())
