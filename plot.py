"""Make a boxplot of the outcome by group. Edit column names for your data."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

IN = Path("data/processed/clean.csv")
OUT = Path("results/figures/boxplot.png")

GROUP_COL = "group"
VALUE_COL = "value"


def main():
    df = pd.read_csv(IN)
    sns.set_theme(style="whitegrid")
    ax = sns.boxplot(data=df, x=GROUP_COL, y=VALUE_COL)
    ax.set_title(f"{VALUE_COL} by {GROUP_COL}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(OUT, dpi=300)
    print(f"Figure saved -> {OUT}")


if __name__ == "__main__":
    main()
