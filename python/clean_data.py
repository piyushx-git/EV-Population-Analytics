
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "ev_population.csv"
OUTPUT_FILE = BASE_DIR / "data" / "ev_population_cleaned.csv"

print("Loading EV dataset...")

df = pd.read_csv(INPUT_FILE)

original_rows = len(df)

print("\n--- INITIAL DATA ---")
print("Rows:", len(df))
print("Columns:", len(df.columns))

df = df.drop_duplicates().copy()

df["Transaction Date"] = pd.to_datetime(
    df["Transaction Date"],
    errors="coerce"
)

df["Sale Date"] = pd.to_datetime(
    df["Sale Date"],
    errors="coerce"
)

numeric_columns = [
    "DOL Vehicle ID",
    "Model Year",
    "Electric Range",
    "Postal Code",
    "2020 GEOID",
    "Legislative District"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

df["Year"] = pd.to_numeric(
    df["Year"],
    errors="coerce"
).astype("Int64")

df["Make"] = df["Make"].str.strip().str.upper()
df["Model"] = df["Model"].str.strip()
df["State"] = df["State"].str.strip().str.upper()
df["County"] = df["County"].str.strip()
df["City"] = df["City"].str.strip()

df = df.reset_index(drop=True)

df.to_csv(OUTPUT_FILE, index=False)

print("\n--- CLEANING SUMMARY ---")
print("Original rows:", original_rows)
print("Rows after cleaning:", len(df))
print("Exact duplicates removed:", original_rows - len(df))
print("Columns:", len(df.columns))
print("Missing values:", df.isnull().sum().sum())
print("Unique vehicle IDs:", df["DOL Vehicle ID"].nunique())
print("Repeated vehicle IDs retained:", len(df) - df["DOL Vehicle ID"].nunique())

print("\n--- DATA TYPES AFTER CLEANING ---")
print(df.dtypes)

print("\n--- OUTPUT ---")
print("Cleaned file saved at:", OUTPUT_FILE)

print("\nDATA CLEANING COMPLETED!")
