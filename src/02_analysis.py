import pandas as pd, matplotlib.pyplot as plt, seaborn as sns
from pathlib import Path

P, FIG = Path("data/processed"), Path("reports/figures")
FIG.mkdir(parents=True, exist_ok=True)
sns.set_theme(style="whitegrid")

matches = pd.read_csv(P / "matches_clean.csv")
balls = pd.read_csv(P / "deliveries_clean.csv")
bat = pd.read_csv(P / "batting_per_match.csv")
bowl = pd.read_csv(P / "bowling_per_match.csv")

# 1. Scoring trend: average 1st-innings score per season
inn1 = (balls[balls["inning"] == 1].groupby(["season", "match_id"])["total_runs"].sum()
        .groupby("season").mean())
inn1.plot(marker="o", title="Average 1st-innings score by season")
plt.ylabel("Runs"); plt.savefig(FIG / "avg_first_innings.png", dpi=150, bbox_inches="tight"); plt.close()

# 2. Top 10 run scorers of all time
top = bat.groupby("batter")["runs"].sum().nlargest(10)
top.sort_values().plot.barh(title="Top 10 IPL run scorers")
plt.savefig(FIG / "top_run_scorers.png", dpi=150, bbox_inches="tight"); plt.close()

# 3. Orange Cap (top scorer) and Purple Cap (top wicket-taker) per season
orange = bat.groupby(["season", "batter"])["runs"].sum().reset_index() \
            .sort_values(["season", "runs"], ascending=[True, False]).groupby("season").head(1)
purple = bowl.groupby(["season", "bowler"])["wickets"].sum().reset_index() \
            .sort_values(["season", "wickets"], ascending=[True, False]).groupby("season").head(1)
orange.to_csv(P / "orange_cap_by_season.csv", index=False)
purple.to_csv(P / "purple_cap_by_season.csv", index=False)

# 4. Run rate by phase of the innings
phase = balls.groupby("phase").agg(runs=("total_runs", "sum"), n=("total_runs", "size"))
(phase["runs"] / phase["n"] * 6).reindex(["Powerplay", "Middle", "Death"]) \
    .plot.bar(title="Run rate by phase", rot=0)
plt.ylabel("Runs per over"); plt.savefig(FIG / "run_rate_by_phase.png", dpi=150, bbox_inches="tight"); plt.close()

# 5. Does winning the toss help?
m = matches.dropna(subset=["winner"])
print("Toss winner also won match: {:.1%}".format((m["toss_winner"] == m["winner"]).mean()))

# 6. Consistency: batters (min 50 innings) with highest average
g = bat.groupby("batter").agg(inn=("match_id", "count"), runs=("runs", "sum"),
                              outs=("dismissed", "sum"), balls=("balls", "sum"))
g = g[g["inn"] >= 50]
g["avg"] = g["runs"] / g["outs"]; g["sr"] = g["runs"] / g["balls"] * 100
g.nlargest(10, "avg").round(2).to_csv(P / "best_batting_average.csv")

# 7. Single-player career view (change the name)
PLAYER = "V Kohli"
bat[bat["batter"] == PLAYER].groupby("season")["runs"].sum() \
    .plot(marker="o", title=f"{PLAYER}: runs per season")
plt.savefig(FIG / "player_career.png", dpi=150, bbox_inches="tight"); plt.close()
