import logging
import pandas as pd
import matplotlib.pyplot as plt
import argparse

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

def analyze_data(csv_file):
    logger.info("Reading data from %s", csv_file)
    try:
        df = pd.read_csv(csv_file)
    except FileNotFoundError:
        logger.error("File not found: '%s'. Check the file path and try again.", csv_file)
        return
    except pd.errors.EmptyDataError:
        logger.error("'%s' is empty — nothing to analyze.", csv_file)
        return
    except Exception as e:
        logger.error("Failed to read '%s': %s", csv_file, e)
        return

    logger.info("Loaded %d rows x %d columns: %s", len(df), len(df.columns), ', '.join(df.columns))

    logger.info("First 5 rows:\n%s", df.head().to_string())
    logger.info("Summary statistics:\n%s", df.describe(include='all').to_string())

    missing_values = df.isnull().sum()
    if missing_values.sum() == 0:
        logger.info("No missing values found.")
    else:
        logger.warning("Missing values detected:\n%s", missing_values[missing_values > 0].to_string())

    report_path = 'summary_report.csv'
    df.describe(include='all').to_csv(report_path)
    logger.info("Saved summary statistics to '%s'.", report_path)

    logger.info("Generating visualizations...")
    cols_lower = [str(c).lower() for c in df.columns]
    has_salary = 'salary' in cols_lower
    has_age = 'age' in cols_lower

    if not has_salary:
        logger.warning("No 'salary' column found — skipping salary charts.")

    if has_salary:
        salary_col = df.columns[cols_lower.index('salary')]
        plt.figure(figsize=(8, 5))
        plt.hist(df[salary_col].dropna(), bins=10, color='skyblue', edgecolor='black')
        plt.title('Salary Distribution')
        plt.xlabel('Salary')
        plt.ylabel('Frequency')
        plt.tight_layout()
        plt.savefig('salary_distribution.png')
        plt.close()
        logger.info("Saved 'salary_distribution.png'.")

    if has_age and has_salary:
        age_col = df.columns[cols_lower.index('age')]
        salary_col = df.columns[cols_lower.index('salary')]
        plt.figure(figsize=(8, 5))
        plt.scatter(df[age_col], df[salary_col], color='coral', alpha=0.7)
        plt.title('Age vs Salary')
        plt.xlabel('Age')
        plt.ylabel('Salary')
        plt.grid(True, linestyle='--', alpha=0.6)
        plt.tight_layout()
        plt.savefig('age_vs_salary.png')
        plt.close()
        logger.info("Saved 'age_vs_salary.png'.")
    elif has_salary and not has_age:
        logger.warning("No 'age' column found — skipping age vs salary chart.")

    logger.info("Analysis complete.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Analyze a CSV file using pandas.")
    parser.add_argument("file", help="Path to the CSV file (e.g., sample_data.csv)")
    args = parser.parse_args()
    
    analyze_data(args.file)
