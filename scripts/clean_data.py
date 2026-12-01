"""
Clean the attributed Indian retail sales source CSV for this portfolio project.

Run from the repository root:
    python -m pip install pandas
    python scripts/clean_data.py

Outputs:
    data/retail_sales_clean.csv
    data/cleaning_summary.txt
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "indian_retail_sales_raw.csv"
OUTPUT = ROOT / "data" / "retail_sales_clean.csv"
SUMMARY = ROOT / "data" / "cleaning_summary.txt"

DATE_COLUMNS = ["Date of Birth", "Sales Date", "Order Date", "Ship Date"]
NUMERIC_COLUMNS = ["Sales", "Quantity", "Discount", "Profit", "Postal Code", "Year"]

def convert_excel_serial(series: pd.Series) -> pd.Series:
    """Convert Excel serial dates while preserving already-parsed dates."""
    numeric = pd.to_numeric(series, errors="coerce")
    converted = pd.to_datetime(numeric, unit="D", origin="1899-12-30", errors="coerce")
    return converted

def main() -> None:
    if not SOURCE.exists():
        raise FileNotFoundError(f"Source dataset not found: {SOURCE}")

    df = pd.read_csv(SOURCE)
    initial_rows = len(df)
    initial_duplicates = int(df.duplicated().sum())
    initial_missing = df.isna().sum()

    # Trim text fields and standardize inconsistent segment casing.
    for column in df.select_dtypes(include="object").columns:
        df[column] = df[column].astype("string").str.strip()
        df[column] = df[column].replace({"": pd.NA, "nan": pd.NA, "None": pd.NA})

    if "Segment" in df.columns:
        df["Segment"] = df["Segment"].str.strip().str.title()

    if "State" in df.columns:
        df["State"] = df["State"].fillna("Unknown")

    # Source dates are Excel serial numbers; convert to real dates.
    for column in DATE_COLUMNS:
        if column in df.columns:
            df[column] = convert_excel_serial(df[column])

    for column in NUMERIC_COLUMNS:
        if column in df.columns:
            df[column] = pd.to_numeric(df[column], errors="coerce")

    # Remove exact duplicate transaction rows only. Keep negative profit values:
    # they represent potentially genuine loss-making transactions.
    df = df.drop_duplicates().copy()

    df.to_csv(OUTPUT, index=False, date_format="%Y-%m-%d")

    summary = [
        "Retail Sales Data Cleaning Summary",
        f"Source rows: {initial_rows:,}",
        f"Rows after exact-duplicate removal: {len(df):,}",
        f"Exact duplicate rows removed: {initial_duplicates:,}",
        f"Columns: {len(df.columns)}",
        "",
        "Missing values before cleaning:",
        initial_missing.to_string(),
        "",
        "Missing values after cleaning:",
        df.isna().sum().to_string(),
        "",
        "Negative-profit rows retained:",
        str(int((df["Profit"] < 0).sum())) if "Profit" in df.columns else "Profit column not found",
        "",
        f"Cleaned file: {OUTPUT.relative_to(ROOT)}",
    ]
    SUMMARY.write_text("\\n".join(summary), encoding="utf-8")
    print("\\n".join(summary))

if __name__ == "__main__":
    main()
