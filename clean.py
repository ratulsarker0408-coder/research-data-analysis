"""Clean raw data: read data/raw/data.csv, write data/processed/clean.csv."""
from pathlib import Path
import pandas as pd

RAW = Path("data/raw/data.csv")
OUT = Path("data/processed/clean.csv")


def main():
    df = pd.read_csv(RAW)
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df = df.drop_duplicates().dropna(how="all")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"Cleaned {len(df)} rows -> {OUT}")


if __name__ == "__main__":
    main()
