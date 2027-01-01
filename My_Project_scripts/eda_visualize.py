from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------
# 1. Configuration & Load Data
# ---------------------------------------------------------
BASE_DIR = Path(r"C:\Python\python-ai-project")
DATA_FILE = BASE_DIR / "data" / "all_sweden_kommuns_2026_clean.csv"
FIGURES_DIR = BASE_DIR / "figures"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA_FILE)

salary_col = "Median Salary / Mo (SEK)"
tax_col = "2026 Total Tax Rate"
name_col = "Municipality (Kommun)"

# ---------------------------------------------------------
# 2. Summary Statistics & Correlation
# ---------------------------------------------------------
print("=== SUMMARY STATISTICS ===")
stats = df[[salary_col, tax_col]].agg(["count", "mean", "median", "min", "max", "std"]).T
print(stats.to_string())

corr = df[salary_col].corr(df[tax_col])
print(f"\nCorrelation between Salary and Tax Rate: {corr:.4f}")

print("\n=== TOP 5 HIGHEST MEDIAN SALARY ===")
print(df.nlargest(5, salary_col)[[name_col, "Region", salary_col, tax_col]].to_string(index=False))

print("\n=== TOP 5 LOWEST TAX RATE ===")
print(df.nsmallest(5, tax_col)[[name_col, "Region", salary_col, tax_col]].to_string(index=False))

# ---------------------------------------------------------
# 3. Chart 1: Scatter Plot (Salary vs. Tax Rate)
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(
    df[tax_col] * 100,
    df[salary_col],
    alpha=0.65,
    edgecolors="white",
    linewidth=0.5,
    color="#2b6cb0",
    label="Municipality",
)

# Highlight and label top candidates (high salary & low tax)
top_salary = df.nlargest(5, salary_col)
top_low_tax = df.nsmallest(5, tax_col)
highlight = pd.concat([top_salary, top_low_tax]).drop_duplicates(subset=[name_col])

ax.scatter(
    highlight[tax_col] * 100,
    highlight[salary_col],
    color="#d97706",
    s=70,
    zorder=3,
    label="Top Salary / Lowest Tax",
)

for _, row in highlight.iterrows():
    ax.annotate(
        row[name_col],
        (row[tax_col] * 100, row[salary_col]),
        textcoords="offset points",
        xytext=(6, 4),
        fontsize=8,
    )

ax.set_title("Swedish Municipalities (2026): Median Salary vs. Total Tax Rate")
ax.set_xlabel("2026 Total Tax Rate (%)")
ax.set_ylabel("Median Monthly Salary (SEK)")
ax.grid(True, linestyle="--", alpha=0.4)
ax.legend()
plt.tight_layout()
plt.savefig(FIGURES_DIR / "salary_vs_tax_scatter.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# 4. Chart 2: Distributions (Histograms)
# ---------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(12, 4.5))

axes[0].hist(df[salary_col], bins=25, color="#2b6cb0", edgecolor="white")
axes[0].axvline(df[salary_col].median(), color="#d97706", linestyle="--", label=f"Median: {df[salary_col].median():,.0f} SEK")
axes[0].set_title("Distribution of Median Monthly Salary")
axes[0].set_xlabel("Median Monthly Salary (SEK)")
axes[0].set_ylabel("Number of Municipalities")
axes[0].legend()

axes[1].hist(df[tax_col] * 100, bins=25, color="#0f766e", edgecolor="white")
axes[1].axvline(df[tax_col].median() * 100, color="#d97706", linestyle="--", label=f"Median: {df[tax_col].median()*100:.2f}%")
axes[1].set_title("Distribution of 2026 Total Tax Rate")
axes[1].set_xlabel("Total Tax Rate (%)")
axes[1].set_ylabel("Number of Municipalities")
axes[1].legend()

plt.tight_layout()
plt.savefig(FIGURES_DIR / "distributions_histograms.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# 5. Chart 3: Top 10 Highest Salary & Lowest Tax (Bar Charts)
# ---------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

top10_sal = df.nlargest(10, salary_col).sort_values(salary_col)
axes[0].barh(top10_sal[name_col], top10_sal[salary_col], color="#2b6cb0")
axes[0].set_title("Top 10 Municipalities: Highest Median Salary")
axes[0].set_xlabel("Median Monthly Salary (SEK)")

top10_tax = df.nsmallest(10, tax_col).sort_values(tax_col, ascending=False)
axes[1].barh(top10_tax[name_col], top10_tax[tax_col] * 100, color="#0f766e")
axes[1].set_title("Top 10 Municipalities: Lowest Tax Rate")
axes[1].set_xlabel("2026 Total Tax Rate (%)")

plt.tight_layout()
plt.savefig(FIGURES_DIR / "top10_comparison.png", dpi=150)
plt.close()

print(f"\nSaved 3 charts to: {FIGURES_DIR}")
