from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier, DummyRegressor
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import cross_val_score, train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

PROJECT = Path(__file__).parent.parent
data = pd.read_csv(PROJECT / "practice" / "data" / "apartments_clean.csv")
numbers = ["living_area", "rooms", "year_built", "monthly_fee"]
categories = ["district", "elevator"]
features = data[numbers + categories]

classification = False
if classification:
    target = data["price"] > 5_000_000
    scoring = "recall"
    candidates = {
        "baseline": DummyClassifier(strategy="most_frequent"),
        "logistic regression": LogisticRegression(max_iter=1000),
        "random forest": RandomForestClassifier(random_state=1),
    }
else:
    target = data["price"]
    scoring = "neg_mean_absolute_error"
    candidates = {
        "baseline": DummyRegressor(strategy="median"),
        "linear regression": LinearRegression(),
        "random forest": RandomForestRegressor(random_state=1),
    }

features_train, features_test, target_train, target_test = train_test_split(
    features, target, test_size=0.2, random_state=1,
    stratify=target if classification else None,
)
preparation = ColumnTransformer([
    (
        "numbers",
        make_pipeline(SimpleImputer(strategy="median"), StandardScaler()),
        numbers,
    ),
    ("categories", OneHotEncoder(handle_unknown="ignore"), categories),
])

means = {}
for name, estimator in candidates.items():
    model = make_pipeline(preparation, estimator)
    scores = cross_val_score(
        model, features_train, target_train, cv=5, scoring=scoring
    )
    means[name] = scores.mean()
    if classification:
        print(f"{name}, mean recall:\n{means[name]:.2f}\n")
    else:
        print(f"{name}, mean MAE:\n{-means[name]:,.0f} SEK\n")

best = max(means, key=means.get)
print(f"Best model:\n{best}\n")
model = make_pipeline(preparation, candidates[best])
model.fit(features_train, target_train)
predictions = model.predict(features_test)
if classification:
    print(f"Confusion matrix:\n{confusion_matrix(target_test, predictions)}\n")
    print(f"Precision:\n{precision_score(target_test, predictions):.2f}\n")
    print(f"Recall:\n{recall_score(target_test, predictions):.2f}")
else:
    print(f"MAE:\n{mean_absolute_error(target_test, predictions):,.0f} SEK\n")
    rmse = mean_squared_error(target_test, predictions) ** 0.5
    print(f"RMSE:\n{rmse:,.0f} SEK\n")
    print(f"R²:\n{r2_score(target_test, predictions):.2f}")