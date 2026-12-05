"""Descriptive statistics and a group comparison. Edit column names for your data."""
from pathlib import Path
import pandas as pd
from scipy import stats

IN = Path("data/processed/clean.csv")
OUT = Path("results/tables/summary.csv")

GROUP_COL = "group"   # categorical column (two groups)
VALUE_COL = "value"   # numeric outcome


def main():
    df = pd.read_csv(IN)
    summary = df.describe(include="all").T
    OUT.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(OUT)
    print(f"Summary saved -> {OUT}")

    if GROUP_COL in df.columns and VALUE_COL in df.columns:
        groups = [g[VALUE_COL].dropna() for _, g in df.groupby(GROUP_COL)]
        if len(groups) == 2:
            t, p = stats.ttest_ind(*groups, equal_var=False)
            print(f"Welch t-test: t = {t:.3f}, p = {p:.4f}")


if __name__ == "__main__":
    main()
