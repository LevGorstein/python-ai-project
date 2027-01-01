# Best Swedish Municipality to Live In (2026): Salary vs. Tax Rate

## 1. Problem Statement
This project evaluates all **290 Swedish municipalities (*kommuner*)** to identify the strongest overall balance between two key financial factors:
1. **High Median Monthly Salary** (`Median Salary / Mo (SEK)`)
2. **Low Municipal Total Tax Rate** (`2026 Total Tax Rate`)

In addition to building a normalized **composite ranking**, the project frames a **regression problem** to predict `Annual Median Net Income (SEK)` from median salary and tax rate, comparing two machine learning models against a simple baseline.

---

## 2. Project Structure
```text
python-ai-project/
├── My_Project_scripts/
│   ├── build_dataset.py       # Fetches and cleans SCB data
│   ├── analyze_data.py        # Task 1: Data quality verification
│   ├── eda_visualize.py       # Task 2: Summary statistics & EDA charts
│   └── rank_and_model.py      # Task 3: Composite ranking & ML regression
├── data/
│   ├── all_sweden_kommuns_2026_clean.csv
│   └── all_sweden_kommuns_2026_ranked.csv
├── figures/
│   ├── salary_vs_tax_scatter.png
│   ├── distributions_histograms.png
│   ├── top10_comparison.png
│   ├── top10_composite_ranking.png
│   └── actual_vs_predicted_net_income.png
└── README.md
