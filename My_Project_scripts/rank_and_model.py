from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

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
net_col = "Annual Median Net Income (SEK)"
name_col = "Municipality (Kommun)"

# ---------------------------------------------------------
# 2. Normalized Composite Score (50% Salary, 50% Lowest Tax)
# ---------------------------------------------------------
# Scale both metrics to [0, 1] where 1.0 = best
df["salary_norm"] = (df[salary_col] - df[salary_col].min()) / (df[salary_col].max() - df[salary_col].min())
df["tax_norm"] = (df[tax_col].max() - df[tax_col]) / (df[tax_col].max() - df[tax_col].min())
df["composite_score"] = 0.5 * df["salary_norm"] + 0.5 * df["tax_norm"]
df["composite_rank"] = df["composite_score"].rank(ascending=False, method="min").astype(int)

# Save full ranked dataset
ranked_out = BASE_DIR / "data" / "all_sweden_kommuns_2026_ranked.csv"
df.sort_values("composite_rank").to_csv(ranked_out, index=False)

print("=== TOP 10 COMPOSITE RANKING (50% Salary / 50% Lowest Tax) ===")
top10 = df.nsmallest(10, "composite_rank")[[
    "composite_rank", name_col, "Region", salary_col, tax_col, "composite_score", "Net Income Rank"
]]
print(top10.to_string(index=False))

# ---------------------------------------------------------
# 3. Plot Top 10 Composite Score
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 5.5))
plot_df = top10.sort_values("composite_score", ascending=True)
ax.barh(plot_df[name_col], plot_df["composite_score"], color="#2b6cb0")
ax.set_title("Top 10 Swedish Municipalities (2026) — Composite Score (50/50)")
ax.set_xlabel("Composite Score (0 = worst, 1 = best)")
ax.set_xlim(0, 1)
plt.tight_layout()
plt.savefig(FIGURES_DIR / "top10_composite_ranking.png", dpi=150)
plt.close()

# ---------------------------------------------------------
# 4. Regression Modeling: Predict Annual Median Net Income
# ---------------------------------------------------------
X = df[[salary_col, tax_col]]
y = df[net_col]

# 80/20 train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

models = {
    "Baseline (Mean)": DummyRegressor(strategy="mean"),
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42),
}

print("\n=== MODEL COMPARISON (Predicting Annual Median Net Income) ===")
print(f"Train size: {len(X_train)} | Test size: {len(X_test)}")

results = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    mae = mean_absolute_error(y_test, preds)
    r2 = r2_score(y_test, preds)
    results[name] = (mae, r2, preds)
    print(f"{name:20s} -> MAE: {mae:10,.2f} SEK | R²: {r2:.4f}")

# ---------------------------------------------------------
# 5. Plot Actual vs. Predicted (Linear Regression)
# ---------------------------------------------------------
_, _, lr_preds = results["Linear Regression"]
fig, ax = plt.subplots(figsize=(7, 6))
ax.scatter(y_test, lr_preds, alpha=0.75, color="#0f766e", edgecolors="white")
min_val = min(y_test.min(), lr_preds.min())
max_val = max(y_test.max(), lr_preds.max())
ax.plot([min_val, max_val], [min_val, max_val], linestyle="--", color="#d97706", label="Perfect Prediction")
ax.set_title("Linear Regression: Actual vs. Predicted Net Income (Test Set)")
ax.set_xlabel("Actual Annual Median Net Income (SEK)")
ax.set_ylabel("Predicted Annual Median Net Income (SEK)")
ax.legend()
ax.grid(True, linestyle="--", alpha=0.4)
plt.tight_layout()
plt.savefig(FIGURES_DIR / "actual_vs_predicted_net_income.png", dpi=150)
plt.close()

print(f"\nSaved ranked CSV to: {ranked_out}")
print(f"Saved 2 charts to: {FIGURES_DIR}")
