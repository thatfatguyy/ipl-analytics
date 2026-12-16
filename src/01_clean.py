import pandas as pd
from pathlib import Path

RAW, OUT = Path("data/raw"), Path("data/processed")
OUT.mkdir(parents=True, exist_ok=True)

matches = pd.read_csv(RAW / "matches.csv")
balls = pd.read_csv(RAW / "deliveries.csv")

# --- Standardise franchise names (renamed or relocated teams) ---
TEAMS = {
    "Delhi Daredevils": "Delhi Capitals",
    "Kings XI Punjab": "Punjab Kings",
    "Royal Challengers Bangalore": "Royal Challengers Bengaluru",
    "Rising Pune Supergiants": "Rising Pune Supergiant",
    "Deccan Chargers": "Sunrisers Hyderabad",
}
for df, cols in [(matches, ["team1", "team2", "toss_winner", "winner"]),
                 (balls, ["batting_team", "bowling_team"])]:
    for c in cols:
        df[c] = df[c].replace(TEAMS)

# --- Clean season: derive from date (raw values like "2007/08" are messy) ---
matches["date"] = pd.to_datetime(matches["date"])
matches["season"] = matches["date"].dt.year

balls = balls.merge(matches[["id", "season"]], left_on="match_id", right_on="id").drop(columns="id")
balls["extras_type"] = balls["extras_type"].fillna("none")

# --- Phase of the innings (robust to 0- or 1-indexed overs) ---
over_no = balls["over"] - balls["over"].min()          # 0..19
balls["phase"] = pd.cut(over_no, [-1, 5, 14, 19],
                        labels=["Powerplay", "Middle", "Death"])

# --- Batting: one row per player per match ---
faced = balls[balls["extras_type"] != "wides"]
bat = (faced.groupby(["season", "match_id", "batting_team", "batter"])
       .agg(runs=("batsman_runs", "sum"),
            balls=("batsman_runs", "size"),
            fours=("batsman_runs", lambda s: (s == 4).sum()),
            sixes=("batsman_runs", lambda s: (s == 6).sum()))
       .reset_index())
out = balls[balls["is_wicket"] == 1].groupby(["match_id", "player_dismissed"]).size()
bat["dismissed"] = bat.set_index(["match_id", "batter"]).index.isin(out.index).astype(int)
bat["strike_rate"] = (bat["runs"] / bat["balls"] * 100).round(2)

# --- Bowling: one row per player per match ---
balls["conceded"] = balls["batsman_runs"] + balls["extra_runs"].where(
    balls["extras_type"].isin(["wides", "noballs"]), 0)
balls["legal"] = ~balls["extras_type"].isin(["wides", "noballs"])
bowler_wkt = balls["is_wicket"].eq(1) & ~balls["dismissal_kind"].isin(
    ["run out", "retired hurt", "retired out", "obstructing the field"])
balls["bowler_wicket"] = bowler_wkt.astype(int)

bowl = (balls.groupby(["season", "match_id", "bowling_team", "bowler"])
        .agg(legal_balls=("legal", "sum"), runs_conceded=("conceded", "sum"),
             wickets=("bowler_wicket", "sum"))
        .reset_index())
bowl["economy"] = (bowl["runs_conceded"] / (bowl["legal_balls"] / 6)).round(2)

balls.to_csv(OUT / "deliveries_clean.csv", index=False)
matches.to_csv(OUT / "matches_clean.csv", index=False)
bat.to_csv(OUT / "batting_per_match.csv", index=False)
bowl.to_csv(OUT / "bowling_per_match.csv", index=False)

# --- Dimension tables for Power BI ---
dim_season = pd.DataFrame({"season": sorted(matches["season"].unique())})
players = pd.concat([bat["batter"], bowl["bowler"]]).drop_duplicates()
dim_player = pd.DataFrame({"player": sorted(players)})
dim_season.to_csv(OUT / "dim_season.csv", index=False)
dim_player.to_csv(OUT / "dim_player.csv", index=False)

print("Saved:", bat.shape, bowl.shape)
