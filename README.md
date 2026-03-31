# CSV Data Analyzer

A lightweight Python CLI tool for automated exploratory data analysis (EDA) on CSV datasets. Ingests any CSV file, profiles the data, flags quality issues, and produces summary statistics and visualizations — all from a single command.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.14 |
| Data processing | pandas |
| Visualization | matplotlib |
| CLI | argparse |
| Observability | Python logging |

---

## Features

- **Data profiling** — row/column counts, dtypes, and a preview of the first 5 rows
- **Summary statistics** — mean, std, min/max, quartiles, and categorical frequency via `df.describe(include='all')`
- **Data quality checks** — detects and reports missing values per column
- **Automated charts** — salary distribution histogram and age-vs-salary scatter plot (generated when relevant columns are present)
- **Structured logging** — timestamped `[INFO]` / `[WARNING]` / `[ERROR]` output at every step
- **Graceful error handling** — clear messages for missing files, empty CSVs, and absent columns

---

## Project Structure

```
.
├── analyze.py          # Main analysis script
├── sample_data.csv     # Sample employee dataset (5 rows)
├── summary_report.csv  # Generated: describe() statistics
├── salary_distribution.png  # Generated: salary histogram
└── age_vs_salary.png   # Generated: scatter plot
```

---

## Installation

**1. Clone the repository**
```bash
git clone <repo-url>
cd csv-data-analyzer
```

**2. Create and activate a virtual environment**
```bash
python3 -m venv venv
source venv/bin/activate        # macOS/Linux
venv\Scripts\activate           # Windows
```

**3. Install dependencies**
```bash
pip install pandas matplotlib
```

---

## Usage

```bash
python analyze.py <path-to-csv>
```

**Example with the included sample dataset:**
```bash
python analyze.py sample_data.csv
```

**Example output:**
```
17:11:56 [INFO] Reading data from sample_data.csv
17:11:56 [INFO] Loaded 5 rows x 5 columns: id, name, age, salary, department
17:11:56 [INFO] First 5 rows:
   id     name  age  salary   department
0   1    Alice   30   70000  Engineering
...
17:11:56 [INFO] No missing values found.
17:11:56 [INFO] Saved summary statistics to 'summary_report.csv'.
17:11:56 [INFO] Saved 'salary_distribution.png'.
17:11:56 [INFO] Saved 'age_vs_salary.png'.
17:11:56 [INFO] Analysis complete.
```

---

## Outputs

All outputs are written to the working directory:

| File | Description |
|---|---|
| `summary_report.csv` | Full `describe()` statistics table, always generated |
| `salary_distribution.png` | Histogram of salary values; requires a `salary` column |
| `age_vs_salary.png` | Scatter plot of age vs salary; requires both `age` and `salary` columns |

Column matching is **case-insensitive** — `Salary`, `SALARY`, and `salary` all work.

---

## Sample Dataset

`sample_data.csv` is a minimal employee dataset included for testing:

| id | name | age | salary | department |
|---|---|---|---|---|
| 1 | Alice | 30 | 70000 | Engineering |
| 2 | Bob | 25 | 55000 | Marketing |
| 3 | Charlie | 35 | 85000 | Engineering |
| 4 | David | 28 | 60000 | Sales |
| 5 | Eve | 40 | 95000 | HR |

The script works with any well-formed CSV — swap in your own dataset to profile it instantly.
