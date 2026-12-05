# Research Data Analysis

Reproducible workflow for analyzing research data: raw data in, cleaned data, statistics, figures out.

## Project structure

```
├── data/
│   ├── raw/          # Original, untouched data (never edit)
│   └── processed/    # Cleaned data produced by the code
├── notebooks/        # Exploratory Jupyter notebooks
├── src/              # Reusable analysis code
│   ├── clean.py      # Data cleaning
│   ├── analyze.py    # Statistics
│   └── plot.py       # Figures
├── results/
│   ├── figures/
│   └── tables/
├── docs/             # Methods notes, protocol, references
├── requirements.txt
├── CITATION.cff
└── LICENSE
```

## Getting started

```bash
git clone https://github.com/<your-username>/research-data-analysis.git
cd research-data-analysis
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

1. Put your raw data file in `data/raw/` (e.g. `data.csv`).
2. Run the pipeline:

```bash
python src/clean.py
python src/analyze.py
python src/plot.py
```

Outputs are saved to `data/processed/` and `results/`.

## Data

Describe your dataset here: source, collection method, variables, units, and any ethical or licensing notes.

## Methods

Summarize the statistical methods used (tests, software versions, significance level).

## Citation

See `CITATION.cff`.

## License

MIT. See `LICENSE`.
