from pathlib import Path
import pandas as pd

# ---------------------------------------------------------
# 1. Configuration: paths
# ---------------------------------------------------------
BASE_DIR = Path(r"C:\Python\python-ai-project")
DATA_FILE = BASE_DIR / "data" / "all_sweden_kommuns_2026_clean.csv"

# Load CSV or Excel automatically
if DATA_FILE.suffix.lower() == ".csv":
    df = pd.read_csv(DATA_FILE)
elif DATA_FILE.suffix.lower() in {".xlsx", ".xls"}:
    df = pd.read_excel(DATA_FILE)
else:
    raise ValueError(f"Unsupported file type: {DATA_FILE.suffix}")

print("=== DATA QUALITY REPORT ===")
print(f"File: {DATA_FILE.name}")
print(f"Total rows: {len(df)} | Total columns: {len(df.columns)}\n")

# ---------------------------------------------------------
# 2. Missing Data Check
# ---------------------------------------------------------
missing_rows_mask = df.isna().any(axis=1)
num_missing_rows = missing_rows_mask.sum()

print(f"1. Number of lines with missing data: {num_missing_rows}")
if num_missing_rows > 0:
    print("   Missing values per column:")
    print(df.isna().sum())
    print("\n   Rows containing missing data:")
    print(df[missing_rows_mask])
else:
    print("   No missing values found.")
print()

# ---------------------------------------------------------
# 3. Duplicate Lines Check
# ---------------------------------------------------------
dup_mask = df.duplicated(keep=False)
num_dup_rows = df.duplicated().sum()

print(f"2. Number of duplicated lines: {num_dup_rows}")
if num_dup_rows > 0:
    print("   Duplicated rows:")
    print(df[dup_mask])
else:
    print("   No duplicated lines found.")
print()

# ---------------------------------------------------------
# 4. Format & Value Validity Check
# ---------------------------------------------------------
expected_numeric_cols = [
    "2026 Total Tax Rate",
    "National Tax Rank",
    "Median Salary / Mo (SEK)",
    "Annual Median Gross (SEK)",
    "Annual Median Net Income (SEK)",
    "Net Income Rank",
]

expected_text_cols = [
    "Municipality (Kommun)",
    "Region",
]

format_issues = []

# Check numeric columns can be parsed as numbers and have valid ranges
for col in expected_numeric_cols:
    if col not in df.columns:
        format_issues.append((col, "Column missing from dataset"))
        continue

    numeric_series = pd.to_numeric(df[col], errors="coerce")
    bad_type = df[numeric_series.isna() & df[col].notna()]
    if not bad_type.empty:
        for idx in bad_type.index:
            format_issues.append((idx + 2, f"Non-numeric value in '{col}': {df.loc[idx, col]}"))

    # Domain-specific sanity checks
    if col == "2026 Total Tax Rate":
        bad_range = df[(numeric_series < 0) | (numeric_series > 1)]
        for idx in bad_range.index:
            format_issues.append((idx + 2, f"Tax rate out of range [0, 1]: {df.loc[idx, col]}"))
    elif col in {"Median Salary / Mo (SEK)", "Annual Median Gross (SEK)", "Annual Median Net Income (SEK)"}:
        bad_range = df[numeric_series <= 0]
        for idx in bad_range.index:
            format_issues.append((idx + 2, f"Non-positive value in '{col}': {df.loc[idx, col]}"))

# Check text columns for blank strings or non-string entries
for col in expected_text_cols:
    if col not in df.columns:
        format_issues.append((col, "Column missing from dataset"))
        continue

    blank_mask = df[col].astype(str).str.strip().eq("")
    for idx in df[blank_mask].index:
        format_issues.append((idx + 2, f"Blank text in '{col}'"))

print(f"3. Number of lines with wrong format: {len(format_issues)}")
if format_issues:
    for line_no, reason in format_issues:
        print(f"   Line {line_no}: {reason}")
else:
    print("   All columns match expected numeric/text formats and valid ranges.")
