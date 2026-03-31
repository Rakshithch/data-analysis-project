# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

Activate the virtual environment before running anything:

```bash
source venv/bin/activate
```

Install dependencies if needed (pandas and matplotlib are the only runtime deps):

```bash
pip install pandas matplotlib
```

## Running the Script

```bash
python analyze.py sample_data.csv
```

The script accepts any CSV file path as its sole argument. Outputs are written to the working directory: `summary_report.csv`, and optionally `salary_distribution.png` and `age_vs_salary.png` if the CSV contains `salary`/`age` columns (case-insensitive).

## Architecture

`analyze.py` is a single-function script. `analyze_data(csv_file)` performs all steps in sequence:
1. Load CSV with pandas
2. Print basic stats and `df.describe()` to stdout
3. Save `summary_report.csv`
4. Generate matplotlib charts conditionally based on column names
