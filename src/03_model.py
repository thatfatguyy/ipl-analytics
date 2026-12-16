import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

m = pd.read_csv("data/processed/matches_clean.csv").dropna(subset=["winner"])
m = m[m["winner"].isin(m["team1"]) | m["winner"].isin(m["team2"])]
m["team1_won"] = (m["winner"] == m["team1"]).astype(int)
m["toss_won_by_team1"] = (m["toss_winner"] == m["team1"]).astype(int)

X = m[["team1", "team2", "venue", "toss_decision", "toss_won_by_team1"]]
y = m["team1_won"]
# Train on earlier seasons, test on later ones (avoids leaking the future)
train, test = m["season"] < 2023, m["season"] >= 2023

pipe = Pipeline([
    ("enc", ColumnTransformer([("cat", OneHotEncoder(handle_unknown="ignore"),
                               ["team1", "team2", "venue", "toss_decision"])],
                              remainder="passthrough")),
    ("rf", RandomForestClassifier(n_estimators=300, random_state=42)),
])
pipe.fit(X[train], y[train])
print("Baseline (always team1):", round(y[test].mean(), 3))
print("Model accuracy:", round(accuracy_score(y[test], pipe.predict(X[test])), 3))
